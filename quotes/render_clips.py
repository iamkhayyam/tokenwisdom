#!/usr/bin/env python3
"""
render_clips.py — turn quotes into short branded clips (MP4 + GIF).

HTML/CSS animation → deterministic frame capture (Chromium via Playwright) → ffmpeg.
No credits, no network at render time once fonts are cached. See quotes/README.md.

Examples
  python3 quotes/render_clips.py --ids q01,q02              # from quotes/shortlist.json
  python3 quotes/render_clips.py --slug the-cost-of-being-right --top 3
  python3 quotes/render_clips.py --slug human-in-the-room --quote "The blank page is not an obstacle to thinking; it is the instrument of thinking."
  python3 quotes/render_clips.py --ids q01 --formats square --theme dark --no-gif
"""
from __future__ import annotations
import argparse, html as _html, json, os, re, shutil, subprocess, sys, urllib.request
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(ROOT))
import select_quotes as sq                       # noqa: E402

OUT = HERE / "out"                               # gitignored; finished media goes to R2
CACHE = HERE / ".cache"
esc = lambda s: _html.escape(str(s), quote=True)

# Brand palette comes straight from the card generator so clips never drift from it.
try:
    from make_social_cards import PAPER, DARK
except Exception:                                 # pragma: no cover
    PAPER = {"bg": "#f8f4ea", "ink": "#2b2620", "muted": "#6f6455", "faint": "#9a8d78", "rule": "#d9d0be",
             "accent": "#c05f24", "orbwash": "rgba(192,95,36,.10)"}
    DARK = {"bg": "#15130e", "ink": "#f3ecdd", "muted": "#a59c8a", "faint": "#8e8470", "rule": "#2a2718",
            "accent": "#d98a4e", "orbwash": "rgba(200,82,26,.22)"}

# name: (w, h, padX, safeTop, safeBottom, max_font, min_font)  — story keeps clear of IG/TikTok UI bands
FORMATS = {
    "square":    (1080, 1080, 96, 84, 84, 92, 44),
    "portrait":  (1080, 1350, 96, 96, 100, 100, 46),
    "story":     (1080, 1920, 90, 230, 330, 104, 50),
    "landscape": (1280, 720, 100, 56, 56, 64, 34),
}
FPS = 30


# ── fonts (cached locally so renders work offline after the first run) ──────────────────
FONT_CSS_URL = ("https://fonts.googleapis.com/css2?family=Libre+Caslon+Display&"
                "family=Source+Serif+4:ital,opsz,wght@0,8..60,400;1,8..60,400&"
                "family=DM+Mono:wght@400;500&display=swap")


def local_font_css() -> str:
    f = CACHE / "fonts.css"
    if f.exists(): return f.read_text()
    (CACHE / "fonts").mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(FONT_CSS_URL, headers={"User-Agent": "Mozilla/5.0 Chrome/120"})
    css = urllib.request.urlopen(req, timeout=30).read().decode()
    def grab(m):
        url = m.group(1); name = re.sub(r"\W+", "_", url.split("/s/")[-1])
        p = CACHE / "fonts" / name
        if not p.exists(): p.write_bytes(urllib.request.urlopen(url, timeout=30).read())
        return f"url(file://{p})"
    css = re.sub(r"url\((https://fonts\.gstatic\.com[^)]+)\)", grab, css)
    f.write_text(css)
    return css


# ── clip model ────────────────────────────────────────────────────────────────────────
CONTRAST_MARK = re.compile(r"\b(not|never|but|instead|isn[’']t|wasn[’']t|nobody|no one|just|only)\b", re.I)


STOP = set("a an the of to in on at by for with from and or but is are was were be been it its that this these those "
           "can could will would should may might must has have had do does did not no as if than then so".split())


def auto_emphasis(text: str) -> list[str]:
    """Fallback emphasis (override per quote with an "emphasis" list in the shortlist).
    Takes the payload at the end of the final sentence: the last up-to-3 words, minus leading stop-words."""
    sent = re.split(r"(?<=[.!?])\s+", text.strip())[-1].replace("—", " — ")
    ws = [w for w in sent.split() if w != "—"]
    tail = ws[-3:]
    while len(tail) > 1 and re.sub(r"\W", "", tail[0]).lower() in STOP:
        tail = tail[1:]
    return tail


def duration_for(n_words: int) -> tuple[float, float]:
    """(total_seconds, per_word_step). Clamped to 6–15 s."""
    intro, tail = 0.9, 0.6 + 2.8
    step = 0.15
    total = intro + n_words * step + tail
    while total > 15 and step > 0.06:
        step -= 0.01; total = intro + n_words * step + tail
    return round(min(max(total, 6.0), 15.0), 2), step


def build_html(clip: dict, fmt: str, theme: str) -> tuple[str, float]:
    W, H, padx, top, bot, fmax, fmin = FORMATS[fmt]
    P = DARK if theme == "dark" else PAPER
    src = clip["source"]; text = clip["text"]
    is_lex = src["type"] == "lexicon"
    words = text.split()
    total, step = duration_for(len(words))
    intro = 0.9
    emph = clip.get("emphasis") or auto_emphasis(text)
    norm = lambda w: re.sub(r"^\W+|\W+$", "", w).lower()
    ew = [norm(e) for e in emph if norm(e)]
    flags = [False] * len(words)
    nw = [norm(w) for w in words]
    for i in range(len(words) - len(ew), -1, -1):          # last occurrence of the exact word run
        if nw[i:i + len(ew)] == ew:
            for j in range(i, i + len(ew)): flags[j] = True
            break
    last_t = intro + (len(words) - 1) * step
    spans = []
    for i, w in enumerate(words):
        d = intro + i * step
        cls = "w em" if flags[i] else "w"
        extra = f"--hd:{last_t + 0.55:.2f}s;" if flags[i] else ""
        spans.append(f'<span class="{cls}" style="--d:{d:.2f}s;{extra}">{esc(w)}</span>')
    quote_html = " ".join(spans)

    t_attr = last_t + 0.5
    kicker = "From the Lexicon" if is_lex else "ACL · Essay"
    date = ""
    if src.get("date"):
        try: date = datetime.fromisoformat(src["date"]).strftime("%B %-d, %Y")
        except ValueError: date = src["date"]
    if src["type"] == "pdf":
        attr_top = f"{esc(src.get('author', sq.AUTHOR))}"
        attr_title = f"{esc(src['document'])}, p. {esc(src['page'])}"
    elif is_lex:
        attr_top = "Token Wisdom Lexicon"
        attr_title = esc(src["term"])
    else:
        attr_top = esc(src.get("author", sq.AUTHOR))
        attr_title = esc(src["title"].rstrip(",;: "))
    host = "tokenwisdom.org"
    orb = ""
    try:
        from make_social_cards import orb_svg
        # orb_svg() freezes the SVG with a *global* `*{animation:none!important}`; scope it to the orb
        # or it would also kill every clip animation.
        orb = orb_svg().replace("*{animation:none!important}", ".orb *{animation:none!important}")
    except Exception: pass
    term_line = f'<div class="term">{esc(src["term"])}</div>' if is_lex else ""
    fonts = local_font_css()

    page = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
{fonts}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;overflow:hidden}}
body{{background:{P['bg']};color:{P['ink']};font-family:'Libre Caslon Display',Georgia,serif;-webkit-font-smoothing:antialiased;position:relative}}
.anim{{animation-fill-mode:both;animation-play-state:paused}}
/* motion background: two slow drifting glows + a faint dot grid, all transform-only */
.bg{{position:absolute;inset:-12%;pointer-events:none}}
.g1,.g2{{position:absolute;border-radius:50%;background:radial-gradient(circle,{P['orbwash']} 0%,transparent 68%)}}
.g1{{width:{int(W*.95)}px;height:{int(W*.95)}px;left:-6%;top:-8%;animation:drift1 {total}s linear both paused}}
.g2{{width:{int(W*.8)}px;height:{int(W*.8)}px;right:-10%;bottom:-6%;animation:drift2 {total}s linear both paused}}
.grid{{position:absolute;inset:-60px;background-image:radial-gradient({P['rule']} 1.4px,transparent 1.6px);background-size:44px 44px;opacity:.55;animation:gridmove {total}s linear both paused}}
@keyframes drift1{{from{{transform:translate(0,0) scale(1)}}to{{transform:translate({int(W*.10)}px,{int(H*.06)}px) scale(1.12)}}}}
@keyframes drift2{{from{{transform:translate(0,0) scale(1.1)}}to{{transform:translate(-{int(W*.09)}px,-{int(H*.05)}px) scale(.96)}}}}
@keyframes gridmove{{from{{transform:translate(0,0)}}to{{transform:translate(44px,44px)}}}}
.wrap{{position:absolute;inset:0;padding:{top}px {padx}px {bot}px;display:flex;flex-direction:column;animation:fadeout .5s ease-in {total-0.5:.2f}s both paused}}
@keyframes fadeout{{from{{opacity:1}}to{{opacity:0}}}}
.bar{{display:flex;align-items:center;justify-content:space-between;font-family:'DM Mono',ui-monospace,monospace;text-transform:uppercase;letter-spacing:.14em;font-size:{max(15,int(W*.0185))}px;color:{P['muted']};padding-bottom:{int(W*.018)}px;animation:fadein .6s cubic-bezier(.16,1,.3,1) .1s both paused}}
.brand{{display:flex;align-items:center;gap:14px;color:{P['ink']};font-weight:500}}
.orb{{width:{int(W*.034)}px;height:{int(W*.034*1.125)}px}}
.kick{{color:{P['accent']}}}
.rule{{height:2px;background:{P['ink']};transform-origin:left;animation:draw .8s cubic-bezier(.16,1,.3,1) .1s both paused}}
@keyframes draw{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
@keyframes fadein{{from{{opacity:0;transform:translateY(10px)}}to{{opacity:1;transform:none}}}}
main{{flex:1;display:flex;flex-direction:column;justify-content:center;min-height:0}}
.qm{{font-size:calc(var(--fs)*2.1);line-height:.7;height:calc(var(--fs)*.75);color:{P['accent']};animation:qm .9s cubic-bezier(.16,1,.3,1) .25s both paused;transform-origin:left bottom}}
@keyframes qm{{from{{opacity:0;transform:scale(.7)}}to{{opacity:1;transform:none}}}}
.term{{font-family:'DM Mono',monospace;text-transform:uppercase;letter-spacing:.12em;color:{P['accent']};font-size:calc(var(--fs)*.42);margin-bottom:calc(var(--fs)*.35);animation:fadein .6s cubic-bezier(.16,1,.3,1) .3s both paused}}
.quote{{font-size:var(--fs);line-height:1.16;letter-spacing:-.005em;text-wrap:pretty;hyphens:manual}}
.w{{display:inline-block;position:relative;animation:wordin .62s cubic-bezier(.25,1,.5,1) var(--d) both paused}}
@keyframes wordin{{from{{opacity:0;transform:translateY(.32em);filter:blur(7px)}}to{{opacity:1;transform:none;filter:blur(0)}}}}
.em{{animation:wordin .62s cubic-bezier(.25,1,.5,1) var(--d) both paused,emc .5s ease-out var(--hd) both paused}}
@keyframes emc{{from{{color:{P['ink']}}}to{{color:{P['accent']}}}}}
.em::before{{content:"";position:absolute;left:-.08em;right:-.08em;bottom:.04em;height:.14em;background:{P['accent']};opacity:.28;transform-origin:left;animation:draw .55s cubic-bezier(.16,1,.3,1) var(--hd) both paused}}
.attr{{margin-top:calc(var(--fs)*.62);font-family:'DM Mono',ui-monospace,monospace;font-size:calc(var(--fs)*.3);letter-spacing:.06em;color:{P['muted']};text-transform:uppercase;animation:fadein .7s cubic-bezier(.16,1,.3,1) {t_attr:.2f}s both paused}}
.attr b{{color:{P['ink']};font-weight:500}}
.attr i{{display:block;margin-top:.5em;font-family:'Source Serif 4',Georgia,serif;font-style:italic;text-transform:none;letter-spacing:0;font-size:1.28em;color:{P['ink']};line-height:1.25}}
.foot{{display:flex;justify-content:space-between;align-items:center;font-family:'DM Mono',ui-monospace,monospace;font-size:{max(15,int(W*.0185))}px;letter-spacing:.1em;text-transform:uppercase;color:{P['muted']};padding-top:{int(W*.02)}px;animation:fadein .6s cubic-bezier(.16,1,.3,1) .6s both paused}}
.foot .host{{color:{P['ink']};font-weight:500}}
.prog{{position:absolute;left:0;bottom:0;height:7px;width:100%;background:{P['accent']};transform-origin:left;animation:draw {total}s linear both paused}}
</style></head><body>
<div class="bg"><div class="grid"></div><div class="g1"></div><div class="g2"></div></div>
<div class="wrap">
  <div class="bar"><div class="brand"><div class="orb">{orb}</div>Token Wisdom</div><div class="kick">{kicker}</div></div>
  <div class="rule"></div>
  <main id="main">
    <div class="qm">“</div>
    {term_line}
    <div class="quote" id="q">{quote_html}</div>
    <div class="attr"><b>— {attr_top}</b><i>{attr_title}{((' · First appeared ' if is_lex else ' · ') + date) if date else ''}</i></div>
  </main>
  <div class="foot"><span class="host">{host}</span><span>{'Read the entry' if is_lex else 'Read the essay'} →</span></div>
</div>
<div class="prog"></div>
<script>
window.setT=t=>{{for(const a of document.getAnimations())a.currentTime=t*1000}};
(function fit(){{
  const main=document.getElementById('main'), q=document.getElementById('q');
  const root=document.documentElement;
  let fs={fmax};
  const ok=()=>{{root.style.setProperty('--fs',fs+'px'); return main.scrollHeight<=main.clientHeight+1}};
  while(fs>{fmin} && !ok()) fs-=2;
  ok(); document.getAnimations().forEach(a=>a.pause()); window.setT(0); window.__ready=true;
}})();
</script></body></html>"""
    return page, total


# ── render ────────────────────────────────────────────────────────────────────────────
def chrome_path() -> str | None:
    return os.environ.get("SOCIAL_CARD_CHROME") or None


def render(clip: dict, fmt: str, theme: str, outdir: Path, gif: bool, force: bool) -> dict:
    cid = clip["id"]
    mp4 = outdir / f"{cid}-{fmt}.mp4"
    res = {"id": cid, "format": fmt, "theme": theme}
    html, total = build_html(clip, fmt, theme)
    (outdir / "_src").mkdir(parents=True, exist_ok=True)
    src = outdir / "_src" / f"{cid}-{fmt}.html"; src.write_text(html)
    W, H = FORMATS[fmt][:2]
    poster = outdir / f"{cid}-{fmt}.png"
    if force or not mp4.exists():
        spec = {"html": str(src), "out": str(mp4), "poster": str(poster), "width": W, "height": H, "fps": FPS,
                "duration": total, "crf": 20, "chrome": chrome_path()}
        sp = outdir / "_src" / f"{cid}-{fmt}.json"; sp.write_text(json.dumps(spec))
        subprocess.run(["node", str(HERE / "capture.js"), str(sp)], check=True, cwd=str(HERE))
    res.update(mp4=str(mp4), poster=str(poster), seconds=total, mp4_bytes=mp4.stat().st_size)
    if gif and fmt in ("square", "portrait", "landscape"):
        g = outdir / f"{cid}-{fmt}.gif"
        if force or not g.exists():
            gw = 540
            vf = (f"fps=12,scale={gw}:-1:flags=lanczos,split[a][b];"
                  "[a]palettegen=max_colors=96:stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(mp4), "-vf", vf, "-loop", "0", str(g)], check=True)
        res.update(gif=str(g), gif_bytes=g.stat().st_size)
    return res


# platform ceilings we check against (bytes / seconds); conservative public figures
LIMITS = {"mp4_bytes": 50 * 2**20, "gif_bytes": 15 * 2**20, "seconds": 90}


def check_limits(r: dict) -> list[str]:
    w = []
    if r["mp4_bytes"] > LIMITS["mp4_bytes"]: w.append("mp4 > 50 MB")
    if r.get("gif_bytes", 0) > LIMITS["gif_bytes"]: w.append("gif > 15 MB (X limit)")
    if not 6 <= r["seconds"] <= 15: w.append("duration outside 6–15 s")
    return w


# ── input resolution (+ verbatim gate) ────────────────────────────────────────────────
def load_posts() -> dict:
    return {p["slug"]: p for p in json.loads((sq.DATA / "all_posts.json").read_text())}


def verify_clip(clip: dict, posts: dict) -> None:
    s = clip["source"]
    if s["type"] == "essay":
        p = posts.get(s["slug"])
        if not p or not sq.verify(clip["text"], p["plaintext"]):
            raise SystemExit(f"REFUSING {clip['id']}: text not found verbatim in post '{s['slug']}'")
    elif s["type"] == "lexicon":
        terms = {t["slug"]: t for t in json.loads((sq.DATA / "lexicon.json").read_text())["terms"]}
        t = terms.get(s["slug"])
        if not t or not sq.verify(clip["text"], t["definition"]):
            raise SystemExit(f"REFUSING {clip['id']}: text is not the lexicon definition of '{s['slug']}'")
    elif s["type"] == "pdf":
        if not (s.get("document") and s.get("page")):
            raise SystemExit(f"REFUSING {clip['id']}: PDF quotes must record document and page")
    else:
        raise SystemExit(f"unknown source type {s['type']}")


def resolve(args) -> list[dict]:
    posts = load_posts()
    clips: list[dict] = []
    if args.ids:
        sl = {c["id"]: c for c in json.loads((HERE / "shortlist.json").read_text())}
        for i in args.ids.split(","):
            if i not in sl: raise SystemExit(f"no such id {i}")
            clips.append(sl[i])
    elif args.slug:
        p = posts.get(args.slug)
        if not p: raise SystemExit(f"no such slug {args.slug}")
        if args.quote:
            clips.append({"id": f"{args.slug[:24]}-custom", "text": re.sub(r"\s+", " ", args.quote.strip()),
                          "source": sq.source_for_post(p)})
        else:
            for n, c in enumerate(sq.collect(args.slug, False, args.top)[:args.top], 1):
                clips.append({"id": f"{args.slug[:24]}-{n}", "text": c["text"], "source": c["source"]})
    else:
        raise SystemExit("give --ids or --slug")
    for c in clips: verify_clip(c, posts)
    return clips


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ids"); ap.add_argument("--slug"); ap.add_argument("--quote"); ap.add_argument("--top", type=int, default=3)
    ap.add_argument("--formats", default="square,portrait,story")
    ap.add_argument("--theme", default="auto", choices=["auto", "paper", "dark"])
    ap.add_argument("--out", default=str(OUT)); ap.add_argument("--no-gif", action="store_true")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--jobs", type=int, default=3, help="parallel renders")
    a = ap.parse_args()
    if not shutil.which("ffmpeg"): raise SystemExit("ffmpeg not found")
    outdir = Path(a.out).resolve(); outdir.mkdir(parents=True, exist_ok=True)
    from concurrent.futures import ThreadPoolExecutor
    todo = []
    for clip in resolve(a):
        for fmt in a.formats.split(","):
            theme = ("dark" if clip["source"]["type"] == "lexicon" else "paper") if a.theme == "auto" else a.theme
            todo.append((clip, fmt, theme))

    def job(t):
        clip, fmt, theme = t
        r = render(clip, fmt, theme, outdir, not a.no_gif, a.force)
        r["warnings"] = check_limits(r)
        print(f"{r['id']:>10} {fmt:9} {r['seconds']:5.1f}s  mp4 {r['mp4_bytes']/1e6:5.2f} MB"
              + (f"  gif {r['gif_bytes']/1e6:5.2f} MB" if 'gif_bytes' in r else "")
              + (f"  ⚠ {r['warnings']}" if r["warnings"] else ""), flush=True)
        return {**r, "text": clip["text"], "source": clip["source"]}

    with ThreadPoolExecutor(max(1, a.jobs)) as ex:
        results = list(ex.map(job, todo))
    logf = outdir / "render_log.json"
    prev = {(r["id"], r["format"]): r for r in json.loads(logf.read_text())} if logf.exists() else {}
    prev.update({(r["id"], r["format"]): r for r in results})       # merge: earlier runs stay in the log
    logf.write_text(json.dumps(list(prev.values()), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
