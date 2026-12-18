#!/usr/bin/env python3
"""Build draft contents lists from local Token Wisdom .md and PDF files (read-only).

If a .md and a PDF share a name (the PDF is usually a print of the .md), the .md
is used and the PDF skipped. Front matter (title, date/published_at) is read
when present, else the first "# heading".

Usage:
    python3 book/tools/pdf_contents.py PDF_DIR [--out book/contents/pdf] [--match TOKN]

Scans PDF_DIR recursively for PDFs whose filename contains any --match string
(default "TOKN" and "acl___"; acl___ files are the A Closer Look essays), reads the first pages, and guesses for each: title, edition number,
week, date, word count. Writes, per year, a markdown contents file plus one
all.csv. Flags anything it could not read ("CHECK") instead of guessing.

Needs either `pypdf` (pip install pypdf) or poppler's `pdftotext`.
Reads files only; never modifies the PDFs and never publishes anything.
"""
import argparse, csv, os, re, shutil, subprocess, sys, datetime as dt

MONTHS = {m: i for i, m in enumerate(
    ["january", "february", "march", "april", "may", "june", "july",
     "august", "september", "october", "november", "december"], 1)}
MONTHS.update({k[:3]: v for k, v in list(MONTHS.items())})

ED_RE = re.compile(r"(\d{1,3})\s*(?:st|nd|rd|th)\s+edition", re.I)
WEEK_RE = re.compile(r"\b(?:week|w)\s*0?(\d{1,2})\b", re.I)
ISO_RE = re.compile(r"\b(20\d\d)-(\d\d)-(\d\d)\b")
LONG_RE = re.compile(r"\b(" + "|".join(sorted(MONTHS, key=len, reverse=True)) +
                     r")\.?\s+(\d{1,2})(?:st|nd|rd|th)?,?\s+(20\d\d)\b", re.I)


def read_pdf(path, max_pages=None):
    """Return (text, pdf_metadata_dict, page_count)."""
    try:
        from pypdf import PdfReader
        r = PdfReader(path)
        pages = r.pages if max_pages is None else r.pages[:max_pages]
        text = "\n".join((p.extract_text() or "") for p in pages)
        meta = {k.lstrip("/"): str(v) for k, v in (r.metadata or {}).items()}
        return text, meta, len(r.pages)
    except ImportError:
        pass
    if not shutil.which("pdftotext"):
        sys.exit("Install pypdf (pip install pypdf) or poppler (pdftotext).")
    cmd = ["pdftotext", "-layout"] + (["-l", str(max_pages)] if max_pages else []) + [path, "-"]
    text = subprocess.run(cmd, capture_output=True, text=True).stdout
    return text, {}, 0


def read_md(path):
    raw = open(path, encoding="utf-8", errors="replace").read()
    fm = {}
    m = re.match(r"---\s*\n(.*?)\n---\s*\n", raw, re.S)
    if m:
        for l in m.group(1).splitlines():
            k, _, v = l.partition(":")
            if v.strip() and not l.startswith((" ", "-")):
                fm[k.strip().lower()] = v.strip().strip("\"'")
        raw = raw[m.end():]
    h = re.search(r"^#\s+(.+)$", raw, re.M)
    return raw, fm, (h.group(1).strip() if h else "")


def pdf_date(meta):
    m = re.match(r"D:(\d{4})(\d\d)(\d\d)", meta.get("CreationDate", ""))
    return f"{m[1]}-{m[2]}-{m[3]}" if m else ""


def find_date(text):
    m = ISO_RE.search(text)
    if m:
        return m.group(0)
    m = LONG_RE.search(text)
    if m:
        try:
            return dt.date(int(m[3]), MONTHS[m[1].lower()], int(m[2])).isoformat()
        except ValueError:
            pass
    return ""


def clean_name(fn):
    s = os.path.splitext(os.path.basename(fn))[0]
    s = re.sub(r"^[^\w]*(?:TOKN|acl_+)[\s._\-–—:]*", "", s, flags=re.I)  # drop "✨ TOKN" / "acl___" prefix
    return s.replace("_", " ").strip()


def analyse(path):
    if path.lower().endswith(".md"):
        full, fm, h1 = read_md(path)
        first, pages2 = full[:3000], 0
        meta = {"Title": fm.get("title") or h1,
                "CreationDate": ""}
        fmdate = (fm.get("published_at") or fm.get("date") or "")[:10]
    else:
        first, meta, pages = read_pdf(path, max_pages=2)
        full, _, pages2 = read_pdf(path)
        fmdate = ""
    lines = [l.strip() for l in first.splitlines() if l.strip()]
    name = clean_name(path)
    head = " ".join(lines[:12])
    ed = ED_RE.search(name) or ED_RE.search(head)
    wk = WEEK_RE.search(name) or WEEK_RE.search(head)
    acl = os.path.basename(path).lower().startswith("acl_")  # "acl___" = A Closer Look essay
    kind = "essay" if acl else "edition" if (ed or re.search(r"token wisdom|pearls of wisdom", name, re.I) and wk) else "essay"
    title = meta.get("Title", "").strip() or (lines[0] if lines else "") or name
    if len(title) < 4 or title.lower().startswith("untitled"):
        title = name
    date = (fmdate if ISO_RE.fullmatch(fmdate) else "") or find_date(head) or find_date(full[:3000]) or pdf_date(meta)
    flags = []
    if not date:
        flags.append("no date")
    if kind == "edition" and not (ed and wk):
        flags.append("edition/week unclear")
    return {
        "kind": kind, "acl": "yes" if acl else "", "title": title, "filename": os.path.basename(path),
        "edition": ed.group(1) if ed else "", "week": wk.group(1) if wk else "",
        "date": date, "year": date[:4] if date else "unknown",
        "words": len(full.split()), "pages": pages2,
        "check": "; ".join(flags),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf_dir")
    ap.add_argument("--out", default="book/contents/pdf")
    ap.add_argument("--match", nargs="+", default=["TOKN", "acl___"],
                    help="filename substrings to include (default: TOKN acl___)")
    a = ap.parse_args()
    found = [os.path.join(d, f) for d, _, fs in os.walk(a.pdf_dir) for f in fs
             if f.lower().endswith((".pdf", ".md")) and any(m.lower() in f.lower() for m in a.match)]
    mds = {os.path.splitext(f)[0] for f in found if f.lower().endswith(".md")}
    files = sorted(f for f in found if f.lower().endswith(".md") or os.path.splitext(f)[0] not in mds)
    if not files:
        sys.exit(f"No .md/.pdf files matching {a.match} under {a.pdf_dir}")
    rows = []
    for i, f in enumerate(files, 1):
        try:
            rows.append(analyse(f))
        except Exception as e:  # unreadable or scanned PDF: record, don't guess
            rows.append({"kind": "essay", "acl": "", "title": clean_name(f), "filename": os.path.basename(f),
                         "edition": "", "week": "", "date": "", "year": "unknown",
                         "words": 0, "pages": 0, "check": f"unreadable: {e.__class__.__name__}"})
        print(f"\r{i}/{len(files)}", end="", file=sys.stderr)
    print(file=sys.stderr)
    os.makedirs(a.out, exist_ok=True)
    key = lambda r: (r["date"] or "9999", int(r["edition"] or 0), r["title"])
    rows.sort(key=key)
    with open(os.path.join(a.out, "all.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    for year in sorted({r["year"] for r in rows}):
        Y = [r for r in rows if r["year"] == year]
        out = [f"# Token Wisdom {year} — contents from local files (draft)\n",
               "Source: local .md and PDF files; may differ from the posted versions. "
               "Entries marked CHECK need a human look.\n"]
        for label, kind in (("Essays", "essay"), ("Weekly editions", "edition")):
            S = [r for r in Y if r["kind"] == kind]
            out.append(f"\n## {label} ({len(S)})\n")
            for n, r in enumerate(S, 1):
                bits = [r["date"] or "no date", f"{r['words']:,} words"]
                if r["edition"]: bits.insert(0, f"edition {r['edition']}")
                if r["week"]: bits.insert(1 if r["edition"] else 0, f"week {r['week']}")
                tag = " [A Closer Look]" if r["acl"] else ""
                chk = f" **CHECK: {r['check']}**" if r["check"] else ""
                out.append(f"{n}. {r['title']}{tag} — {', '.join(bits)} (`{r['filename']}`){chk}")
        with open(os.path.join(a.out, f"{year}.md"), "w") as fh:
            fh.write("\n".join(out) + "\n")
    flagged = sum(1 for r in rows if r["check"])
    print(f"{len(rows)} files; {flagged} flagged CHECK. Wrote {a.out}/")


if __name__ == "__main__":
    main()
