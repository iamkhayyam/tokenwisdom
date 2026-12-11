#!/usr/bin/env python3
"""Score Token Wisdom essays for upcycling and research-paper potential.

Read-only: reads data/all_posts.json, data/margin_notes.json, data/lexicon.json
and writes syndication/audit.csv and syndication/audit_ranked.md.

The scores are heuristics for triage, not judgement. A human (the owner) picks
from the shortlist. Signals are documented inline so they can be argued with.

    python3 syndication/audit.py
"""
import csv
import json
import re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(__file__).resolve().parent

NEWSLETTER_TAG = "worthafortune"  # mirrors generate_site.NEWSLETTER_TAG_SLUG


def is_newsletter(p):
    """Same rules as generate_site.is_newsletter (kept in sync by hand)."""
    slug, title = (p.get("slug") or "").lower(), (p.get("title") or "").lower()
    tags = [t.get("slug", "") for t in (p.get("tags") or [])]
    return (
        NEWSLETTER_TAG in tags
        or "pearls-of-wisdom" in slug
        or "token-wisdom-week" in slug
        or bool(re.search(r"pearls of wisdom", title))
        or bool(re.search(r"token wisdom\s*[\\/]\s*week", title))
        or bool(re.search(r"\d+(st|nd|rd|th)\s+edition", title))
    )


class LinkCounter(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.h2 = 0
        self.blockquotes = 0

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            href = dict(attrs).get("href") or ""
            if href.startswith("http"):
                self.links.append(href)
        elif tag in ("h2", "h3"):
            self.h2 += 1
        elif tag == "blockquote":
            self.blockquotes += 1


NEWS_HOOK = re.compile(
    r"\b(this week|yesterday|just announced|breaking|earlier today|last week|"
    r"this morning|announced (?:today|on)|press release|earnings call|"
    r"stock (?:rose|fell|jumped)|launch(?:ed|es) (?:today|this))\b", re.I)
CITE = re.compile(
    r"\b(et al\.?|arxiv|doi\.org|peer-reviewed|journal of|study (?:found|by|from)|"
    r"according to|researchers? (?:at|from|found)|paper (?:by|from|published)|"
    r"survey of|meta-analysis|working paper)\b", re.I)
FORMAL = re.compile(
    r"\b(framework|hypothesis|theorem|model|mechanism|taxonomy|thesis|"
    r"falsif\w+|empirical|axiom|constraint|equilibrium|incentive)\b", re.I)
NUMBERS = re.compile(r"\$?\d[\d,.]*\s?(?:%|percent|billion|million|trillion|x\b)", re.I)
YEAR = re.compile(r"\b(20[12]\d)\b")
FIRST_PERSON = re.compile(r"\b(I argue|my argument|my thesis|I believe|I'?ve (?:argued|written)|"
                          r"the thesis|here'?s the (?:argument|claim))\b", re.I)


def score(p, notes, lex_terms):
    text = p["plaintext"] or ""
    words = len(text.split())
    lc = LinkCounter()
    lc.feed(p["html"] or "")
    years = [int(y) for y in YEAR.findall(text)]
    pub_year = int(p["published_at"][:4])
    news = len(NEWS_HOOK.findall(text))
    cites = len(CITE.findall(text))
    formal = len(FORMAL.findall(text))
    nums = len(NUMBERS.findall(text))
    ext_links = len(set(lc.links))
    n_notes = len(notes.get(p["slug"], []))
    lt = sum(1 for t in lex_terms if t and len(t) > 5 and t in text.lower())

    # --- Evergreen (0-30): fewer news hooks, fewer dated-year mentions, age ---
    ever = 30.0
    ever -= min(news * 4, 14)
    recent_years = [y for y in years if y >= pub_year - 0]
    ever -= min(len(recent_years) * 0.8, 8)
    if pub_year <= 2023:
        ever -= 6  # 2023 AI/crypto pieces are mostly news-pegged
    if pub_year <= 2015:
        ever -= 4  # voice/platform context (Medium/LinkedIn 2013) is stale
    ever = max(ever, 0)

    # --- Length fit (0-15): 1,800-5,000 words is the sweet spot ---
    if words < 700:
        length = 0
    elif words < 1800:
        length = 6 + (words - 700) / 1100 * 6
    elif words <= 5000:
        length = 15
    else:
        length = 11  # long but splittable into a series

    # --- Argument strength proxies (0-20) ---
    arg = 0.0
    arg += min(lc.h2 * 1.2, 6)               # structured sections
    arg += min(len(FIRST_PERSON.findall(text)) * 2, 4)
    arg += 5 if p.get("custom_excerpt") else 0  # has a distilled claim
    arg += min(nums * 0.5, 5)

    # --- Richer related material (0-15) ---
    rich = min(n_notes * 1.0, 8) + min(lt * 0.25, 4) + min(ext_links * 0.4, 3)

    # --- Paper potential (0-100, separate axis) ---
    paper = (
        min(cites * 6, 24) + min(ext_links * 1.5, 18) + min(formal * 0.6, 20)
        + min(nums * 0.8, 10) + (10 if words >= 2500 else 0)
        + (8 if lc.h2 >= 4 else 0) + min(lc.blockquotes * 2, 6)
        + (4 if words >= 4000 else 0)
    )
    upcycle = round(ever + length + arg + rich, 1)
    return dict(
        slug=p["slug"], title=p["title"], date=p["published_at"][:10],
        words=words, visibility=p["visibility"],
        unlisted="hash-unlisted" in [t["slug"] for t in p["tags"]],
        series="a-closer-look" in [t["slug"] for t in p["tags"]],
        news_hooks=news, ext_links=ext_links, cite_phrases=cites,
        margin_notes=n_notes, lexicon_hits=lt, headings=lc.h2,
        evergreen=round(ever, 1), length_fit=round(length, 1),
        argument=round(arg, 1), related=round(rich, 1),
        upcycle=upcycle, paper=round(min(paper, 100), 1),
        tags=",".join(t["slug"] for t in p["tags"] if not t["slug"].startswith("hash-")),
    )


def main():
    posts = json.load(open(ROOT / "data/all_posts.json"))
    notes = json.load(open(ROOT / "data/margin_notes.json"))
    lex = json.load(open(ROOT / "data/lexicon.json"))
    terms = lex["terms"] if isinstance(lex, dict) and "terms" in lex else lex
    lex_terms = [str(t.get("term") or t.get("name") or "").lower() for t in terms] \
        if isinstance(terms, list) else [k.lower() for k in terms]
    essays = [p for p in posts if not is_newsletter(p)]
    rows = [score(p, notes, lex_terms) for p in essays]
    eligible = [r for r in rows if r["visibility"] == "public" and not r["unlisted"] and r["words"] >= 700]
    eligible.sort(key=lambda r: -r["upcycle"])
    for i, r in enumerate(eligible, 1):
        r["rank"] = i
    rows.sort(key=lambda r: -r["upcycle"])
    with open(OUT / "audit.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) + ["rank"], restval="")
        w.writeheader()
        w.writerows(rows)
    with open(OUT / "audit_ranked.md", "w") as f:
        f.write(f"# Essay audit (auto-generated)\n\n{len(essays)} essays; {len(eligible)} eligible "
                "(public, not #unlisted, >=700 words). Heuristic scores - see audit.py.\n\n"
                "| # | Date | Words | ACL | Upcycle | Paper | Title |\n|--|--|--|--|--|--|--|\n")
        for r in eligible:
            f.write(f"| {r['rank']} | {r['date']} | {r['words']} | {'Y' if r['series'] else ''} | {r['upcycle']} | {r['paper']} | "
                    f"{r['title'][:70]} (`{r['slug'][:40]}`) |\n")
        ex = [r for r in rows if r not in eligible]
        f.write(f"\n## Excluded ({len(ex)})\n\nNot public, `#unlisted`, or under 700 words.\n\n")
        for r in ex:
            why = [x for x, c in (("non-public", r["visibility"] != "public"),
                                  ("#unlisted", r["unlisted"]), ("short", r["words"] < 700)) if c]
            f.write(f"- {r['date']} {r['title'][:70]} ({', '.join(why)})\n")
    print(f"{len(rows)} essays scored, {len(eligible)} eligible -> syndication/audit_ranked.md")


if __name__ == "__main__":
    main()
