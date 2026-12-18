#!/usr/bin/env python3
"""
select_quotes.py — find standalone, quotable sentences in Token Wisdom.

Sources (all in-repo):
  * essays   data/all_posts.json  (public essays; newsletter editions and
             #unlisted posts are skipped unless --include-editions)
  * lexicon  data/lexicon.json    (hand-written definitions only)
  * pdf      quotes/pdf_candidates.json (optional; see README "PDF side")

Quotes are NEVER rewritten. A candidate is a contiguous run of one or two
sentences copied character-for-character from the source (whitespace inside a
paragraph is collapsed; nothing else changes). `verify()` re-checks that every
quote is a substring of the source text after that same whitespace collapse.

Usage:
  python3 quotes/select_quotes.py --slug the-cost-of-being-right --top 10
  python3 quotes/select_quotes.py --all --top 120 --out quotes/candidates.json
"""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
SITE = "https://tokenwisdom.org"
AUTHOR = "Khayyam Wakil"

# ── Text cleanup ────────────────────────────────────────────────────────────
HEADER_END = "NotebookLM ➡ Token Wisdom ✨"        # podcast blurb is not the author's prose
TAIL_MARKERS = re.compile(
    r"^\s*(References?|Sources?|Bibliography|Footnotes?|Endnotes?|Further reading|"
    r"Corpus self-references.*|Note on what is not cited.*)\s*:?\s*$", re.I | re.M)
HASHTAG_LINE = re.compile(r"^\s*(#\w+\s*){3,}", re.M)


def is_newsletter(p): return any(t["slug"] == "worthafortune" for t in p["tags"])
def is_unlisted(p):   return any(t["slug"] == "hash-unlisted" for t in p["tags"])


def essay_body(plain: str) -> str:
    t = plain.replace(" ", " ")
    # Podcast-blurb header: "W21 •A• Title ✨ - NotebookLM ➡ Token Wisdom ✨<blurb>…NotebookLM ➡ Token Wisdom ✨"
    first = t.find(HEADER_END)
    if first != -1 and first < 400:
        second = t.find(HEADER_END, first + len(HEADER_END))
        if second != -1 and second < 4000:
            t = t[second + len(HEADER_END):]
    m = TAIL_MARKERS.search(t)
    if m: t = t[:m.start()]
    m = HASHTAG_LINE.search(t)
    if m: t = t[:m.start()]
    return t


def paragraphs(body: str) -> list[str]:
    out = []
    for blk in re.split(r"\n\s*\n", body):
        s = re.sub(r"\s+", " ", blk).strip()
        if s: out.append(s)
    return out


SENT_SPLIT = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9“‘\"'(])")
ABBREV = re.compile(r"\b(?:Mr|Mrs|Ms|Dr|Prof|St|vs|etc|e\.g|i\.e|U\.S|Inc|Corp|No)\.$")


def split_sentences(par: str) -> list[str]:
    raw = SENT_SPLIT.split(par)
    out: list[str] = []
    for s in raw:
        if out and ABBREV.search(out[-1]):
            out[-1] += " " + s
        else:
            out.append(s)
    return out


# ── Scoring ─────────────────────────────────────────────────────────────────
DANGLING_START = re.compile(
    r"^(this|that|these|those|it|its|they|them|their|he|she|his|her|and|but|so|or|nor|yet|"
    r"which|who|whom|whose|because|however|therefore|thus|also|then|still|instead|"
    r"such|both|either|neither|another|other|same|here|there|now|again|first|second|third|"
    r"finally|meanwhile|moreover|furthermore|additionally|indeed|in fact|of course|"
    r"the (former|latter|above|following|next|previous|same|other|second|first|third)|"
    r"as (i|we) (said|noted|mentioned|argued)|for (this|that|these|those)|"
    r"in (this|that|these|those)|at (this|that)|with (this|that)|to (this|that))\b", re.I)
# openers that read fine alone even though they look like connectives
OK_START = re.compile(r"^(it is|it was|it isn[’']t|it wasn[’']t|there is no|there is a|there are|here is|here[’']s|"
                      r"that is why|that[’']s the|this is the|this is not|this is a)\b", re.I)
INTERNAL_REF = re.compile(
    r"\b(above|below|earlier|later in|previous section|next section|this section|this essay|"
    r"this piece|this paper|see (figure|table|section)|figure \d|table \d|as (i|we) (said|noted|argued|wrote)|"
    r"the following|footnote|in part \w+|chapter \d|week \d|W\d\d)\b", re.I)
NEG_AFFIRM = re.compile(
    r"\b(is not|isn[’']t|are not|aren[’']t|was not|wasn[’']t|not (a|an|the|about|because|what|who|just|only)|"
    r"never|no longer|nobody|no one|nothing|rather than|instead of|isn[’']t .* it[’']s|not .*, but)\b", re.I)
CONTRAST = re.compile(r"(;|—| but | yet |, not |\bnot\b.*\bbut\b|\bthan\b|\bwithout\b|\bonly when\b|\bunless\b)", re.I)
UNIVERSAL = re.compile(r"\b(always|every|everything|everyone|nothing|nobody|never|only|all|none|each)\b", re.I)
DEFINITIONAL = re.compile(r"^(the|a|an)\s+[\w\- ]{2,40}\s+(is|are|was)\s+(the|a|an|not|what|how|why|just|only)\b", re.I)
FIRST_PERSON = re.compile(r"\b(i|my|me)\b", re.I)
ABSTRACT_FILLER = re.compile(r"\b(very|really|quite|somewhat|perhaps|maybe|arguably|various|several|numerous|"
                             r"in order to|it is important|it should be noted|a number of)\b", re.I)
JARGON_BAD = re.compile(r"(https?://|www\.|\[\d+\]|\bet al\b|\bibid\b|@\w+|#\w+|\$\d|%|\d{4,})")
QUOTE_CHARS = re.compile(r"[“”\"]|(?<!\w)[‘'](?=\w).*?[’'](?!\w)")


# Phrasing that reads as boilerplate rather than a distinct claim
STOCK = re.compile(r"\b(not (just|only|merely)|isn[’']t just|profound|incredible|landscape|tapestry|navigate|crucial|"
                   r"essential|transformative|game[- ]changer|paradigm|unprecedented|in today[’']s|in the age of|"
                   r"fascinating|exciting|powerful|robust|leverage|ecosystem|holistic|rather than)\b", re.I)


def words(s): return re.findall(r"[\w’'\-]+", s)


def score_text(text: str, *, standalone_par: bool, n_sent: int, par_len: int) -> tuple[float, list[str]]:
    """Return (score, reasons). Hard rejects return (-1, [why])."""
    w = words(text)
    n = len(w)
    if not (6 <= n <= 32) or not (35 <= len(text) <= 190):
        return -1, ["length"]
    if text.endswith("?") and n_sent == 1 and n > 14:
        return -1, ["long question"]
    if JARGON_BAD.search(text):  return -1, ["citation/url/number noise"]
    if QUOTE_CHARS.search(text): return -1, ["contains quoted speech (may be someone else's words)"]
    if INTERNAL_REF.search(text): return -1, ["internal reference"]
    if text[-1] not in ".!?…": return -1, ["fragment"]
    if text.count("(") != text.count(")"): return -1, ["unbalanced paren"]
    if DANGLING_START.match(text) and not OK_START.match(text):
        return -1, ["dangling opener"]
    if not re.search(r"\b(is|are|was|were|be|been|has|have|had|do|does|did|can|could|will|would|"
                     r"should|must|may|might|[a-z]{3,}(s|ed|ing))\b", text, re.I):
        return -1, ["no verb"]

    s, why = 0.0, []
    # ideal length 8–20 words
    if 8 <= n <= 20: s += 2.0; why.append("tight")
    elif n <= 26:    s += 1.0
    else:            s -= 0.5
    if NEG_AFFIRM.search(text): s += 2.0; why.append("negation→reframe")
    if CONTRAST.search(text):   s += 1.0; why.append("contrast")
    if UNIVERSAL.search(text):  s += 0.8; why.append("universal claim")
    if DEFINITIONAL.match(text) or re.search(r"\bis (the|a|an) [\w\- ]+ (of|for|that|between)\b", text):
        s += 1.0; why.append("definition-shaped")
    if re.search(r"\b(is|are) (a|an|the) [a-z\-]+ (problem|bet|trap|machine|tax|illusion|loop|layer|story|lie|weapon|"
                 r"mirror|map|ritual|substitute|symptom|feature|failure)\b", text, re.I): s += 0.7; why.append("named image")
    if standalone_par: s += 1.2; why.append("own paragraph")
    if n_sent == 2: s -= 0.3
    if text.endswith("!"): s -= 0.3
    if text.endswith("?"): s += 0.2
    if ABSTRACT_FILLER.search(text): s -= 1.0; why.append("hedging")
    if FIRST_PERSON.search(text): s -= 0.3
    # punchy relative to its paragraph
    if par_len > 400 and n <= 14: s += 0.6; why.append("punch in long paragraph")
    # rhythmic: parallel clauses separated by comma/semicolon of similar length
    parts = re.split(r"[;,:—]\s*", text)
    if len(parts) >= 2 and abs(len(parts[0].split()) - len(parts[1].split())) <= 2 and len(parts[0].split()) >= 3:
        s += 0.7; why.append("parallel rhythm")
    # penalise list-y / numeric / proper-noun-heavy
    caps = sum(1 for x in w[1:] if x[:1].isupper())
    if caps >= 4: s -= 1.0; why.append("name-heavy")
    if STOCK.search(text): s -= 1.5; why.append("stock phrasing")
    if n < 8: s -= 0.5
    return round(s, 2), why


def candidates_from_post(p: dict) -> list[dict]:
    body = essay_body(p["plaintext"])
    res = []
    for par in paragraphs(body):
        if re.match(r"^[“\"‘]", par) or par.startswith("—") or re.match(r"^\d+[.)]\s", par):
            continue   # epigraphs / attributions / numbered refs
        sents = split_sentences(par)
        standalone = len(sents) == 1
        for i, s in enumerate(sents):
            for span in (1, 2):
                if i + span > len(sents): continue
                txt = " ".join(sents[i:i + span])
                sc, why = score_text(txt, standalone_par=standalone, n_sent=span, par_len=len(par))
                if sc >= 0 and sc >= 2.5:
                    res.append({"text": txt, "score": sc, "why": why, "paragraph": par})
    return res


def source_for_post(p: dict) -> dict:
    return {
        "type": "essay",
        "slug": p["slug"],
        "title": p["title"],
        "date": p["published_at"][:10],
        "url": f"{SITE}/posts/{p['slug']}",
        "author": AUTHOR,
    }


def verify(text: str, source_text: str) -> bool:
    norm = lambda x: re.sub(r"\s+", " ", x.replace(" ", " "))
    return norm(text) in norm(source_text)


def lexicon_candidates() -> list[dict]:
    terms = json.loads((DATA / "lexicon.json").read_text())["terms"]
    out = []
    for t in terms:
        d = (t.get("definition") or "").strip()
        if len(d) < 70 or len(d) > 230 or "(" in d and ")" not in d: continue
        sents = split_sentences(d)
        sc, why = score_text(d, standalone_par=True, n_sent=len(sents), par_len=len(d))
        if sc < 0: continue
        out.append({"text": d, "score": round(sc + 0.5, 2), "why": why + ["lexicon definition"],
                    "source": {"type": "lexicon", "slug": t["slug"], "title": t["name"],
                               "date": (t.get("first") or {}).get("date", ""),
                               "url": f"{SITE}/lexicon/{t['slug']}", "author": AUTHOR,
                               "term": t["name"], "category": t.get("category")}})
    return out


def pdf_candidates() -> list[dict]:
    """Plug-in point: quotes/pdf_candidates.json, produced once PDFs are available.
    Each entry: {text, source:{type:'pdf', document, page, ...}}. Scored here the same way."""
    f = ROOT / "quotes" / "pdf_candidates.json"
    if not f.exists(): return []
    out = []
    for c in json.loads(f.read_text()):
        sc, why = score_text(c["text"], standalone_par=False, n_sent=1, par_len=len(c["text"]))
        if sc >= 0 and "document" in c.get("source", {}) and "page" in c["source"]:
            out.append({**c, "score": sc, "why": why})
    return out


def collect(slug: str | None, include_editions: bool, per_post: int) -> list[dict]:
    posts = json.loads((DATA / "all_posts.json").read_text())
    allc = []
    for p in posts:
        if slug and p["slug"] != slug: continue
        if is_unlisted(p) and not slug: continue
        if is_newsletter(p) and not include_editions: continue
        if is_newsletter(p) and include_editions:
            pass  # editions mix curated third-party text; flagged below
        cs = candidates_from_post(p)
        seen, picked = set(), []
        for c in sorted(cs, key=lambda c: -c["score"]):
            key = re.sub(r"\W+", "", c["text"].lower())[:60]
            if key in seen or any(c["text"] in q["text"] or q["text"] in c["text"] for q in picked): continue
            seen.add(key); picked.append(c)
            if len(picked) >= per_post: break
        for c in picked:
            c["source"] = source_for_post(p)
            if is_newsletter(p): c["source"]["warning"] = "edition: verify the sentence is the author's own, not a curated excerpt"
            assert verify(c["text"], p["plaintext"]), c["text"]
            c.pop("paragraph", None)
            allc.append(c)
    if not slug:
        allc += lexicon_candidates() + pdf_candidates()
    return sorted(allc, key=lambda c: -c["score"])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--slug"); ap.add_argument("--all", action="store_true")
    ap.add_argument("--include-editions", action="store_true")
    ap.add_argument("--per-post", type=int, default=4)
    ap.add_argument("--top", type=int, default=20)
    ap.add_argument("--out")
    a = ap.parse_args()
    if not (a.slug or a.all): ap.error("give --slug or --all")
    cs = collect(a.slug, a.include_editions, a.per_post)[: a.top]
    if a.out:
        Path(a.out).write_text(json.dumps(cs, ensure_ascii=False, indent=1))
        print(f"wrote {len(cs)} candidates → {a.out}")
    else:
        for c in cs:
            print(f"{c['score']:5.2f}  {c['text']}\n       [{', '.join(c['why'])}] {c['source']['slug']}\n")


if __name__ == "__main__":
    main()
