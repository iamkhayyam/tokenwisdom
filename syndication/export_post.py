#!/usr/bin/env python3
"""Export a Token Wisdom post to clean Markdown/HTML for another platform.

Read-only with respect to the corpus (data/all_posts.json). Writes only to
syndication/out/ (git-ignored) unless --out is given. Never talks to the network
and never publishes anything: its output is a file a human pastes/imports.

    python3 syndication/export_post.py data-is-not-the-new-oil --platform substack
    python3 syndication/export_post.py --list            # essays, newest first
    python3 syndication/export_post.py SLUG --platform medium --stdout

What "clean" means (all of this is Ghost furniture that leaks into plaintext/html):
  * bookmark cards (podcast episode / next-edition promos), signup + product cards
  * raw HTML cards (captivate.fm iframes), empty headings
  * "Don't miss the weekly roundup..." promo, "Sign up now to read..." paywall stub,
    "NNNth Edition ... Week NN" teaser, trailing hashtag line
  * ?ref=ghost-production-... tracking params on links; links to the gated
    tokenwisdom.ghost.io / ghost-production host are reported, never silently kept
Everything removed is listed in the warnings so nothing vanishes unseen.
"""
import argparse
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://tokenwisdom.org"
VOID = {"br", "hr", "img", "meta", "link", "input"}

PROMO_PATTERNS = [
    re.compile(r"^Don.t miss the weekly roundup", re.I),
    re.compile(r"^Sign up now to read the post", re.I),
    re.compile(r"^\d+(st|nd|rd|th) Edition\b.*\bWeek\s*\d+", re.I),
    re.compile(r"^Subscribe at https?://", re.I),
    re.compile(r"^#\w+(\s+#\w+){3,}"),            # trailing hashtag line
]
GHOST_HOST = re.compile(r"ghost-production-[\w-]+\.up\.railway\.app|tokenwisdom\.ghost\.io")


# ── tiny DOM ────────────────────────────────────────────────────────────────
class Node:
    def __init__(self, tag, attrs=None, parent=None):
        self.tag, self.attrs, self.parent, self.kids = tag, dict(attrs or []), parent, []

    @property
    def cls(self):
        return (self.attrs.get("class") or "").split()

    def text(self):
        return "".join(k if isinstance(k, str) else k.text() for k in self.kids)


class Builder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("root")
        self.cur = self.root

    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs, self.cur)
        self.cur.kids.append(n)
        if tag not in VOID:
            self.cur = n

    def handle_startendtag(self, tag, attrs):
        self.cur.kids.append(Node(tag, attrs, self.cur))

    def handle_endtag(self, tag):
        n = self.cur
        while n is not self.root and n.tag != tag:
            n = n.parent
        if n is not self.root:
            self.cur = n.parent

    def handle_data(self, data):
        self.cur.kids.append(data)

    def handle_comment(self, data):
        pass


def parse(html):
    b = Builder()
    b.feed(html)
    return b.root


# ── cleaning ────────────────────────────────────────────────────────────────
def clean(root, warnings):
    removed = []

    def drop(n, why):
        removed.append((why, re.sub(r"\s+", " ", n.text()).strip()[:90]))

    def walk(n):
        out = []
        for k in n.kids:
            if isinstance(k, str):
                out.append(k)
                continue
            c = k.cls
            txt = re.sub(r"\s+", " ", k.text()).strip()
            if any(x in c for x in ("kg-bookmark-card",)):
                drop(k, "bookmark card"); continue
            if any(x.startswith("kg-signup") or x.startswith("kg-product") or x == "kg-cta-card" for x in c):
                drop(k, "signup/product card"); continue
            if k.tag in ("iframe", "script", "style", "form", "button"):
                drop(k, k.tag); continue
            if k.tag == "div" and k.kids and any(not isinstance(x, str) and x.tag == "iframe" for x in k.kids):
                drop(k, "embed card"); continue
            if k.tag in ("h1", "h2", "h3", "h4") and not txt:
                continue
            if k.tag == "h2" and re.match(r"^Sign up for Token Wisdom", txt):
                drop(k, "signup heading"); continue
            if k.tag in ("p", "div", "figure") and any(p.search(txt) for p in PROMO_PATTERNS):
                drop(k, "promo line"); continue
            walk(k)
            out.append(k)
        n.kids = out

    walk(root)
    for why, t in removed:
        warnings.append(f"removed {why}: {t!r}")


def split_author_and_refs(root):
    """Return index positions of 'About the Author' / 'References' headings (top level)."""
    idx = {}
    for i, k in enumerate(root.kids):
        if not isinstance(k, Node) or k.tag not in ("h2", "h3"):
            continue
        t = k.text().strip().lower()
        if t.startswith("about the author"):
            idx["author"] = i
        elif t.startswith("references") or t.startswith("key sources") or t.startswith("sources"):
            idx["refs"] = i
    return idx


# ── rendering to Markdown ───────────────────────────────────────────────────
def strip_ref(url):
    return re.sub(r"[?&]ref=ghost-production-[\w.-]+", "", url or "").rstrip("?&")


def inline(n, warnings):
    out = []
    for k in n.kids:
        if isinstance(k, str):
            out.append(re.sub(r"\s+", " ", k))
            continue
        t = k.tag
        inner = inline(k, warnings)
        if t in ("strong", "b"):
            out.append(f"**{inner.strip()}**" if inner.strip() else "")
        elif t in ("em", "i"):
            out.append(f"*{inner.strip()}*" if inner.strip() else "")
        elif t == "code":
            out.append(f"`{inner}`")
        elif t == "a":
            href = strip_ref(k.attrs.get("href", ""))
            if GHOST_HOST.search(href):
                warnings.append(f"link to Ghost/gated host kept as plain text: {href}")
                out.append(inner)
            else:
                out.append(f"[{inner.strip()}]({href})" if href else inner)
        elif t == "br":
            out.append("  \n")
        elif t == "img":
            out.append(img_md(k, warnings))
        else:
            out.append(inner)
    return "".join(out)


def img_md(k, warnings):
    src = k.attrs.get("src", "")
    if GHOST_HOST.search(src):
        warnings.append(f"image hosted on Ghost origin (re-upload to target platform): {src}")
    return f"![{k.attrs.get('alt', '')}]({src})"


def block(n, warnings, depth=0):
    parts = []
    for k in n.kids:
        if isinstance(k, str):
            if k.strip():
                parts.append(re.sub(r"\s+", " ", k).strip())
            continue
        t = k.tag
        if t in ("h1", "h2", "h3", "h4", "h5", "h6"):
            lvl = {"h1": 2, "h2": 2, "h3": 3}.get(t, 3)
            parts.append("#" * lvl + " " + inline(k, warnings).strip())
        elif t == "p":
            s = inline(k, warnings).strip()
            if s:
                parts.append(s)
        elif t == "blockquote":
            inner = "\n\n".join(x for x in [block(k, warnings, depth)] if x) or inline(k, warnings).strip()
            parts.append("\n".join("> " + ln if ln else ">" for ln in inner.split("\n")))
        elif t in ("ul", "ol"):
            items = []
            for i, li in enumerate([x for x in k.kids if not isinstance(x, str) and x.tag == "li"], 1):
                bullet = f"{i}." if t == "ol" else "-"
                body = inline(li, warnings).strip()
                items.append("  " * depth + f"{bullet} {body}")
            parts.append("\n".join(items))
        elif t == "hr":
            parts.append("---")
        elif t == "figure":
            im = [x for x in k.kids if not isinstance(x, str) and x.tag == "img"]
            cap = [x for x in k.kids if not isinstance(x, str) and x.tag == "figcaption"]
            if im:
                s = img_md(im[0], warnings)
                if cap:
                    s += f"\n*{inline(cap[0], warnings).strip()}*"
                parts.append(s)
        elif t == "img":
            parts.append(img_md(k, warnings))
        elif t == "pre":
            parts.append("```\n" + k.text().strip("\n") + "\n```")
        elif t in ("div", "section", "article", "span", "figcaption", "table"):
            s = block(k, warnings, depth)
            if s:
                parts.append(s)
    return "\n\n".join(parts)


def to_md(root, warnings):
    return re.sub(r"\n{3,}", "\n\n", block(root, warnings)).strip() + "\n"


def md_to_html(md):
    """Minimal MD->HTML for our own constrained output (headings, p, lists, bq, hr, links, em/strong, img)."""
    def inl(s):
        s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        s = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", r'<img src="\2" alt="\1">', s)
        s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
        s = re.sub(r"\*\*\*(.+?)\*\*\*", r"<strong><em>\1</em></strong>", s)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<em>\1</em>", s)
        return s.replace("  \n", "<br>")
    out = []
    for b in re.split(r"\n{2,}", md.strip()):
        if b.startswith("#"):
            m = re.match(r"(#+)\s+(.*)", b)
            out.append(f"<h{len(m[1])}>{inl(m[2])}</h{len(m[1])}>")
        elif b == "---":
            out.append("<hr>")
        elif b.startswith(">"):
            out.append("<blockquote><p>" + inl(" ".join(ln.lstrip("> ") for ln in b.split("\n"))) + "</p></blockquote>")
        elif re.match(r"^(-|\d+\.) ", b):
            tag = "ol" if b[0].isdigit() else "ul"
            lis = "".join(f"<li>{inl(re.sub(r'^(-|\d+\.) ', '', ln.strip()))}</li>" for ln in b.split("\n"))
            out.append(f"<{tag}>{lis}</{tag}>")
        else:
            out.append(f"<p>{inl(b)}</p>")
    return "\n".join(out) + "\n"


# ── platform profiles ───────────────────────────────────────────────────────
def footer(platform, canon, title):
    if platform == "medium":
        return (f"*This story first appeared on [Token Wisdom]({canon}). "
                f"The full version, with sources and the Lexicon terms it uses, lives there.*")
    return (f"*Originally published at [tokenwisdom.org]({canon}). "
            f"Token Wisdom is the newsletter of record for the future of now.*")


def render(post, platform, keep_refs=True, keep_author=False):
    warnings = []
    root = parse(post["html"] or "")
    clean(root, warnings)
    idx = split_author_and_refs(root)
    kids = root.kids
    # cut sections we handle explicitly
    cut = set()
    if "author" in idx and not keep_author:
        end = idx.get("refs", len(kids)) if idx["author"] < idx.get("refs", len(kids)) else len(kids)
        cut.update(range(idx["author"], end))
        warnings.append("dropped 'About the Author' block (re-add a platform-appropriate bio)")
    if "refs" in idx and not keep_refs:
        cut.update(range(idx["refs"], len(kids)))
        warnings.append("dropped References block (--no-refs)")
    root.kids = [k for i, k in enumerate(kids) if i not in cut]
    body = to_md(root, warnings)
    # remove duplicate leading <hr> and orphan emptied sections
    body = re.sub(r"^(---\n\n)+", "", body)
    canon = f"{SITE}/posts/{post['slug']}"
    subtitle = re.sub(r"^W\d+\s*[-—–]\s*", "", (post.get("custom_excerpt") or "").strip())
    subtitle = re.sub(r"\s+", " ", subtitle)
    words = len(body.split())
    meta = {
        "title": post["title"].strip(), "subtitle": subtitle, "canonical": canon,
        "published": post["published_at"][:10], "source_words": len((post["plaintext"] or "").split()),
        "export_words": words, "platform": platform,
        "tags": [t["name"] for t in post["tags"] if not t["slug"].startswith("hash-")
                 and t["slug"] not in ("a-closer-look",)],
    }
    if post["visibility"] != "public":
        warnings.insert(0, f"!! visibility={post['visibility']}: members/paid content - do NOT syndicate without owner OK")
    if any(t["slug"] == "hash-unlisted" for t in post["tags"]):
        warnings.insert(0, "!! tagged #unlisted on the site: owner hid this post - confirm before syndicating")
    if re.search(r"\b(this week|yesterday|just announced)\b", body, re.I):
        warnings.append("dated phrasing found (e.g. 'this week'): re-check temporal claims before posting")
    body = re.sub(r"(\n+---)+\s*$", "", body.rstrip())
    md = body + "\n\n---\n\n" + footer(platform, canon, post["title"]) + "\n"
    return meta, md, warnings


def front_matter(meta):
    lines = ["---"]
    for k, v in meta.items():
        lines.append(f"{k}: {json.dumps(v, ensure_ascii=False)}")
    lines.append("---\n")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slug", nargs="?")
    ap.add_argument("--platform", choices=["markdown", "substack", "beehiiv", "medium"], default="markdown")
    ap.add_argument("--out", default=str(ROOT / "syndication/out"))
    ap.add_argument("--stdout", action="store_true")
    ap.add_argument("--no-refs", action="store_true", help="drop the References section")
    ap.add_argument("--keep-author", action="store_true")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()
    posts = json.load(open(ROOT / "data/all_posts.json"))
    if a.list or not a.slug:
        for p in sorted(posts, key=lambda p: p["published_at"], reverse=True):
            print(p["published_at"][:10], p["slug"])
        return
    post = next((p for p in posts if p["slug"] == a.slug), None)
    if not post:
        sys.exit(f"no such slug: {a.slug}")
    meta, md, warnings = render(post, a.platform, keep_refs=not a.no_refs, keep_author=a.keep_author)
    doc = front_matter(meta) + "\n" + md
    if a.stdout:
        print(doc)
    else:
        out = Path(a.out)
        out.mkdir(parents=True, exist_ok=True)
        p = out / f"{a.slug}.{a.platform}.md"
        p.write_text(doc)
        if a.platform in ("beehiiv", "medium"):
            (out / f"{a.slug}.{a.platform}.html").write_text(md_to_html(md))
        print(f"wrote {p} ({meta['export_words']} words from {meta['source_words']})")
    for w in warnings:
        print("  ! " + w, file=sys.stderr)


if __name__ == "__main__":
    main()
