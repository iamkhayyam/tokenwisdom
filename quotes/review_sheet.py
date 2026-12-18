#!/usr/bin/env python3
"""review_sheet.py — contact sheets of the final frame of each clip, for quick visual review.
  python3 quotes/review_sheet.py quotes/out/batch1"""
import sys, json
from pathlib import Path
from PIL import Image
d = Path(sys.argv[1]).resolve()
log = json.loads((d / "render_log.json").read_text())
for fmt, cell, cols in (("square", (540, 540), 3), ("portrait", (432, 540), 4), ("story", (338, 600), 5)):
    ps = [Path(r["poster"]) for r in log if r["format"] == fmt]
    if not ps: continue
    rows = -(-len(ps) // cols)
    sh = Image.new("RGB", (cols * (cell[0] + 10) - 10, rows * (cell[1] + 10) - 10), "#777")
    for k, p in enumerate(ps):
        sh.paste(Image.open(p).convert("RGB").resize(cell), ((k % cols) * (cell[0] + 10), (k // cols) * (cell[1] + 10)))
    sh.save(d / f"review_{fmt}.png"); print("wrote", d / f"review_{fmt}.png")
