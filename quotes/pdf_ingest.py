#!/usr/bin/env python3
"""
pdf_ingest.py — the PDF side of the quote pipeline (editions + gap-filling documents).

The source PDFs are NOT in the repo (lexicon.py expects them at /Volumes/SSD/✨ TOKN on the owner's
computer). Once a folder of PDFs is reachable — uploaded, attached via Remote Control, or copied from
Drive — run:

  python3 quotes/pdf_ingest.py /path/to/pdf-folder --out quotes/pdf_candidates.json

It extracts text page by page (poppler `pdftotext -layout` is NOT used; plain reading order is better for
sentences), scores sentences with the same scorer as the essays, and writes candidates that carry
`document` and `page` — the two fields render_clips.py requires before it will render a PDF quote.

select_quotes.py picks quotes/pdf_candidates.json up automatically.

Authorship: editions mix the author's own prose with curated third-party excerpts. Every PDF candidate is
written with `needs_review: true` and sentences containing quotation marks are rejected by the scorer; a
human must confirm a line is the author's before it is promoted to the shortlist.
"""
from __future__ import annotations
import argparse, json, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import select_quotes as sq                              # noqa: E402


def pages(pdf: Path) -> list[str]:
    out = subprocess.run(["pdftotext", "-enc", "UTF-8", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    return out.split("\f")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder"); ap.add_argument("--out", default=str(HERE / "pdf_candidates.json"))
    ap.add_argument("--per-doc", type=int, default=8); ap.add_argument("--min-score", type=float, default=4.5)
    a = ap.parse_args()
    cands = []
    for pdf in sorted(Path(a.folder).rglob("*.pdf")):
        found = []
        for pno, txt in enumerate(pages(pdf), 1):
            # re-flow hard-wrapped lines inside paragraphs, then score like essay prose
            for par in re.split(r"\n\s*\n", txt):
                par = re.sub(r"-\n(?=[a-z])", "", par)          # de-hyphenate line breaks
                par = re.sub(r"\s+", " ", par).strip()
                if not par: continue
                sents = sq.split_sentences(par)
                for i, s in enumerate(sents):
                    for span in (1, 2):
                        if i + span > len(sents): continue
                        t = " ".join(sents[i:i + span])
                        sc, why = sq.score_text(t, standalone_par=len(sents) == 1, n_sent=span, par_len=len(par))
                        if sc >= a.min_score:
                            found.append({"text": t, "score": sc, "why": why, "page": pno})
        seen, picked = set(), []
        for c in sorted(found, key=lambda c: -c["score"]):
            k = re.sub(r"\W+", "", c["text"].lower())[:60]
            if k in seen: continue
            seen.add(k); picked.append(c)
            if len(picked) >= a.per_doc: break
        for c in picked:
            cands.append({"text": c["text"], "score": c["score"], "why": c["why"], "needs_review": True,
                          "source": {"type": "pdf", "document": pdf.name, "page": c["page"], "author": sq.AUTHOR,
                                     "title": pdf.stem, "date": "", "url": "https://tokenwisdom.org/"}})
        print(f"{pdf.name}: {len(picked)} candidates")
    Path(a.out).write_text(json.dumps(cands, ensure_ascii=False, indent=1))
    print(f"wrote {len(cands)} → {a.out}")


if __name__ == "__main__":
    main()
