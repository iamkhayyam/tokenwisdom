#!/usr/bin/env python3
"""shortlist_md.py — render quotes/shortlist.json as a review table (quotes/shortlist.md).
Owner workflow: edit `status` in shortlist.json to "approved" / "vetoed" (or tell Claude the ids)."""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
L = json.loads((HERE / "shortlist.json").read_text())
out = ["# Quote shortlist (for owner veto)\n",
       f"{len(L)} candidates, ranked. Every line is copied verbatim from the source text and verified as a substring of it "
       "(`select_quotes.verify`). Auto signals come from the scorer; the *Why it works* column is an editorial note.\n",
       "Items marked ⚑ name a real person or company: confirm you want them as standalone clips.\n",
       "| # | Quote | Source | Why it works |", "|---|---|---|---|"]
FLAG = ("Mistral", "OpenAI", "Amazon", "Anthropic", "Sam", "Dario")
for q in L:
    s = q["source"]
    flag = " ⚑" if s["type"] == "essay" and s["slug"] in ("dear-sam", "dear-dario") else ""
    where = (f"[{s['title'].rstrip(',')}]({s['url']}), {s['date']}" if s["type"] == "essay"
             else f"Lexicon: [{s['term']}]({s['url']})")
    out.append(f"| {q['id']}{flag} | {q['text']} | {where} | {q['note']} |")
(HERE / "shortlist.md").write_text("\n".join(out) + "\n")
print("wrote quotes/shortlist.md")
