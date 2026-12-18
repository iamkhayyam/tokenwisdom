#!/usr/bin/env python3
"""
make_drafts.py — turn rendered clips into DRAFT social posts in the shape zernio.py expects.

DRY / DRAFT ONLY. This script never calls the Zernio API, never uploads to R2, never posts.
It builds `zernio.ContentItem`s, runs them through `zernio.format_for_platform`, and writes:

  quotes/drafts/<batch>.jsonl   one record per (clip, platform): caption, media file, planned CDN URL
  quotes/drafts/<batch>.md      human review sheet

Media URLs are the *planned* R2 locations (cdn.tokenwisdom.org/clips/...). They do not exist until
the owner approves and uploads (see README "Publishing").

  python3 quotes/make_drafts.py --batch batch1 --render-dir quotes/out/batch1
"""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(HERE))
import zernio                                          # noqa: E402
import select_quotes as sq                             # noqa: E402

CDN_BASE = "https://cdn.tokenwisdom.org"
CDN_PREFIX = "clips"
# which rendered format each platform should get
PLATFORM_FORMAT = {"twitter": "square", "bluesky": "square", "mastodon": "square", "threads": "square",
                   "linkedin": "portrait", "instagram": "story", "youtube": "story", "pinterest": "portrait"}
CHAR_LIMIT = {"twitter": 280, "bluesky": 300, "mastodon": 500, "threads": 500}


def tags_for(source: dict, posts: dict) -> list[str]:
    """Conservative fixed set. The post tag taxonomy is noisy ('#AIAndSubsets'), so don't auto-import it."""
    return ["#TokenWisdom", "#Lexicon", "#AI"] if source["type"] == "lexicon" else ["#TokenWisdom", "#AI"]


def build_item(rec: dict, posts: dict) -> zernio.ContentItem:
    s, text = rec["source"], rec["text"]
    q = f"“{text}”"
    author = s.get("author", sq.AUTHOR)
    if s["type"] == "essay":
        attribution = f"— {author}, {s['title'].rstrip(',;: ')}"
        long_extra = f"\n\nFrom the Token Wisdom essay “{s['title'].rstrip(',;: ')}” ({s['date']})."
    elif s["type"] == "lexicon":
        attribution = f"— Token Wisdom Lexicon: {s['term']}"
        long_extra = f"\n\nFrom the Token Wisdom Lexicon entry “{s['term']}”."
    else:
        attribution = f"— {author}, {s['document']}, p. {s['page']}"
        long_extra = ""
    # the quote is never shortened; if the attribution doesn't fit a short platform, the link carries it
    short = q + "\n" + attribution
    return zernio.ContentItem(
        type="quote_clip", id=rec["id"], kicker="Quote", headline=s.get("title", ""),
        dek=text, body_short=short, body_medium=short, body_long=q + "\n" + attribution + long_extra,
        cta_url=s["url"], hashtags=tags_for(s, posts), media_urls=[])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--batch", required=True); ap.add_argument("--render-dir", required=True)
    ap.add_argument("--platforms", default=",".join(PLATFORM_FORMAT))
    a = ap.parse_args()
    rd = Path(a.render_dir).resolve()
    log = json.loads((rd / "render_log.json").read_text())
    by_id: dict[str, dict] = {}
    for r in log: by_id.setdefault(r["id"], {"text": r["text"], "source": r["source"], "id": r["id"], "files": {}})["files"][r["format"]] = r
    posts = {p["slug"]: p for p in json.loads((sq.DATA / "all_posts.json").read_text())}
    recs, md = [], [f"# Draft captions — {a.batch}\n",
                    "**DRAFTS ONLY — nothing here has been uploaded, scheduled or posted.** "
                    "Media URLs are planned R2 locations that do not exist yet.\n"]
    for cid, rec in by_id.items():
        item = build_item(rec, posts)
        s = rec["source"]
        md.append(f"\n## {cid} — {s.get('title','')}\n\n> {rec['text']}\n\nSource: {s['url']} ({s['type']}, {s.get('date','')})\n")
        for plat in a.platforms.split(","):
            fmt = PLATFORM_FORMAT[plat]
            f = rec["files"].get(fmt)
            if not f: continue
            formatted = zernio.format_for_platform(item, plat)
            content = formatted["content"]
            warn = []
            lim = CHAR_LIMIT.get(plat)
            if lim and len(content) > lim:
                # drop the attribution line (link carries it) — never trim the quote
                item2 = build_item(rec, posts); item2.body_short = f"“{rec['text']}”"
                content = zernio.format_for_platform(item2, plat)["content"]
                warn.append("attribution line dropped to fit limit")
                if len(content) > lim: warn.append(f"still {len(content)}>{lim}: needs manual edit")
            name = Path(f["mp4"]).name
            record = {"batch": a.batch, "clip": cid, "platform": plat, "format": fmt, "status": "draft-not-sent",
                      "content": content, "title": formatted.get("title", ""), "cta_url": item.cta_url,
                      "media_file": f["mp4"], "media_url_planned": f"{CDN_BASE}/{CDN_PREFIX}/{name}", "uploaded": False,
                      "alt_gif": f.get("gif"), "seconds": f["seconds"], "warnings": warn + f.get("warnings", []),
                      "quote_verbatim": rec["text"], "source": s}
            recs.append(record)
            md.append(f"**{plat}** · {fmt} · {f['seconds']}s · `{name}`" + (f" · ⚠ {warn}" if warn else "") + f"\n\n```\n{content}\n```\n")
    out = HERE / "drafts"; out.mkdir(exist_ok=True)
    (out / f"{a.batch}.jsonl").write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in recs) + "\n")
    (out / f"{a.batch}.md").write_text("\n".join(md))
    print(f"wrote {len(recs)} draft records for {len(by_id)} clips → quotes/drafts/{a.batch}.(jsonl|md)")


if __name__ == "__main__":
    main()
