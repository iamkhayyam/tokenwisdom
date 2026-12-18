#!/usr/bin/env python3
"""Fail if a site chrome string regains an em dash.

Two checks, both read-only:

  python3 tests/chrome_dashes.py             static: scan generators, templates and assets/*.js for em dashes
                                             inside string literals that reach a reader
  python3 tests/chrome_dashes.py --docs DIR  built site: no em dash in any <title>, aria-label, tag
                                             description, Lexicon label or search overlay copy, and no
                                             "W14." style prefix left in an essay deck

Comments, docstrings, CSS and JS comments and build-log prints are ignored. Regexes that parse dashes
out of Ghost text are ignored on purpose: Ghost still serves em dashes until the same edits are pushed
there, so the parsers must keep reading them.

Allowed on purpose (decided with the owner's defaults):
  * the attribution line "[em] Author" under quotes (render_email.py)
  * the decorative THE FINE PRINT banner (generate_about.py)
Out of scope, listed in EXEMPT_FILES: outbound social copy (zernio.py), operator console messages.
"""
import ast
import io
import re
import sys
import tokenize
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EM = "—"
EXEMPT_FILES = {"zernio.py", "r2_sync.py", "make_brand_assets.py", "make_social_cards.py",
                "mockup_lexicon.py", "algolia_index.py", "payload_overlay.py"}
ALLOWED_SUBSTRINGS = ("F I N E &nbsp; P R I N T", "ep['attribution']")
PARSER_HINT = re.compile(r"split\(|re\.(?:sub|match|split|search)\(|\.strip\(|\.replace\(")
PRINT_HINT = re.compile(r"\bprint\(|sys\.exit\(|console\.\w+\(")


def spans(rx, src, flags=re.S):
    return [(m.start(), m.end()) for m in re.finditer(rx, src, flags)]


def static_failures():
    bad = []
    files = [p for p in sorted(ROOT.glob("*.py")) if p.name not in EXEMPT_FILES]
    files += sorted((ROOT / "assets").glob("*.js"))
    for path in files:
        src = path.read_text(encoding="utf-8", errors="ignore")
        if EM not in src and "&mdash;" not in src:
            continue
        line_starts = [0]
        for line in src.split("\n"):
            line_starts.append(line_starts[-1] + len(line) + 1)
        comments, docs = [], []
        if path.suffix == ".py":
            try:
                for t in tokenize.generate_tokens(io.StringIO(src).readline):
                    if t.type == tokenize.COMMENT:
                        comments.append((line_starts[t.start[0] - 1] + t.start[1], line_starts[t.end[0] - 1] + t.end[1]))
                for n in ast.walk(ast.parse(src)):
                    if isinstance(n, (ast.Module, ast.FunctionDef, ast.ClassDef, ast.AsyncFunctionDef)):
                        b = n.body
                        if b and isinstance(b[0], ast.Expr) and isinstance(getattr(b[0], "value", None), ast.Constant) \
                                and isinstance(b[0].value.value, str):
                            docs.append((line_starts[b[0].lineno - 1] + b[0].col_offset,
                                         line_starts[b[0].end_lineno - 1] + b[0].end_col_offset))
            except Exception as exc:  # unparseable file: fail loudly instead of skipping
                bad.append(f"{path.name}: could not parse ({exc})")
                continue
        blocks = spans(r"/\*.*?\*/", src) + spans(r"<!--.*?-->", src)
        js_line = [(m.start(), m.end()) for m in re.finditer(r"(?<![:\"'\w])//[^\n]*", src)]
        skip = comments + docs + blocks + js_line
        for m in re.finditer(EM + "|&mdash;", src):
            p = m.start()
            if any(a <= p < b for a, b in skip):
                continue
            line_no = src.count("\n", 0, p) + 1
            text = src[line_starts[line_no - 1]:line_starts[line_no] - 1].strip()
            if any(s in text for s in ALLOWED_SUBSTRINGS) or PARSER_HINT.search(text) or PRINT_HINT.search(text):
                continue
            bad.append(f"{path.name}:{line_no}: {text[:110]}")
    return bad


def docs_failures(docs):
    docs = Path(docs)
    bad = []
    patterns = {
        "title": re.compile(r"<title>(.*?)</title>", re.S),
        "aria-label": re.compile(r'aria-label="([^"]*)"'),
    }
    n = 0
    for f in docs.rglob("*.html"):
        if f.name.startswith("._"):
            continue
        h = f.read_text(encoding="utf-8", errors="ignore")
        n += 1
        rel = f.relative_to(docs)
        for name, rx in patterns.items():
            for m in rx.finditer(h):
                if EM in m.group(1) or "&mdash;" in m.group(1):
                    bad.append(f"{rel}: {name} has an em dash: {m.group(1)[:80]}")
        for cls in ("term-def-src", "tws-hint", "col-ama-hint", "term-h3-count", "nf-dek", "ama-archive-empty"):
            for m in re.finditer(r'class="[^"]*\b' + cls + r'\b[^"]*"[^>]*>(.*?)</', h, re.S):
                if EM in m.group(1) or "&mdash;" in m.group(1):
                    bad.append(f"{rel}: .{cls} has an em dash")
        m = re.search(r'<p class="essay-deck">([^<]*)', h)
        if m and re.match(r"\s*W\d{1,2}[.:]\s", m.group(1)):
            bad.append(f"{rel}: essay deck keeps its week prefix: {m.group(1)[:40]}")
        if re.search(r"<title>\s*</title>", h):
            bad.append(f"{rel}: empty <title>")
    tags_idx = docs / "tags" / "index.html"
    if tags_idx.exists() and n == 0:
        bad.append("no html files found")
    return bad, n


def main():
    failures = []
    if "--docs" in sys.argv:
        d = sys.argv[sys.argv.index("--docs") + 1]
        bad, n = docs_failures(d)
        print(f"built site: {n} pages checked")
        failures += bad
    else:
        failures += static_failures()
        print("static scan: generators, templates and assets/*.js")
    for f in failures[:60]:
        print("FAIL", f)
    if len(failures) > 60:
        print(f"... and {len(failures) - 60} more")
    print("OK" if not failures else f"{len(failures)} failure(s)")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
