#!/usr/bin/env python3
"""Read-only audit of pre-cutoff Token Wisdom posts.

Reads data/*.json, images/ and docs/content/images (never writes outside audit/).
Writes audit/pre_cutoff.csv, audit/pre_cutoff.json and audit/REPORT.md.
No network access. External links/images are counted but cannot be verified here.

    python3 audit/audit.py
"""
import csv, json, re, sys, collections
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(__file__).resolve().parent
CUTOFF = "2023-12-18"          # published_at date on/after this is PROTECTED
ESSAY_TAG = "👁️ A Closer Look"
GHOST_HOSTS = {"ghost-production-198e.up.railway.app", "tokenwisdom.ghost.io"}
SITE_HOSTS = GHOST_HOSTS | {"tokenwisdom.org", "www.tokenwisdom.org", "iamkhayyam.github.io"}
PLACEHOLDER_HOSTS = {"www.example.com", "example.com", "localhost"}

posts = json.load(open(ROOT / "data/all_posts.json"))
for _p in posts:
    for _k in ("html", "plaintext"):
        _p[_k] = _p.get(_k) or ""
pages = json.load(open(ROOT / "data/all_pages.json"))
for _p in pages:
    _p["html"] = _p.get("html") or ""
tags_all = json.load(open(ROOT / "data/all_tags.json"))
img_map = json.load(open(ROOT / "data/post_image_map.json"))
img_map.update(json.load(open(ROOT / "data/tag_image_map.json")))
img_files = {p.name for p in (ROOT / "images/posts").glob("*")} | \
            {p.name for p in (ROOT / "docs/content/images").glob("*")}
slugs = {p["slug"] for p in posts}
page_slugs = {p["slug"] for p in pages}
tag_slugs = {t["slug"] for t in tags_all}
size_strip = re.compile(r"/content/images/(?:size/[^/]+/)+")


def day(p): return p["published_at"][:10]
def pre(p): return day(p) < CUTOFF
def words(p): return len(p["plaintext"].split())
def tagnames(p): return [t["name"] for t in p["tags"]]


def href_slug(url):
    """Return (kind, slug) for an internal link, else None."""
    u = urlparse(url)
    if u.netloc and u.netloc not in SITE_HOSTS:
        return None
    path = u.path.strip("/")
    if path.startswith(("tag/", "tags/")):
        return ("tag", re.sub(r"\.html$", "", path.split("/", 1)[1].strip("/")))
    if not path or path.startswith(("content/", "author", "authors", "ghost", "rss", "public")):
        return None
    parts = path.split("/")
    last = re.sub(r"\.html$", "", parts[-1])
    if last in tag_slugs and len(parts) == 1 or last in ("signup", "signin", "subscribe", "account"):
        return None            # tag landing or membership page, not a post
    return ("post", last)       # handles /slug/, /posts/slug.html and /<tag>/<slug>/


# ---- inbound links (from every other post and page) ----
inbound = collections.defaultdict(set)
broken_internal = collections.defaultdict(list)
for src in posts + pages:
    for m in re.finditer(r'<a [^>]*href="([^"]+)"', src["html"]):
        r = href_slug(m.group(1))
        if not r:
            continue
        kind, s = r
        if kind == "post":
            if s in slugs and s != src["slug"]:
                inbound[s].add(src["slug"])
            elif s not in slugs and s not in page_slugs and s != src["slug"]:
                broken_internal[src["slug"]].append(m.group(1))
        elif kind == "tag" and s not in tag_slugs:
            broken_internal[src["slug"]].append(m.group(1))


def image_status(p):
    urls = [m.group(1) for m in re.finditer(r'<img [^>]*src="([^"]+)"', p["html"])]
    if p["feature_image"]:
        urls.append(p["feature_image"])
    missing, ext = [], 0
    for u in urls:
        host = urlparse(u).netloc
        if host in GHOST_HOSTS:
            local = img_map.get(u) or img_map.get(size_strip.sub("/content/images/", u))
            if not local or local not in img_files:
                missing.append(u)
        elif host:
            ext += 1
    return len(urls), missing, ext


def link_flags(p):
    f, hrefs = [], re.findall(r'<a [^>]*href="([^"]*)"', p["html"])
    ph = [h for h in hrefs if urlparse(h).netloc in PLACEHOLDER_HOSTS]
    empty = [h for h in hrefs if h.strip() in ("", "#")]
    if ph: f.append(f"{len(ph)} placeholder link(s)")
    if empty: f.append(f"{len(empty)} empty link(s)")
    if broken_internal.get(p["slug"]): f.append(f"{len(broken_internal[p['slug']])} internal link(s) to unknown slug")
    return f


def norm_tag(n): return re.sub(r"[^a-z0-9]+", " ", n.lower()).strip()


def tag_flags(p):
    f, names = [], tagnames(p)
    topical = [n for n in names if not n.startswith("#")]
    if not topical: f.append("no topical tag")
    if len(topical) > 8: f.append(f"{len(topical)} topical tags")
    if "#unlisted" in names: f.append("#unlisted internal tag")
    if ESSAY_TAG not in names: f.append("no essay tag")
    if any("  " in n for n in names): f.append("double-space tag name")
    return f


# ---- duplicates (shingle Jaccard over all posts) ----
def shingles(p):
    w = re.findall(r"\w+", p["plaintext"].lower())
    return {" ".join(w[i:i + 6]) for i in range(0, max(len(w) - 5, 0), 3)}

sh = {p["slug"]: shingles(p) for p in posts}
dups = collections.defaultdict(list)
for i, a in enumerate(posts):
    for b in posts[i + 1:]:
        if not (pre(a) or pre(b)):
            continue
        sa, sb = sh[a["slug"]], sh[b["slug"]]
        if not sa or not sb:
            continue
        j = len(sa & sb) / len(sa | sb)
        same_title = a["title"].strip().lower() == b["title"].strip().lower()
        base = lambda s: re.sub(r"-\d+$", "", s)
        if j >= 0.5 or same_title or base(a["slug"]) == base(b["slug"]):
            dups[a["slug"]].append((b["slug"], round(j, 2)))
            dups[b["slug"]].append((a["slug"], round(j, 2)))


# ---- proposals: human-reviewed judgement, see REASONS ----
# Publication focus (per README/PRODUCT): tech, AI and futures essays and weekly editions.
# KEEP = on-theme and substantive; CULL = off-theme, thin, or superseded; FIX = on-theme but needs repair.
REASONS = {}
def rule(slug_prefix, verdict, reason):
    REASONS[slug_prefix] = (verdict, reason)

def propose(p, facts):
    s = p["slug"]
    y = day(p)[:4]
    inb = len(facts["inbound"])
    names = set(tagnames(p))
    if s in REASONS:
        return REASONS[s]
    if y <= "2015":
        v, r = "cull", "2013-15 general-interest/blogging piece (career, LinkedIn, Medium, life advice); outside tech/AI/futures focus"
        if words(p) < 200: r += "; also thin (<200 words)"
        if inb: v, r = "fix", f"{r}; BUT {inb} inbound link(s), so decide before culling"
        return v, r
    ai_like = names & {"A.I. (and Subsets)", "Generative AI", "LLMs - Language Models", "ANI \\ AGI \\ ASI",
                       "Explainable AI", "Prompt \\ Engineering", "OpenAI + e/acc", "Emerging Tech", "Deep Tech"}
    if names & {"LayerZero Networks", "Bitcoin \\ Ordinals"}:
        return "cull", "crypto/DLT product commentary from the pre-AI era; off the current AI/futures focus"
    if words(p) < 350:
        v, r = "cull", f"short ({words(p)} words) and not an essay; thin for the publication"
        if inb: v, r = "fix", f"short ({words(p)} words) but {inb} inbound link(s); decide"
        return v, r
    if ai_like or names & {"Big Tech", "Technology", "Future of Work", "Ethics \\ Principles", "Privacy"}:
        return "keep", "on-theme tech/AI piece with substantive length; candidate to retag as essay if Khayyam agrees"
    return "cull", "life-advice/general business piece; off the tech/AI/futures focus"


rows = []
for p in sorted([p for p in posts if pre(p)], key=lambda p: p["published_at"]):
    n_img, missing, ext = image_status(p)
    facts = {"inbound": sorted(inbound.get(p["slug"], []))}
    lf, tf = link_flags(p), tag_flags(p)
    issues = []
    if missing: issues.append(f"{len(missing)}/{n_img} Ghost image(s) not in local backup")
    issues += lf + tf
    d = [f"{s} ({j})" for s, j in dups.get(p["slug"], [])]
    if d: issues.append("possible duplicate of " + ", ".join(d))
    if p["visibility"] != "public": issues.append(f"visibility={p['visibility']}")
    if not p["feature_image"]: issues.append("no feature image")
    if not (p.get("custom_excerpt") or p.get("meta_description")): issues.append("no excerpt/meta description")
    verdict, reason = propose(p, facts)
    rows.append({
        "title": p["title"], "slug": p["slug"], "published": day(p),
        "tags": "; ".join(tagnames(p)), "words": words(p),
        "essay_tag": ESSAY_TAG in tagnames(p), "visibility": p["visibility"],
        "inbound_count": len(facts["inbound"]), "inbound_from": ", ".join(facts["inbound"]),
        "images_total": n_img, "images_missing_local": len(missing), "external_images_unverified": ext,
        "issues": " | ".join(issues), "proposal": verdict, "reason": reason,
    })

with open(OUT / "pre_cutoff.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
json.dump(rows, open(OUT / "pre_cutoff.json", "w"), indent=2, ensure_ascii=False)

# ---- report ----
cnt = collections.Counter(r["proposal"] for r in rows)
inwin = [p for p in posts if not pre(p)]
win_dups = sum(1 for p in inwin if dups.get(p["slug"]))
L = []
A = L.append
A("# Token Wisdom pre-cutoff audit\n")
A(f"Generated by `audit/audit.py` (read-only). Cutoff: `published_at` date < **{CUTOFF}** is in scope; on or after is protected and untouched.\n")
A(f"- Posts total: {len(posts)}; pre-cutoff: **{len(rows)}**; protected window: {len(inwin)}")
A(f"- Pre-cutoff posts carrying `{ESSAY_TAG}`: **{sum(r['essay_tag'] for r in rows)}** (essays are all in the protected window; the cull cannot touch an essay)")
A(f"- Proposals: **{cnt['keep']} keep, {cnt['fix']} fix, {cnt['cull']} cull**")
A(f"- Pre-cutoff by year: " + ", ".join(f"{y}: {n}" for y, n in sorted(collections.Counter(r['published'][:4] for r in rows).items())))
A("- Verified here: internal links, local image presence, tags, word counts, duplicates. **Not verifiable here (no network):** external links, hotlinked external images, tokenwisdom.org/Ghost.\n")
A("## Decisions needed from Khayyam\n")
A("1. Approve, edit or reject each **cull** row below. Nothing is removed until you say yes.")
A("2. Rows marked **fix** have inbound links or other reasons not to cull blindly: pick keep or cull.")
A("3. The 2023 AI posts proposed **keep**: do you want them retagged `👁️ A Closer Look`? (They sit outside the protected window, so retagging is allowed but still needs your yes.)")
A("4. Send the list from the `/iamkhayyam - #skillz` session (local to your Mac, unreachable from the cloud). Its fixes are not matched here yet.")
A("5. Any actual removal needs a Ghost-side deletion, then `backup.py --allow-removals`, which is your call alone; the old Ghost is down and the new one is empty, so removal is blocked until the import chip lands.\n")
A("## Proposed cull list\n")
A("| Date | Title | Slug | Words | Inbound | Reason |\n|---|---|---|---|---|---|")
for r in rows:
    if r["proposal"] == "cull":
        A(f"| {r['published']} | {r['title']} | `{r['slug']}` | {r['words']} | {r['inbound_count']} | {r['reason']} |")
A("\n## Fix / decide\n")
A("| Date | Title | Slug | Why |\n|---|---|---|---|")
for r in rows:
    if r["proposal"] == "fix":
        A(f"| {r['published']} | {r['title']} | `{r['slug']}` | {r['reason']} |")
A("\n## Keep\n")
A("| Date | Title | Slug | Words | Reason |\n|---|---|---|---|---|")
for r in rows:
    if r["proposal"] == "keep":
        A(f"| {r['published']} | {r['title']} | `{r['slug']}` | {r['words']} | {r['reason']} |")
A("\n## Per-post issues (pre-cutoff)\n")
A("| Slug | Issues |\n|---|---|")
for r in rows:
    if r["issues"]:
        A(f"| `{r['slug']}` | {r['issues']} |")
A("\n## Site-wide findings (informational; protected window is not touched)\n")
allnames = collections.Counter(n for p in posts for n in tagnames(p))
A(f"- `#Import 2026-07-03 20:09` is on {allnames['#Import 2026-07-03 20:09']} of {len(posts)} posts: an import artefact. Remove the tag in Ghost when convenient (tag-only change; touches protected posts, so needs your yes).")
A(f"- `#unlisted` is on {allnames['#unlisted']} posts, {sum(1 for p in posts if pre(p) and '#unlisted' in tagnames(p))} of them pre-cutoff.")
norm = collections.defaultdict(set)
for n in allnames: norm[norm_tag(n)].add(n)
near = [sorted(v) for v in norm.values() if len(v) > 1]
A(f"- Near-duplicate tag names: {near if near else 'none'}")
A(f"- Tags with a double space or odd glyph: {[n for n in allnames if '  ' in n or '≠' in n]}")
ph = sum(1 for p in posts if any(urlparse(h).netloc in PLACEHOLDER_HOSTS for h in re.findall(r'href=\"([^\"]*)\"', p['html'])))
A(f"- Posts with placeholder (`example.com`) links: {ph}")
A(f"- Posts with internal links to an unknown slug: {len(broken_internal)}")
A(f"- Duplicates: only pairs with at least one pre-cutoff post are checked (same title, same slug ignoring a numeric suffix, or >=50% 6-word-shingle overlap). Pairs found: {sum(1 for r in rows if 'possible duplicate' in r['issues'])} post(s). Window-only duplicates are out of scope.")
A(f"- Posts hosted/linked on the dead Ghost host `ghost-production-198e` in HTML: {sum(1 for p in posts if 'ghost-production-198e' in p['html'])}; the site build localizes mapped images, but unmapped ones would 404 once that host is gone.")
A(f"- Posts with at least one Ghost-hosted image missing from the local backup: {sum(1 for p in posts if image_status(p)[1])} (pre-cutoff: {sum(1 for r in rows if r['images_missing_local'])}).")
(OUT / "REPORT.md").write_text("\n".join(L) + "\n")
print(f"{len(rows)} pre-cutoff rows; {dict(cnt)}")
