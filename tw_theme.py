"""Shared Token Wisdom theme (leaf module, no project deps).
BASE_CSS + LEX_CSS + prefix-aware masthead/footer/page. Generated from
mockup_home.py + mockup_lexicon.py; edit those then re-extract if needed."""
import os

SITE_ORIGIN = "https://tokenwisdom.org"

# One separator for every <title>. Pages pass a BARE title plus an optional suffix and call
# page_title(); nothing downstream splits a title string back apart.
TITLE_SEP = " | "
SITE_TITLE = "Token Wisdom"


def page_title(bare, suffix=SITE_TITLE):
    """"Bare | Suffix" for the <title> tag. No suffix, or a suffix equal to the title, returns the bare title."""
    if not suffix or suffix == bare:
        return bare
    return f"{bare}{TITLE_SEP}{suffix}"
SITE_DESCRIPTION = "The Newsletter of Record for the Future of Now. 100% humanly chosen since 2013."
OG_DEFAULT_IMAGE = f"{SITE_ORIGIN}/assets/og-default.png"
X_HANDLE = "@worthafortune"


def meta_head(title, description=None, prefix="", url=None, image=None, og_type="website"):
    """Favicon set + description + OG/Twitter cards, shared by every head
    generator (head_tag / page / mockup_home). `title` is the bare page title
    (no ' | Token Wisdom' suffix); `prefix` is the page's relative path back to
    site root ('' | '../' | '/'), used for icon links. og/twitter image and
    url are always absolute. Asset set is rendered by make_brand_assets.py."""
    import html as _h
    e = lambda s: _h.escape(str(s), quote=True)
    desc = description or SITE_DESCRIPTION
    img = image or OG_DEFAULT_IMAGE
    url_tag = f'\n<meta property="og:url" content="{e(url)}">' if url else ""
    return f"""<meta name="description" content="{e(desc)}">
<link rel="icon" href="{prefix}favicon.ico" sizes="48x48">
<link rel="icon" type="image/svg+xml" href="{prefix}assets/favicon.svg">
<link rel="apple-touch-icon" href="{prefix}assets/apple-touch-icon.png">
<link rel="manifest" href="{prefix}site.webmanifest">
<meta property="og:site_name" content="Token Wisdom">
<meta property="og:type" content="{e(og_type)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{e(img)}">{url_tag}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="{X_HANDLE}">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{e(img)}">"""


BASE_CSS = r'''
/* FauxCRA — brand faces, matching the other pages (depth-1 pages → ../assets) */
@font-face{font-family:'FauxCRA';src:url('../assets/fonts/FauxCRA-Light.otf') format('opentype');font-weight:300;font-style:normal;font-display:swap}
@font-face{font-family:'FauxCRA';src:url('../assets/fonts/FauxCRA-Regular.otf') format('opentype');font-weight:400;font-style:normal;font-display:swap}
@font-face{font-family:'FauxCRA';src:url('../assets/fonts/FauxCRA-Bold.otf') format('opentype');font-weight:700;font-style:normal;font-display:swap}
@font-face{font-family:'FauxCRA Mono';src:url('../assets/fonts/FauxCRA-Monospaced.otf') format('opentype');font-weight:400;font-style:normal;font-display:swap}
:root{
  --bg: oklch(0.992 0.004 70);
  --surface: oklch(0.972 0.005 70);
  --surface-ink: oklch(0.205 0.012 65);
  --ink: oklch(0.235 0.012 60);
  --ink-muted: oklch(0.505 0.012 60);
  --ink-faint: oklch(0.66 0.010 60);
  --rule: oklch(0.905 0.006 70);
  --rule-strong: oklch(0.235 0.012 60);
  --accent: oklch(0.585 0.155 47);
  --accent-deep: oklch(0.475 0.140 44);
  --accent-wash: oklch(0.95 0.030 60);
  --teal: oklch(0.520 0.070 195);
  --gold: oklch(0.700 0.095 85);
  --mint: oklch(0.680 0.115 160);
  --sans:'Archivo',-apple-system,BlinkMacSystemFont,sans-serif;
  --display:'Libre Caslon Display',Georgia,serif;
  --display-weight:400;
  --serif:'Source Serif 4',Georgia,serif;
  --mono:'FauxCRA Mono','FauxCRA','DM Mono',ui-monospace,'SFMono-Regular',Consolas,monospace;
  --w:1080px;
}
*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility}
body{background:var(--bg);color:var(--ink);font-family:var(--sans);font-size:17px;line-height:1.6;overflow-x:hidden}
img{max-width:100%;height:auto;display:block}
a{color:inherit;text-decoration:none}
.wrap{max-width:var(--w);margin:0 auto;padding:0 28px}

/* Source Serif 4 — optical size 17 (editorial/display register) */
:where(.lead-dek,.edition-dek,.story-dek,.lex-intro,.lex-lede,.lexcard-def,.sub-dek,.term-def,.term-arc-note,.lex-cc-def,.lex-line-def,.def-history li,.tp-title,.lex-soon p,.foot-tag,.podcast-hero-desc){font-optical-sizing:none;font-variation-settings:"opsz" 17}

/* kicker / meta */
.kicker{font-family:var(--mono);font-weight:300;font-size:.66rem;letter-spacing:.16em;text-transform:uppercase;color:var(--ink-muted)}
.kicker-accent{color:var(--accent)}
.kicker-on-dark{color:oklch(0.78 0.10 55)}
.meta{font-family:var(--mono);font-weight:300;font-size:.64rem;letter-spacing:.06em;text-transform:uppercase;color:var(--ink-faint)}

/* masthead nav — shared site-top header (matches posts/archive/tags) */
.tw-orb{height:30px;width:auto;display:block}
.foot .tw-orb{height:26px;vertical-align:-.45em;display:inline-block;margin-right:.15em}
.site-top{position:sticky;top:0;z-index:80;background:color-mix(in oklch,var(--bg) 90%,transparent);backdrop-filter:blur(8px);border-bottom:2px solid var(--ink)}
.site-top-inner{position:relative;max-width:var(--w);margin:0 auto;padding:11px 28px;display:flex;align-items:center;gap:24px}
.site-top-mark{display:inline-flex;align-items:center}
/* Back — mandatory return affordance on every subpage */
.site-top-back{display:inline-flex;align-items:center;gap:.4em;font-family:var(--mono);font-weight:700;font-size:.7rem;letter-spacing:.12em;text-transform:uppercase;color:var(--ink-muted);white-space:nowrap;transition:color .15s}
.site-top-back:hover{color:var(--accent)}
.site-top-sub{margin-left:auto;font-family:'FauxCRA',var(--mono);font-weight:700;font-size:.68rem;letter-spacing:.10em;text-transform:uppercase;background:var(--accent);color:oklch(0.99 0.004 70);padding:.6em 1.2em;transition:background .15s}
.site-top-sub:hover{background:var(--accent-deep)}
/* Menu button — opens the full-page takeover; the only nav trigger on interior pages */
.site-top-toggle{display:inline-flex;align-items:center;gap:.6em;height:42px;padding:0 16px;background:transparent;border:none;cursor:pointer;color:var(--ink);-webkit-tap-highlight-color:transparent;transition:color .2s}
.site-top-toggle:hover{color:var(--accent)}
.site-top-toggle .ham{display:inline-flex;flex-direction:column;justify-content:center;gap:4px;width:18px;height:14px}
.site-top-toggle .ham span{display:block;height:2px;width:100%;background:currentColor}
.site-top-toggle:hover .ham span{animation:tw-ham-ripple .45s ease}
.site-top-toggle:hover .ham span:nth-child(2){animation-delay:.07s}
.site-top-toggle:hover .ham span:nth-child(3){animation-delay:.14s}
@keyframes tw-ham-ripple{0%{transform:translateX(0)}45%{transform:translateX(4px)}100%{transform:translateX(0)}}
@media(prefers-reduced-motion:reduce){.site-top-toggle:hover .ham span{animation:none}}
.site-top-toggle .mtxt{font-family:'FauxCRA',var(--mono);font-weight:700;font-size:.7rem;letter-spacing:.14em;text-transform:uppercase}

/* lead */
.lead{display:grid;grid-template-columns:1.7fr 1fr;gap:56px;padding:56px 0 12px;align-items:start}
.lead-figure{aspect-ratio:3/2;overflow:hidden;background:var(--surface);margin-bottom:26px}
.lead-figure img{width:100%;height:100%;object-fit:cover;transition:transform .6s cubic-bezier(.2,.8,.2,1)}
.lead-main:hover .lead-figure img{transform:scale(1.04)}
.lead-title{font-family:var(--display);font-weight:var(--display-weight);font-size:clamp(2.6rem,5.6vw,5.2rem);line-height:.93;letter-spacing:-.035em;margin:.7rem 0 .9rem;text-wrap:balance}
.lead-main:hover .lead-title{color:oklch(0.34 0.07 45)}
.lead-dek{font-family:var(--serif);font-size:1.22rem;line-height:1.5;color:var(--ink-muted);max-width:48ch;margin-bottom:1rem}
.lead-side{align-self:stretch}
.rail-head{border-top:2px solid var(--rule-strong);padding-top:.7rem;margin-bottom:1.1rem}
/* this week's edition — image-led feature that balances the essay column */
.edition-feature{display:block;margin-bottom:18px}
.ef-figure{position:relative;aspect-ratio:4/3;overflow:hidden;background:var(--surface);margin-bottom:1rem}
.ef-figure img{width:100%;height:100%;object-fit:cover;transition:transform .6s cubic-bezier(.2,.8,.2,1)}
.edition-feature:hover .ef-figure img{transform:scale(1.04)}
.edition-feature:hover .edition-title{color:var(--accent-deep)}
.edition-title{font-family:var(--sans);font-weight:700;font-size:1.6rem;line-height:1.08;letter-spacing:-.02em;margin:.5rem 0 .5rem;color:var(--ink)}
.edition-dek{font-family:var(--serif);font-size:.98rem;line-height:1.45;color:var(--ink-muted);margin-bottom:.9rem}
.readlink{font-family:var(--mono);font-size:.68rem;letter-spacing:.08em;text-transform:uppercase;color:var(--accent)}
.side-list{display:flex;flex-direction:column}
.side-row{padding:.85rem 0;border-top:1px solid var(--rule);transition:color .15s}
.side-row:hover{color:var(--accent)}
.side-kicker{display:block;font-family:var(--mono);font-size:.58rem;letter-spacing:.12em;text-transform:uppercase;color:var(--ink-faint);margin-bottom:.25rem}
.side-title{font-family:var(--sans);font-weight:600;font-size:1.02rem;line-height:1.25}

/* section rule head */
.block{padding:46px 0}
.rule-head{display:flex;align-items:baseline;gap:1rem;border-top:3px solid var(--rule-strong);padding-top:.9rem;margin-bottom:2rem}
.rule-label{font-family:var(--display);font-weight:var(--display-weight);font-size:clamp(1.5rem,2.6vw,2.1rem);letter-spacing:-.02em}
.rule-meta{font-family:var(--mono);font-size:.66rem;letter-spacing:.12em;text-transform:uppercase;color:var(--ink-faint);margin-left:auto}
.rule-meta.linky{color:var(--accent)}

/* recent */
.recent{display:grid;grid-template-columns:1.8fr 1fr;gap:44px}
.recent-cards{display:grid;grid-template-columns:1fr 1fr;gap:32px}
.story-figure{aspect-ratio:16/10;overflow:hidden;background:var(--surface);margin-bottom:14px}
.story-figure img{width:100%;height:100%;object-fit:cover;transition:transform .5s cubic-bezier(.2,.8,.2,1)}
.story:hover .story-figure img{transform:scale(1.03)}
.story-title{font-family:var(--display);font-weight:var(--display-weight);font-size:1.5rem;line-height:1.08;letter-spacing:-.01em;margin:.5rem 0 .5rem}
.story:hover .story-title{color:var(--accent-deep)}
.story-dek{font-family:var(--serif);font-size:1rem;line-height:1.45;color:var(--ink-muted);margin-bottom:.7rem}
.recent-list{display:flex;flex-direction:column}
.recent-list .kicker{margin-bottom:.4rem}
.list-row{display:flex;flex-direction:column;gap:.25rem;padding:.95rem 0;border-top:1px solid var(--rule);transition:color .15s}
.list-row:first-of-type{border-top:1px solid var(--rule-strong)}
.list-row:hover{color:var(--accent)}
.list-kicker{font-family:var(--mono);font-size:.56rem;letter-spacing:.12em;text-transform:uppercase;color:var(--ink-faint)}
.list-title{font-family:var(--sans);font-weight:600;font-size:1.05rem;line-height:1.2}
.list-meta{font-family:var(--mono);font-size:.58rem;letter-spacing:.06em;text-transform:uppercase;color:var(--ink-faint)}

/* topics */
.topics{display:flex;flex-wrap:wrap;gap:.6rem}
.topic{font-family:var(--mono);font-size:.72rem;letter-spacing:.04em;padding:.55em .85em;border:1px solid var(--rule);color:var(--ink);display:inline-flex;align-items:center;gap:.55em;transition:border-color .15s,color .15s}
.topic span{color:var(--ink-faint);font-size:.9em}
.topic:hover{border-color:var(--accent);color:var(--accent)}
.topic:hover span{color:var(--accent)}

/* lexicon strip */
.block-lex{background:var(--surface);margin:0 -100vw;padding-left:100vw;padding-right:100vw}
.block-lex>.rule-head,.block-lex>.lex-intro,.block-lex>.lexcards{max-width:var(--w);margin-left:auto;margin-right:auto}
.lex-intro{font-family:var(--serif);font-size:1.1rem;color:var(--ink-muted);max-width:60ch;margin:-.6rem 0 1.6rem}
.lexcards{display:grid;grid-template-columns:repeat(4,1fr);gap:0;border-top:1px solid var(--rule)}
.lexcard{padding:1.3rem 1.3rem 1.4rem;border-right:1px solid var(--rule);border-bottom:1px solid var(--rule);transition:background .15s;display:flex;flex-direction:column}
.lexcard:nth-child(4n){border-right:none}
.lexcard:hover{background:var(--bg)}
.lexcard-term{font-family:var(--display);font-weight:var(--display-weight);font-size:1.3rem;line-height:1.08;letter-spacing:-.01em}
.lexcard:hover .lexcard-term{color:var(--accent)}
.lexcard-cat{font-family:var(--mono);font-size:.56rem;letter-spacing:.1em;text-transform:uppercase;color:var(--ink-faint);margin:.35rem 0 .6rem}
.lexcard-def{font-family:var(--serif);font-size:.9rem;line-height:1.45;color:var(--ink-muted);margin-bottom:1rem;min-height:3.8em}
.lexcard-spark{opacity:.9;margin-top:auto}
.spark{display:block;width:100%;height:auto}

/* subscribe — the Fortune Brand crystal ball glowing in the background */
.subscribe{
  margin-top:56px;
  color:oklch(0.95 0.02 65);
  background-color:oklch(0.195 0.055 31);
  background-image:
    linear-gradient(90deg, oklch(0.185 0.055 31) 0%, oklch(0.185 0.055 31 / .95) 40%, oklch(0.185 0.055 31 / .25) 68%, transparent 90%),
    url(assets/fortune_teller.gif);
  background-repeat:no-repeat,no-repeat;
  background-position:center, right -80px center;
  background-size:cover,contain;
}
.sub-inner{max-width:var(--w);margin:0 auto;padding:94px 28px;position:relative}
.sub-title{font-family:var(--display);font-weight:var(--display-weight);font-size:clamp(2.1rem,4.2vw,3.4rem);line-height:1.0;letter-spacing:-.02em;margin:.8rem 0 .7rem;max-width:16ch;color:oklch(0.97 0.02 72)}
.sub-dek{font-family:var(--serif);font-size:1.18rem;color:oklch(0.84 0.02 66);max-width:46ch;margin-bottom:1.8rem}
.sub-cta{display:inline-block;font-family:var(--mono);font-size:.76rem;letter-spacing:.1em;text-transform:uppercase;background:var(--accent);color:oklch(0.99 0.004 70);padding:.95em 1.7em;transition:background .15s,transform .15s}
.sub-cta:hover{background:oklch(0.66 0.16 50);transform:translateX(4px)}
.kicker-on-dark{color:oklch(0.80 0.11 62)}

/* footer */
.foot{border-top:1px solid var(--rule);background:var(--bg)}
.foot-inner{max-width:var(--w);margin:0 auto;padding:40px 28px}
.foot .wordmark{font-size:1.05rem;margin-bottom:.5rem}
.foot-tag{font-family:var(--serif);color:var(--ink-muted);margin-bottom:.4rem}
.foot-meta{font-family:var(--mono);font-size:.62rem;letter-spacing:.06em;text-transform:uppercase;color:var(--ink-faint)}

/* this-week pair header */
.thisweek-head{display:flex;align-items:center;gap:1.1rem;max-width:var(--w);margin:0 auto;padding:46px 28px 0}
.tw-eyebrow{font-family:var(--mono);font-weight:500;font-size:.74rem;letter-spacing:.18em;text-transform:uppercase;color:var(--accent)}
.tw-line{flex:1;height:2px;background:var(--rule-strong)}
.tw-meta{font-family:var(--mono);font-size:.64rem;letter-spacing:.1em;text-transform:uppercase;color:var(--ink-faint)}
.lead{padding-top:26px}
.lead-figure{position:relative}
.figure-tag{position:absolute;top:0;left:0;background:var(--ink);color:var(--bg);font-family:var(--mono);font-size:.58rem;letter-spacing:.14em;text-transform:uppercase;padding:.45em .75em}
/* podcast embed */
.listen{background:var(--surface-ink);padding:18px 20px 20px;margin-bottom:18px}
.listen .kicker{color:oklch(0.80 0.10 55)}
.listen-title{font-family:var(--sans);font-weight:700;font-size:1.08rem;line-height:1.18;margin:.45rem 0 .75rem;color:oklch(0.96 0.006 70)}
.listen-audio{width:100%;height:36px;margin-bottom:.55rem}
.listen-meta{font-family:var(--mono);font-size:.55rem;letter-spacing:.05em;text-transform:uppercase;color:oklch(0.72 0.008 70)}
/* full-width audio players (this week in audio) */
.players{display:flex;flex-direction:column}
.player{display:flex;align-items:center;gap:1.3rem;padding:1.5rem 0;border-top:1px solid var(--rule)}
.player:first-child{border-top:none}
.pp{flex-shrink:0;width:54px;height:54px;border-radius:50%;background:var(--ink);color:var(--bg);border:none;cursor:pointer;display:flex;align-items:center;justify-content:center;transition:background .15s,transform .15s}
.pp:hover{background:var(--accent);transform:scale(1.05)}
.pp-icon{width:0;height:0;border-left:14px solid currentColor;border-top:9px solid transparent;border-bottom:9px solid transparent;margin-left:4px}
.player.playing .pp-icon{width:14px;height:15px;border:none;margin:0;background:linear-gradient(to right,currentColor 0 4px,transparent 4px 10px,currentColor 10px 14px)}
.pbody{flex:1;min-width:0}
.pkicker{font-family:var(--mono);font-size:.6rem;letter-spacing:.12em;text-transform:uppercase;color:var(--ink-faint)}
.pk-tag{color:var(--accent)}
.ptitle{display:block;font-family:var(--sans);font-weight:700;font-size:clamp(1.1rem,1.8vw,1.4rem);line-height:1.18;letter-spacing:-.01em;margin:.25rem 0 .7rem;color:var(--ink)}
.ptitle:hover{color:var(--accent)}
.prow{display:flex;align-items:center;gap:1.1rem}
.ptrack{position:relative;flex:1;height:6px;background:var(--rule);cursor:pointer}
.pfill{position:absolute;left:0;top:0;height:100%;width:0;background:var(--accent)}
.pknob{position:absolute;top:50%;left:0;width:13px;height:13px;border-radius:50%;background:var(--accent);transform:translate(-50%,-50%);display:none;box-shadow:0 0 0 3px var(--bg)}
.player.playing .pknob,.ptrack:hover .pknob{display:block}
.ptime{font-family:var(--mono);font-size:.68rem;letter-spacing:.03em;color:var(--ink-muted);white-space:nowrap;flex-shrink:0}
.pcur{color:var(--ink)}
/* "The Essay, Aloud" is the 3rd beat of This Week, not a new section:
   thin hairline + tight spacing so it reads as a continuation. */
.listen-week{padding-top:12px}
.listen-week .rule-head{border-top:1px solid var(--rule);padding-top:.7rem;margin-bottom:1.3rem}
/* front-and-center essay player runs a touch grander */
.listen-week .player{padding:1.7rem 0}
.listen-week .pp{width:60px;height:60px}
.listen-week .ptitle{font-size:clamp(1.25rem,2.1vw,1.6rem)}
/* rail edition player — compact, stacked, on a surface */
.player-rail{flex-direction:column;align-items:stretch;gap:.5rem;background:var(--surface);padding:15px 17px 16px;border-top:none;margin-bottom:18px}
.player-rail .ptitle{font-size:1.05rem;margin:.1rem 0 .4rem}
.player-rail .prow{gap:.7rem}
.player-rail .pp{width:38px;height:38px}
.player-rail .pp-icon{border-left-width:11px;border-top-width:7px;border-bottom-width:7px}
.player-rail.playing .pp-icon{width:11px;height:12px}
.player-rail .ptime{font-size:.6rem;color:var(--ink-faint)}

@media(max-width:980px){
  .thisweek-head{flex-wrap:wrap;gap:.6rem}
  .lead{grid-template-columns:1fr;gap:32px}
  .recent{grid-template-columns:1fr;gap:32px}
  .lexcards{grid-template-columns:1fr 1fr}
  .lexcard:nth-child(4n){border-right:1px solid var(--rule)}
  .lexcard:nth-child(2n){border-right:none}
}
/* mobile — tighten the menu bar */
@media(max-width:860px){.site-top-inner{padding:10px 16px;gap:14px}}
@media(max-width:620px){
  .recent-cards{grid-template-columns:1fr}
  .lexcards{grid-template-columns:1fr}
  .lexcard{border-right:1px solid var(--rule)!important}
}
'''

LEX_CSS = r'''
.lex-hero{max-width:var(--w);margin:0 auto;padding:50px 28px 6px}
.lex-h1{font-family:var(--display);font-weight:var(--display-weight);font-size:clamp(3rem,8.5vw,6.2rem);line-height:.88;letter-spacing:-.03em;margin:.5rem 0 .7rem}
.lex-lede{font-family:var(--serif);font-size:1.26rem;line-height:1.5;color:var(--ink-muted);max-width:62ch;margin-bottom:.8rem}
.lex-lede em{font-style:italic}
.lex-metaline{font-family:var(--mono);font-size:.66rem;letter-spacing:.1em;text-transform:uppercase;color:var(--ink-faint);margin-bottom:1.5rem}
/* Counter strip — kicker → figure → tail, borrowed from the site's editorial grammar.
   No vertical rules, no boxes, no spreadsheet feel: rhythm and typography do the work. */
.lex-stats{display:grid;grid-template-columns:repeat(4,1fr);gap:0 clamp(1.4rem,3vw,3rem);padding:1.4rem 0 1.6rem;border-top:1px solid var(--rule);margin:1.6rem 0 1.9rem}
.lex-stat{display:grid;grid-template-rows:auto auto auto;gap:.45rem;text-decoration:none;color:inherit;align-content:start}
.lex-stat .ls-num{order:2}
.lex-stat .ls-lbl{order:1}
.lex-stat .ls-sub{order:3}
.ls-num{font-family:var(--display);font-weight:var(--display-weight);font-size:clamp(1.9rem,3vw,2.6rem);line-height:.95;color:var(--ink);letter-spacing:-.015em;transition:color .15s}
.ls-lbl{font-family:var(--mono);font-size:.62rem;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-muted);line-height:1;transition:color .15s}
.ls-sub{font-family:var(--mono);font-size:.55rem;letter-spacing:.1em;text-transform:uppercase;color:var(--ink-faint);line-height:1.3;margin-top:.15rem}
.lex-stat.is-link{cursor:pointer}
.lex-stat.is-link .ls-num{color:var(--accent)}
.lex-stat.is-link .ls-lbl{color:var(--accent-deep)}
.lex-stat.is-link:hover .ls-num{color:var(--accent-deep)}
.lex-stat.is-link:hover .ls-sub{color:var(--accent)}
.lex-stats--compact{padding:1.1rem 0 1.15rem;margin:1rem 0 1.4rem}
.lex-stats--compact .ls-num{font-size:clamp(1.55rem,2.1vw,1.95rem)}
@media(max-width:820px){.lex-stats{grid-template-columns:1fr 1fr;row-gap:1.3rem}}
.lex-search{width:100%;padding:.95rem 1.1rem;font-family:var(--mono);font-size:.82rem;letter-spacing:.02em;color:var(--ink);background:var(--bg);border:2px solid var(--ink);outline:none}
.lex-search::placeholder{color:var(--ink-faint)}
.lex-search:focus{border-color:var(--accent)}
.lex-chips{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:1.2rem}
.lex-chip{font-family:var(--mono);font-size:.64rem;letter-spacing:.1em;text-transform:uppercase;padding:.5em .75em;border:1px solid var(--rule);color:var(--ink-muted);display:inline-flex;align-items:center;gap:.5em;transition:border-color .15s,color .15s}
.lex-chip span{color:var(--ink-faint)}
.lex-chip:hover{border-color:var(--accent);color:var(--accent)}
.lex-noresults{font-family:var(--mono);font-size:.8rem;color:var(--ink-faint);max-width:var(--w);margin:1.5rem auto 0;padding:0 28px}
/* Core Vocabulary cards */
.lex-core-grid{display:grid;grid-template-columns:1fr 1fr;gap:0;border-top:1px solid var(--rule)}
.lex-cc{display:grid;grid-template-columns:1fr 130px;grid-template-areas:"role spark" "term spark" "def spark" "foot spark";gap:.1rem 1rem;align-items:start;padding:1.15rem 1.2rem;border-bottom:1px solid var(--rule);border-right:1px solid var(--rule)}
.lex-core-grid .lex-cc:nth-child(odd){border-left:1px solid var(--rule)}
.lex-cc:hover{background:var(--surface)}
.lex-cc-role{grid-area:role;font-family:var(--mono);font-size:.58rem;font-weight:600;letter-spacing:.14em;text-transform:uppercase;padding:.28em .55em;color:#fff;align-self:start;justify-self:start;line-height:1;margin-bottom:.55rem;background:var(--ink-muted);border-radius:1px}
.lex-cc-role:empty{padding:0;background:transparent;min-height:1.05em}
.lex-cc-role.role-keystone{background:var(--teal)}
.lex-cc-role.role-connector{background:var(--gold);color:oklch(0.30 0.06 60)}
.lex-cc-role.role-headliner{background:var(--accent)}
.lex-cc-term{grid-area:term;font-family:var(--display);font-weight:var(--display-weight);font-size:1.3rem;line-height:1.05;color:var(--ink);align-self:center}
.lex-cc:hover .lex-cc-term{color:var(--accent)}
.lex-cc-meta{display:none}
.lex-cc-def{grid-area:def;font-family:var(--serif);font-size:.92rem;line-height:1.45;color:var(--ink-muted);margin-top:.25rem}
.lex-cc-foot{grid-area:foot;font-family:var(--mono);font-size:.55rem;letter-spacing:.12em;text-transform:uppercase;color:var(--ink-faint);margin-top:.5rem}
.lex-cc-foot b{color:var(--ink-muted);font-weight:600}
.lex-cc-spark{grid-area:spark;align-self:center}
/* category lists */
.lex-catsec{scroll-margin-top:80px}
.lex-lines{display:grid;grid-template-columns:1fr 1fr;gap:0}
.lex-line{display:grid;grid-template-columns:minmax(150px,40%) 1fr;gap:1rem;align-items:baseline;padding:.8rem 1.1rem;border-bottom:1px solid var(--rule);border-right:1px solid var(--rule)}
.lex-lines .lex-line:nth-child(odd){border-left:1px solid var(--rule)}
.lex-line:hover{background:var(--surface)}
.lex-line-term{font-family:var(--display);font-weight:var(--display-weight);font-size:1.12rem;line-height:1.1;color:var(--ink)}
.lex-line:hover .lex-line-term{color:var(--accent)}
.lex-badge{font-family:var(--mono);font-size:.56em;color:var(--accent);vertical-align:super;margin-left:.4em}
.lex-line-def{font-family:var(--serif);font-size:.88rem;line-height:1.4;color:var(--ink-muted)}
.lex-soon{max-width:var(--w);margin:0 auto;padding:10px 28px 60px}
.lex-soon-inner{background:var(--surface-ink);color:oklch(0.92 0.006 70);padding:2rem 2.2rem}
.lex-soon h3{font-family:var(--mono);font-size:.68rem;letter-spacing:.18em;text-transform:uppercase;color:oklch(0.80 0.10 55);margin-bottom:.7rem}
.lex-soon p{font-family:var(--serif);font-size:1.05rem;color:oklch(0.82 0.008 70);max-width:70ch}
.lex-soon strong{color:oklch(0.97 0.006 70)}
.lex-soon a{color:oklch(0.86 0.10 55);border-bottom:1px solid oklch(0.60 0.10 55)}
.lex-soon a:hover{color:oklch(0.97 0.006 70)}
/* constellation CTA on the lexicon hero */
.lex-constellation-cta{display:inline-flex;align-items:center;gap:.5em;margin-top:1.4rem;font-family:var(--mono);font-size:.72rem;letter-spacing:.06em;text-transform:uppercase;color:var(--bg);background:var(--ink);border:2px solid var(--ink);padding:.7em 1.1em;transition:background .15s,color .15s}
.lex-constellation-cta:hover{background:transparent;color:var(--ink)}
/* see-all + back links */
.lex-seeall{display:inline-block;margin-top:1rem;font-family:var(--mono);font-size:.7rem;letter-spacing:.1em;text-transform:uppercase;color:var(--accent)}
.lex-seeall:hover{color:var(--accent-deep)}
.lex-back{display:inline-block;font-family:var(--mono);font-size:.7rem;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);margin-bottom:1.2rem}
/* live search results */
.lex-results{max-width:var(--w);margin:0 auto;padding:24px 28px 60px}
.lex-rescount{font-family:var(--mono);font-size:.66rem;letter-spacing:.12em;text-transform:uppercase;color:var(--ink-faint);margin:.4rem 0 1rem}
.lex-resgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:0;border-top:1px solid var(--rule)}
.lex-resitem{font-family:var(--display);font-weight:var(--display-weight);font-size:1.05rem;color:var(--ink);padding:.7rem .8rem;border-bottom:1px solid var(--rule);border-right:1px solid var(--rule)}
.lex-resitem:hover{background:var(--surface);color:var(--accent)}
@media(max-width:820px){
  .lex-core-grid{grid-template-columns:1fr}
  .lex-core-grid .lex-cc{border-left:1px solid var(--rule)}
  .lex-lines{grid-template-columns:1fr}
  .lex-lines .lex-line{border-left:1px solid var(--rule);grid-template-columns:1fr;gap:.2rem}
}
'''

PLAYER_JS = r'''
<script>
(function(){
  function fmt(s){s=Math.floor(s||0);var m=Math.floor(s/60),x=s%60;return m+":"+(x<10?"0":"")+x;}
  var current=null;
  document.querySelectorAll('.player').forEach(function(p){
    var src=p.getAttribute('data-src'), audio=null;
    var btn=p.querySelector('.pp'), fill=p.querySelector('.pfill'),
        knob=p.querySelector('.pknob'), track=p.querySelector('.ptrack'),
        cur=p.querySelector('.pcur');
    function ensure(){
      if(audio) return audio;
      audio=new Audio(src); audio.preload='metadata';
      audio.addEventListener('timeupdate',function(){
        var d=audio.duration||0, pct=d?audio.currentTime/d*100:0;
        fill.style.width=pct+'%'; knob.style.left=pct+'%'; cur.textContent=fmt(audio.currentTime);
      });
      audio.addEventListener('ended',function(){p.classList.remove('playing');});
      return audio;
    }
    btn.addEventListener('click',function(){
      ensure();
      if(audio.paused){
        if(current&&current!==audio){current.pause();current.__p.classList.remove('playing');}
        audio.play(); audio.__p=p; current=audio; p.classList.add('playing');
      } else { audio.pause(); p.classList.remove('playing'); }
    });
    track.addEventListener('click',function(ev){
      ensure();
      var r=track.getBoundingClientRect(), pct=(ev.clientX-r.left)/r.width;
      if(audio.duration) audio.currentTime=Math.max(0,Math.min(1,pct))*audio.duration;
    });
  });
})();
</script>
'''

SEARCH_JS = r'''
<script>
(function(){
  var q=document.getElementById('lexSearch'); if(!q) return;
  var R=document.getElementById('lexResults'), B=document.getElementById('lexBrowse');
  var A=window.LEX_ALL||[];
  q.addEventListener('input',function(){
    var v=q.value.trim().toLowerCase();
    if(!v){R.hidden=true; B.hidden=false; R.innerHTML=''; return;}
    var hits=A.filter(function(x){return x[0].toLowerCase().indexOf(v)>-1;});
    var h='<div class="lex-rescount">'+hits.length+' term'+(hits.length!=1?'s':'')+' matching "'+v.replace(/[<>&]/g,'')+'"</div><div class="lex-resgrid">';
    hits.slice(0,240).forEach(function(x){h+='<a class="lex-resitem" href="'+(window.LEX_BASE||'')+x[1]+'.html">'+x[0]+'</a>';});
    h+='</div>';
    if(hits.length>240) h+='<div class="lex-rescount">+ '+(hits.length-240)+' more. Refine your search</div>';
    R.innerHTML=h; R.hidden=false; B.hidden=true;
  });
})();
</script>
'''


GHOST_URL = os.environ.get("GHOST_URL", "https://ghost-production-198e.up.railway.app")

NAV = [
    ("search",      "Search",      "search.html"),
    ("archive",     "Archive",     "archive.html"),
    ("topics",      "Topics",      "tags/index.html"),
    ("lexicon",     "Lexicon",     "lexicon/index.html"),
    ("links",       "Links",       "links/index.html"),
    ("essays",      "Essays",      "tags/a-closer-look.html"),
    ("newsletters", "Newsletters", "tags/worthafortune.html"),
    ("podcast",     "Podcast",     "podcast.html"),
    ("report",      "Report",      "metrics.html"),
    ("about",       "About",       "about/index.html"),
]

# Short descriptor revealed on hover in the full-page takeover
NAV_DESC = {
    "search":      "Find anything, instantly",
    "archive":     "Every edition, dated",
    "topics":      "Browse by idea",
    "lexicon":     "The working vocabulary",
    "links":       "The reading room",
    "essays":      "A closer look",
    "newsletters": "Worth a fortune",
    "podcast":     "Listen in",
    "report":      "The corpus, quantified",
    "about":       "Who & why",
}

# ============================================================
# FULL-PAGE NAV TAKEOVER — shared across all three header systems
# (generate_site.site_top, tw_theme.masthead, mockup_home.render_masthead).
# Portable: only borrows --accent / --accent-deep / font vars; its dark
# palette is self-contained so it inverts every (cream) page identically.
# ============================================================
OVERLAY_CSS = r'''
/* ===== FULL-PAGE NAV TAKEOVER ===== */
html.nav-open{overflow:hidden}
.nav-takeover{
  position:fixed;inset:0;z-index:200;
  --nto-bg:#15110b;--nto-text:#f4eee1;--nto-muted:#9b9082;--nto-rule:rgba(244,238,225,.13);
  background:var(--nto-bg);color:var(--nto-text);
  display:flex;flex-direction:column;
  padding:clamp(.9rem,3vh,1.7rem) clamp(1.2rem,5vw,3.6rem);
  opacity:0;visibility:hidden;pointer-events:none;
  clip-path:inset(0 0 100% 0);
  transition:clip-path .55s cubic-bezier(.7,0,.18,1),opacity .01s linear .55s,visibility 0s linear .55s;
  overflow-y:auto;overscroll-behavior:contain;
}
html.nav-open .nav-takeover{
  opacity:1;visibility:visible;pointer-events:auto;clip-path:inset(0 0 0 0);
  transition:clip-path .62s cubic-bezier(.16,1,.3,1),opacity .01s;
}
.nto-bg{position:absolute;inset:0;overflow:hidden;pointer-events:none}
.nto-glow{position:absolute;inset:0;pointer-events:none;background:radial-gradient(115% 75% at 88% -12%,color-mix(in srgb,var(--accent) 40%,transparent),transparent 58%)}
.nto-monogram{position:absolute;right:clamp(-1rem,1vw,1.5rem);bottom:clamp(-4rem,-5vw,-1.5rem);font-family:var(--display);font-weight:400;font-size:min(48vh,40vw);line-height:.7;color:var(--nto-text);opacity:.045;pointer-events:none;user-select:none}
.nto-bar,.nto-nav,.nto-foot{position:relative;width:100%;max-width:1180px;margin-inline:auto}
.nto-bar{display:flex;align-items:center;justify-content:space-between;gap:1rem}
.nto-eyebrow{font-family:var(--mono);font-size:.66rem;letter-spacing:.22em;text-transform:uppercase;color:var(--nto-muted)}
.nto-eyebrow b{color:var(--accent);font-weight:400}
.nto-close{display:inline-flex;align-items:center;gap:.65em;font-family:var(--mono);font-size:.66rem;letter-spacing:.18em;text-transform:uppercase;color:var(--nto-text);background:transparent;border:1px solid var(--nto-rule);padding:.7em 1em;cursor:pointer;transition:border-color .2s,color .2s}
.nto-close:hover{color:var(--accent);border-color:var(--accent)}
.nto-close .x{font-size:1.05em;line-height:1}
.nto-nav{flex:1;display:flex;flex-direction:column;justify-content:center;padding:clamp(.4rem,1.4vh,1.3rem) 0}
.nto-row{display:grid;grid-template-columns:auto 1fr auto;align-items:center;column-gap:clamp(.8rem,2vw,1.6rem);padding:clamp(.3rem,1.05vh,.95rem) 0;border-top:1px solid var(--nto-rule);color:var(--nto-text);text-decoration:none;opacity:0;transform:translateY(56px)}
.nto-row:last-of-type{border-bottom:1px solid var(--nto-rule)}
html.nav-open .nto-row{opacity:1;transform:none;transition:opacity .6s ease,transform .7s cubic-bezier(.16,1,.3,1);transition-delay:calc(.08s + var(--i,0)*.06s)}
.nto-num{font-family:var(--mono);font-size:.7rem;letter-spacing:.14em;color:var(--accent);min-width:2.2em}
.nto-label{font-family:var(--display);font-weight:400;font-size:clamp(2.3rem,min(9vw,6.2vh),5.6rem);line-height:.94;letter-spacing:-.02em;transition:transform .4s cubic-bezier(.16,1,.3,1),color .25s ease}
.nto-desc{justify-self:end;text-align:right;font-family:var(--mono);font-size:.64rem;letter-spacing:.1em;text-transform:uppercase;color:var(--nto-muted);max-width:16ch;opacity:0;transform:translateX(-10px);transition:opacity .3s ease,transform .3s ease}
.nto-arrow{display:none}
@media(hover:hover){
  .nto-row:hover .nto-label{color:var(--accent);transform:translateX(clamp(8px,1.6vw,22px))}
  .nto-row:hover .nto-desc{opacity:1;transform:none}
}
.nto-foot{display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:1.2rem;padding-top:clamp(.7rem,1.8vh,1.4rem);border-top:1px solid var(--nto-rule);opacity:0;transform:translateY(20px)}
html.nav-open .nto-foot{opacity:1;transform:none;transition:opacity .5s ease,transform .6s cubic-bezier(.16,1,.3,1);transition-delay:.78s}
.nto-sub{font-family:var(--mono);font-size:.72rem;font-weight:500;letter-spacing:.12em;text-transform:uppercase;background:var(--accent);color:#fff;padding:.95em 1.6em;transition:background .2s}
.nto-sub:hover{background:var(--accent-deep)}
.nto-foot-meta{display:flex;flex-direction:column;gap:.4rem;text-align:right;margin-left:auto}
.nto-tag{font-family:var(--serif);font-style:italic;font-size:.95rem;color:var(--nto-text)}
.nto-elsewhere{font-family:var(--mono);font-size:.62rem;letter-spacing:.14em;text-transform:uppercase;color:var(--nto-muted)}
.nto-elsewhere a{color:var(--nto-muted);border-bottom:1px solid transparent;transition:color .2s,border-color .2s}
.nto-elsewhere a:hover{color:var(--accent);border-color:var(--accent)}
.nto-close-glyph{position:absolute;left:clamp(-1.4rem,-2vw,-.6rem);bottom:clamp(-.2rem,0vw,.6rem);font-family:var(--sans);font-weight:600;font-size:clamp(2.6rem,7vw,5rem);line-height:.7;color:transparent;-webkit-text-stroke:1.5px var(--nto-rule);background:none;border:none;padding:0;cursor:pointer;user-select:none;opacity:0}
html.nav-open .nto-close-glyph{opacity:1;transition:opacity .5s ease .5s,color .3s ease,-webkit-text-stroke-color .3s ease,transform .35s cubic-bezier(.16,1,.3,1)}
.nto-close-glyph:hover{color:var(--accent);-webkit-text-stroke-color:var(--accent);transform:translateY(-8px) rotate(-4deg)}
@media(max-width:860px){.nto-close-glyph{display:none}}
@media(max-width:620px){
  .nto-desc{display:none}
  .nto-foot{flex-direction:column;align-items:flex-start}
  .nto-foot-meta{text-align:left;margin-left:0}
}
@media(prefers-reduced-motion:reduce){
  .nav-takeover{clip-path:none!important;transition:opacity .2s ease,visibility 0s}
  html.nav-open .nav-takeover{transition:opacity .2s ease}
  .nto-row,html.nav-open .nto-row,.nto-foot,html.nav-open .nto-foot{transform:none;transition:opacity .2s ease;transition-delay:0s}
  html.nav-open .nto-close-glyph{transition:opacity .2s ease;transform:none}
}

/* ===== SEARCH ===== */
/* Deliberately a light instrument panel, not a second dark takeover — the nav
   overlay is for browsing, this is for aiming. Shared by the ⌘K overlay and
   search.html; the .tws-* result classes are emitted by assets/search.js.

   This block ships into two stylesheets with different token names — tw_theme's
   (--bg/--rule) and generate_site's paper palette (--paper/--paper-rule) — so
   every surface color resolves through a --tws-* alias with a fallback chain
   instead of assuming either one. Nothing here needs per-site string patching. */
:root{
  --tws-bg:var(--bg,var(--paper,#faf8f4));
  --tws-rule:var(--rule,var(--paper-rule,#e6e2d9));
  --tws-wash:color-mix(in srgb,var(--accent) 12%,transparent);
  --tws-mark:color-mix(in srgb,var(--accent) 24%,transparent);
  /* Fixed dark, NOT derived from --ink. Post pages run a dark theme where
     --ink inverts to near-white, which turned the scrim into a white wash and
     the drop shadow into a glow. A scrim is dark in both themes by definition. */
  --tws-shadow:#0a0907;
}
.site-top-search{display:inline-flex;align-items:center;gap:.55em;height:34px;padding:0 12px;background:transparent;border:1px solid var(--tws-rule);cursor:pointer;color:var(--ink-muted);font-family:var(--mono);font-weight:300;font-size:.66rem;letter-spacing:.12em;text-transform:uppercase;-webkit-tap-highlight-color:transparent;transition:border-color .15s,color .15s}
.site-top-search:hover{border-color:var(--ink);color:var(--accent)}
.site-top-search .tws-key{font-size:.62rem;letter-spacing:.06em;color:var(--ink-faint);border:1px solid var(--tws-rule);padding:.1em .4em;line-height:1}
@media(max-width:720px){.site-top-search .tws-lbl,.site-top-search .tws-key{display:none}.site-top-search{padding:0 10px}}

html.tws-open{overflow:hidden}
.tws-scrim{position:fixed;inset:0;z-index:210;background:color-mix(in srgb,var(--tws-shadow) 55%,transparent);backdrop-filter:blur(4px);opacity:0;visibility:hidden;pointer-events:none;transition:opacity .18s ease,visibility 0s linear .18s}
html.tws-open .tws-scrim{opacity:1;visibility:visible;pointer-events:auto;transition:opacity .18s ease}
.tws-panel{position:relative;max-width:760px;margin:min(9vh,88px) auto 0;background:var(--tws-bg);border:2px solid var(--ink);box-shadow:0 24px 70px -20px color-mix(in srgb,var(--tws-shadow) 45%,transparent);display:flex;flex-direction:column;max-height:min(76vh,720px);transform:translateY(-10px);opacity:0;transition:transform .28s cubic-bezier(.16,1,.3,1),opacity .18s ease}
html.tws-open .tws-panel{transform:none;opacity:1}
@media(max-width:820px){.tws-panel{margin:0;max-width:none;height:100%;max-height:none;border:none;border-bottom:2px solid var(--ink)}}

.tws-inputrow{display:flex;align-items:center;gap:.7rem;padding:14px 18px;border-bottom:2px solid var(--ink);flex-shrink:0}
.tws-glyph{font-size:1.1rem;color:var(--accent);line-height:1}
.tws-input{flex:1;border:none;outline:none;background:transparent;color:var(--ink);font-family:var(--sans);font-size:1.12rem;font-weight:500;letter-spacing:-.01em;min-width:0}
.tws-input::placeholder{color:var(--ink-faint);font-weight:400}
.tws-input::-webkit-search-cancel-button{display:none}
.tws-esc{font-family:var(--mono);font-size:.6rem;letter-spacing:.1em;text-transform:uppercase;color:var(--ink-faint);border:1px solid var(--tws-rule);padding:.25em .5em;background:transparent;cursor:pointer;flex-shrink:0}
.tws-esc:hover{color:var(--accent);border-color:var(--accent)}

.tws-results{overflow-y:auto;overscroll-behavior:contain;flex:1}
.tws-group + .tws-group{border-top:1px solid var(--tws-rule)}
.tws-grouphead{position:sticky;top:0;z-index:1;display:flex;align-items:baseline;gap:.6em;padding:.7rem 18px .45rem;background:color-mix(in oklch,var(--tws-bg) 94%,transparent);backdrop-filter:blur(6px);font-family:var(--mono);font-weight:300;font-size:.6rem;letter-spacing:.16em;text-transform:uppercase;color:var(--accent)}
.tws-grouphead .tws-count{color:var(--ink-faint)}
.tws-hit{display:flex;align-items:baseline;gap:1rem;padding:.6rem 18px;border-top:1px solid var(--tws-rule);color:var(--ink);scroll-margin:44px}
.tws-group .tws-hit:first-of-type{border-top:none}
.tws-hit-main{flex:1;min-width:0;display:flex;flex-direction:column;gap:.16rem}
.tws-hit-title{font-family:var(--sans);font-weight:600;font-size:.95rem;line-height:1.3}
.tws-term .tws-hit-title{font-family:var(--mono);font-weight:400;letter-spacing:.01em}
.tws-hit-sub{font-family:var(--serif);font-size:.85rem;line-height:1.45;color:var(--ink-muted);overflow:hidden;text-overflow:ellipsis;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.tws-hit-meta{font-family:var(--mono);font-size:.58rem;letter-spacing:.08em;text-transform:uppercase;color:var(--ink-faint);white-space:nowrap;flex-shrink:0}
.tws-hit:hover,.tws-hit.is-sel{background:var(--tws-wash)}
.tws-hit.is-sel .tws-hit-title{color:var(--accent-deep)}
.tws-hit mark{background:var(--tws-mark);color:inherit;padding:0 .08em}
.tws-more{padding:.5rem 18px .7rem;font-family:var(--mono);font-size:.6rem;letter-spacing:.1em;text-transform:uppercase;color:var(--ink-faint)}
.tws-more a{color:var(--accent);border-bottom:1px solid var(--tws-rule)}
.tws-status{padding:.6rem 18px;font-family:var(--mono);font-size:.58rem;letter-spacing:.1em;text-transform:uppercase;color:var(--ink-faint);border-top:1px solid var(--tws-rule)}
.tws-empty{padding:2rem 18px;text-align:center}
.tws-empty p{font-family:var(--serif);color:var(--ink-muted)}
.tws-empty em{color:var(--ink)}
.tws-empty-hint{font-family:var(--mono)!important;font-size:.62rem;letter-spacing:.1em;text-transform:uppercase;color:var(--ink-faint)!important;margin-top:.6rem}
.tws-hint{padding:1.4rem 18px;font-family:var(--serif);font-size:.92rem;line-height:1.6;color:var(--ink-muted)}
.tws-hint b{font-family:var(--mono);font-weight:400;font-size:.68rem;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);display:block;margin-bottom:.5rem}
.tws-seeds{display:flex;flex-wrap:wrap;gap:.4rem;margin-top:.9rem}
.tws-seed{font-family:var(--mono);font-size:.66rem;letter-spacing:.04em;color:var(--ink-muted);border:1px solid var(--tws-rule);padding:.3em .7em;cursor:pointer;background:transparent;transition:border-color .15s,color .15s}
.tws-seed:hover{border-color:var(--accent);color:var(--accent)}
.tws-foot{flex-shrink:0;display:flex;align-items:center;gap:1.2rem;padding:.55rem 18px;border-top:2px solid var(--ink);font-family:var(--mono);font-size:.56rem;letter-spacing:.1em;text-transform:uppercase;color:var(--ink-faint)}
.tws-foot .tws-corpus{margin-left:auto}
@media(max-width:560px){.tws-foot .tws-keys{display:none}}
@media(prefers-reduced-motion:reduce){
  .tws-panel,html.tws-open .tws-panel{transform:none;transition:opacity .15s ease}
  .tws-scrim{backdrop-filter:none}
}
'''

OVERLAY_JS = r'''(function(){
var root=document.documentElement,ov=document.getElementById('nav-takeover');
var back=document.querySelector('[data-back]');
if(back){back.addEventListener('click',function(e){try{if(history.length>1&&document.referrer&&new URL(document.referrer).origin===location.origin){e.preventDefault();history.back();}}catch(_){}});}
if(!ov)return;
var toggles=document.querySelectorAll('[data-nav-toggle]');
function set(o){root.classList.toggle('nav-open',o);ov.setAttribute('aria-hidden',o?'false':'true');toggles.forEach(function(b){b.setAttribute('aria-expanded',o?'true':'false');});}
toggles.forEach(function(b){b.addEventListener('click',function(e){e.preventDefault();set(!root.classList.contains('nav-open'));});});
ov.querySelectorAll('[data-nav-close],.nto-row,.nto-sub').forEach(function(a){a.addEventListener('click',function(){set(false);});});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&root.classList.contains('nav-open'))set(false);});
})();'''


# Example queries offered on the empty state — real, high-frequency Lexicon
# entries, so the first thing a reader clicks always lands on something rich.
SEARCH_SEEDS = ["quantum computing", "AGI", "digital privacy", "consciousness"]

# The ⌘K overlay. Markup + behaviour live here so nav_overlay() can drop them on
# every page at once (interior pages via masthead(), home via
# mockup_home.render_masthead()). Ranking and rendering are in assets/search.js;
# this only owns opening, keys, and selection.
SEARCH_OVERLAY_JS = r'''(function(){
var root=document.documentElement;
var scrim=document.getElementById('tws'),input=document.getElementById('tws-input');
if(!scrim||!input)return;
var results=document.getElementById('tws-results'),hint=document.getElementById('tws-hint');
var corpus=document.getElementById('tws-corpus');
var open=false,sel=-1,hits=[],last='',timer=null,loaded=false;

function setOpen(o){
  open=o;root.classList.toggle('tws-open',o);
  scrim.setAttribute('aria-hidden',o?'false':'true');
  if(o){
    if(!loaded){loaded=true;TWSearch.load(window.TW_BASE||'').then(function(){
      var s=TWSearch.stats();
      if(s&&corpus)corpus.textContent=s.posts+' pieces · '+s.terms+' terms';
      if(input.value.trim())run();
    });
    TWSearch.onUpgrade(function(){if(input.value.trim())run();});}
    setTimeout(function(){input.focus();input.select();},60);
  }else{sel=-1;}
}
function run(){
  var q=input.value.trim();
  if(q.length<2){results.innerHTML='';results.hidden=true;hint.hidden=false;sel=-1;hits=[];return;}
  hint.hidden=true;results.hidden=false;
  if(!TWSearch.ready()){results.innerHTML='<div class="tws-status">Loading the index…</div>';return;}
  var out=TWSearch.render(TWSearch.search(q),{limit:6,seeAllHref:(window.TW_BASE||'')+'search.html?q='+encodeURIComponent(q)});
  results.innerHTML=out.html;
  hits=[].slice.call(results.querySelectorAll('.tws-hit'));
  sel=hits.length?0:-1;paint();
}
function paint(){hits.forEach(function(a,i){a.classList.toggle('is-sel',i===sel);});
  if(sel>-1&&hits[sel])hits[sel].scrollIntoView({block:'nearest'});}
function move(d){if(!hits.length)return;sel=(sel+d+hits.length)%hits.length;paint();}

input.addEventListener('input',function(){
  if(input.value===last)return;last=input.value;
  clearTimeout(timer);timer=setTimeout(run,90);
});
input.addEventListener('keydown',function(e){
  if(e.key==='ArrowDown'){e.preventDefault();move(1);}
  else if(e.key==='ArrowUp'){e.preventDefault();move(-1);}
  else if(e.key==='Enter'){
    if(sel>-1&&hits[sel]){e.preventDefault();location.href=hits[sel].href;}
    else if(input.value.trim()){e.preventDefault();
      location.href=(window.TW_BASE||'')+'search.html?q='+encodeURIComponent(input.value.trim());}
  }
});
document.querySelectorAll('[data-tws-open]').forEach(function(b){
  b.addEventListener('click',function(e){e.preventDefault();setOpen(true);});});
scrim.addEventListener('click',function(e){if(e.target===scrim)setOpen(false);});
scrim.querySelectorAll('[data-tws-close]').forEach(function(b){
  b.addEventListener('click',function(){setOpen(false);});});
scrim.querySelectorAll('.tws-seed').forEach(function(b){
  b.addEventListener('click',function(){input.value=b.textContent;last='';run();input.focus();});});
document.addEventListener('keydown',function(e){
  if((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='k'){e.preventDefault();setOpen(!open);return;}
  if(open&&e.key==='Escape'){e.preventDefault();setOpen(false);return;}
  if(open)return;
  // "/" is the other muscle memory, but never steal it mid-typing.
  var t=e.target,tag=t&&t.tagName;
  if(e.key==='/'&&tag!=='INPUT'&&tag!=='TEXTAREA'&&!(t&&t.isContentEditable)){
    e.preventDefault();setOpen(true);}
});
})();'''


def search_overlay(prefix=""):
    """⌘K search panel — emitted on every page by nav_overlay()."""
    seeds = "".join(
        f'<button type="button" class="tws-seed">{s}</button>' for s in SEARCH_SEEDS)
    return f'''
<div class="tws-scrim" id="tws" role="dialog" aria-modal="true" aria-label="Search Token Wisdom" aria-hidden="true">
  <div class="tws-panel">
    <div class="tws-inputrow">
      <span class="tws-glyph" aria-hidden="true">⌕</span>
      <input id="tws-input" class="tws-input" type="search" autocomplete="off" autocorrect="off"
             spellcheck="false" placeholder="Search the Lexicon and every edition…" aria-label="Search">
      <button type="button" class="tws-esc" data-tws-close>Esc</button>
    </div>
    <div class="tws-results" id="tws-results" hidden></div>
    <div class="tws-hint" id="tws-hint">
      <b>Search everything</b>
      Every Lexicon term and the full text of every published edition and essay, indexed locally with no third party involved.
      <div class="tws-seeds">{seeds}</div>
    </div>
    <div class="tws-foot">
      <span class="tws-keys">↑↓ Navigate · ↵ Open · Esc Close</span>
      <span class="tws-corpus" id="tws-corpus">Loading index…</span>
    </div>
  </div>
</div>
<script>window.TW_BASE="{prefix}";</script>
<script src="{prefix}assets/search.js" defer></script>
<script>window.addEventListener('DOMContentLoaded',function(){{{SEARCH_OVERLAY_JS}}});</script>'''


def nav_overlay(prefix=""):
    rows = "".join(
        f'''<a class="nto-row" style="--i:{i}" href="{prefix}{href}">'''
        f'''<span class="nto-num">{i+1:02d}</span>'''
        f'''<span class="nto-label">{label}</span>'''
        f'''<span class="nto-desc">{NAV_DESC.get(k,"")}</span></a>'''
        for i, (k, label, href) in enumerate(NAV))
    return f'''
<div class="nav-takeover" id="nav-takeover" role="dialog" aria-modal="true" aria-label="Site index" aria-hidden="true">
  <div class="nto-bg" aria-hidden="true">
    <div class="nto-glow"></div>
    <div class="nto-monogram">&amp;</div>
  </div>
  <div class="nto-bar">
    <span class="nto-eyebrow">The Index <b>·</b> Token Wisdom</span>
    <button class="nto-close" data-nav-close aria-label="Close menu">Close <span class="x">✕</span></button>
  </div>
  <nav class="nto-nav">{rows}</nav>
  <div class="nto-foot">
    <a class="nto-sub" href="{GHOST_URL}/subscribe">Subscribe →</a>
    <div class="nto-foot-meta">
      <span class="nto-tag">Knowware is measured in lifetimes</span>
      <span class="nto-elsewhere"><a href="{GHOST_URL}" target="_blank" rel="noopener">Ghost</a> · <a href="https://github.com/iamkhayyam/tokenwisdom" target="_blank" rel="noopener">GitHub</a></span>
    </div>
  </div>
  <button class="nto-close-glyph" data-nav-close aria-label="Close menu">✕</button>
</div>
<script>{OVERLAY_JS}</script>
{search_overlay(prefix)}'''


def masthead(prefix="", active=""):
    return f"""
<header class="site-top">
  <div class="site-top-inner">
    <a class="site-top-back" href="{prefix}index.html" data-back aria-label="Back">&larr;<span>Back</span></a>
    <a class="site-top-mark" href="{prefix}index.html" aria-label="Token Wisdom home"><img src="{prefix}assets/crystal-ball.svg" alt="" class="tw-orb"></a>
    <button class="site-top-toggle" data-nav-toggle aria-label="Open menu" aria-expanded="false" aria-controls="nav-takeover">
      <span class="ham"><span></span><span></span><span></span></span>
      <span class="mtxt">Menu</span>
    </button>
    <button class="site-top-search" data-tws-open aria-label="Search" aria-controls="tws">
      <span aria-hidden="true">⌕</span><span class="tws-lbl">Search</span><span class="tws-key" aria-hidden="true">⌘K</span>
    </button>
    <a class="site-top-sub" href="{GHOST_URL}/subscribe">Subscribe</a>
  </div>
</header>
{nav_overlay(prefix)}"""


def footer(prefix=""):
    return f"""
<footer class="foot">
  <div class="foot-inner">
    <div class="wordmark"><img src="{prefix}assets/crystal-ball.svg" alt="" class="tw-orb"> Token Wisdom</div>
    <p class="foot-tag">The Newsletter of Record for the Future of Now · Knowware is measured in lifetimes.</p>
  </div>
</footer>"""


PAGINATE_CSS = r'''
/* reusable client-side pagination — activates on any [data-paginate] list */
.pgn{display:flex;flex-wrap:wrap;align-items:center;gap:.9rem 1.4rem;margin:1.5rem 0 .3rem;padding-top:1.1rem;border-top:1px solid var(--rule);font-family:var(--mono);font-size:.64rem;letter-spacing:.08em;text-transform:uppercase;color:var(--ink-faint)}
.pgn-info{color:var(--ink-muted)}
.pgn-sizes,.pgn-nav{display:flex;align-items:center;gap:.4em}
.pgn-sizes>span{margin-right:.15em}
.pgn button{font-family:var(--mono);font-size:.64rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--ink-muted);background:transparent;border:1px solid var(--rule);padding:.42em .62em;min-width:2.1em;cursor:pointer;transition:border-color .15s,color .15s}
.pgn button:hover:not(:disabled){border-color:var(--ink);color:var(--ink)}
.pgn button.on{border-color:var(--accent);color:var(--accent)}
.pgn button:disabled{opacity:.33;cursor:default}
.pgn-nav{margin-left:auto}
.pgn-pages{display:flex;gap:.3em;align-items:center}
.pgn-gap{color:var(--ink-faint);padding:0 .1em}
@media(max-width:640px){.pgn-nav{margin-left:0;width:100%}.pgn-pages .pgn-p{display:none}.pgn-pages .pgn-p.on{display:inline-block}}
'''

PAGINATE_JS = r'''
<script>
(function(){
  var SIZES=[25,50,75,100];
  function pageList(cur,count){
    if(count<=7){var a=[];for(var i=1;i<=count;i++)a.push(i);return a;}
    var out=[1],lo=Math.max(2,cur-1),hi=Math.min(count-1,cur+1);
    if(lo>2)out.push('…');
    for(var i=lo;i<=hi;i++)out.push(i);
    if(hi<count-1)out.push('…');
    out.push(count);return out;
  }
  function init(box){
    var sel=box.getAttribute('data-item');           // optional: paginate only matching children
    var items=[].filter.call(box.children,function(n){return n.nodeType===1&&(!sel||(n.matches&&n.matches(sel)));});
    var total=items.length;
    if(total<=SIZES[0])return;                       // short list: no controls
    var size=parseInt(box.getAttribute('data-page-size'),10)||parseInt(localStorage.getItem('pgnSize'),10)||SIZES[0];
    if(SIZES.indexOf(size)<0)size=SIZES[0];
    var page=1;
    var bar=document.createElement('div');bar.className='pgn';
    bar.innerHTML='<div class="pgn-info"></div>'
      +'<div class="pgn-sizes"><span>View</span>'+SIZES.map(function(s){return '<button type="button" data-s="'+s+'">'+s+'</button>';}).join('')+'</div>'
      +'<div class="pgn-nav"><button type="button" class="pgn-prev">‹ Prev</button><span class="pgn-pages"></span><button type="button" class="pgn-next">Next ›</button></div>';
    box.parentNode.insertBefore(bar,box.nextSibling);
    var info=bar.querySelector('.pgn-info'),pagesEl=bar.querySelector('.pgn-pages');
    function render(scroll){
      var pageCount=Math.max(1,Math.ceil(total/size));
      if(page>pageCount)page=pageCount;if(page<1)page=1;
      var start=(page-1)*size,end=Math.min(start+size,total);
      for(var i=0;i<total;i++)items[i].style.display=(i>=start&&i<end)?'':'none';
      info.textContent='Showing '+(start+1)+'–'+end+' of '+total;
      [].forEach.call(bar.querySelectorAll('.pgn-sizes button'),function(b){b.classList.toggle('on',+b.getAttribute('data-s')===size);});
      pagesEl.innerHTML=pageList(page,pageCount).map(function(p){
        return p==='…'?'<span class="pgn-gap">…</span>':'<button type="button" class="pgn-p'+(p===page?' on':'')+'" data-p="'+p+'">'+p+'</button>';
      }).join('');
      bar.querySelector('.pgn-prev').disabled=page<=1;
      bar.querySelector('.pgn-next').disabled=page>=pageCount;
      if(scroll){var y=box.getBoundingClientRect().top+window.scrollY-80;window.scrollTo({top:y,behavior:'smooth'});}
    }
    bar.addEventListener('click',function(e){
      var b=e.target.closest&&e.target.closest('button');if(!b)return;
      if(b.hasAttribute('data-s')){size=+b.getAttribute('data-s');localStorage.setItem('pgnSize',size);page=1;render(true);}
      else if(b.classList.contains('pgn-prev')){page--;render(true);}
      else if(b.classList.contains('pgn-next')){page++;render(true);}
      else if(b.hasAttribute('data-p')){page=+b.getAttribute('data-p');render(true);}
    });
    render(false);
  }
  function boot(){[].forEach.call(document.querySelectorAll('[data-paginate]'),init);}
  if(document.readyState!=='loading')boot();else document.addEventListener('DOMContentLoaded',boot);
})();
</script>
'''


def page(title, body, prefix="", lex=False, active="", extra_js="",
         description=None, og_url=None, og_image=None, suffix=SITE_TITLE):
    import html as _h
    css = BASE_CSS + OVERLAY_CSS + PAGINATE_CSS + (LEX_CSS + TERM_CSS if lex else "")
    fonts = ("https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700;800;900"
             "&family=Libre+Caslon+Display&family=Source+Serif+4:ital,opsz,wght@0,8..60,300;0,8..60,400;0,8..60,600;1,8..60,300;1,8..60,400"
             "&family=DM+Mono:wght@300;400;500&display=swap")
    return f"""<!DOCTYPE html>
<html lang="en"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{_h.escape(page_title(title, suffix))}</title>
{meta_head(title, description=description, prefix=prefix, url=og_url, image=og_image)}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{fonts}" rel="stylesheet">
<style>{css}</style>
</head><body>
{masthead(prefix, active)}
{body}
{footer(prefix)}
{extra_js}
{PAGINATE_JS}
</body></html>"""


TERM_CSS = r'''
.term-wrap{max-width:var(--w);margin:0 auto;padding:34px 28px 10px}
.term-back{display:inline-block;font-family:var(--mono);font-size:.7rem;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);margin-bottom:1.4rem}
.term-eyebrow{font-family:var(--mono);font-size:.7rem;letter-spacing:.16em;text-transform:uppercase;margin-bottom:.6rem}
.lex-text-accent{color:var(--accent)} .lex-text-teal{color:var(--teal)} .lex-text-gold{color:var(--gold)} .lex-text-mint{color:var(--mint)}
.term-title{font-family:var(--display);font-weight:var(--display-weight);font-size:clamp(2.6rem,6vw,4.6rem);line-height:.92;letter-spacing:-.03em;color:var(--ink);margin-bottom:1rem}
.term-def{font-family:var(--serif);font-size:clamp(1.25rem,2.4vw,1.7rem);line-height:1.4;color:var(--ink);max-width:780px;margin-bottom:.6rem}
.term-def-src{font-family:var(--mono);font-size:.68rem;letter-spacing:.04em;color:var(--ink-faint);margin-bottom:2.4rem}
.term-def-src a{color:var(--ink-muted);border-bottom:1px solid var(--rule)} .term-def-src a:hover{color:var(--accent)}
.term-stats{display:grid;grid-template-columns:repeat(4,1fr);gap:0 clamp(1.4rem,3vw,3rem);padding:1.4rem 0 1.5rem;border-top:1px solid var(--rule);margin-bottom:2.6rem}
.term-stat{display:grid;grid-template-rows:auto auto;gap:.5rem;align-content:start}
.term-stat .ts-num{order:2}
.term-stat .ts-lbl{order:1}
.ts-num{font-family:var(--display);font-weight:var(--display-weight);font-size:clamp(1.5rem,2.3vw,2rem);color:var(--ink);line-height:.95;letter-spacing:-.015em}
.ts-lbl{font-family:var(--mono);font-size:.62rem;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-muted);line-height:1}
.term-section{margin-bottom:2.8rem}
.term-h3{font-family:var(--display);font-weight:var(--display-weight);font-size:1.6rem;color:var(--ink);margin-bottom:.5rem}
.term-h3-count{font-family:var(--mono);font-style:normal;font-size:.8rem;color:var(--ink-faint)}
.term-arc-note{font-family:var(--serif);color:var(--ink-muted);font-size:.98rem;margin-bottom:1.2rem;max-width:680px}
.term-arc-note a{color:var(--accent)}
.bar-timeline{display:flex;align-items:flex-end;gap:2px;height:var(--bt-h,130px);border-bottom:1px solid var(--ink)}
.bt-col{display:flex;align-items:flex-end;justify-content:center;height:100%}
.bt-bar{width:70%;min-height:1px;opacity:.82;border-radius:1px 1px 0 0}
.def-history{list-style:none;margin:0}
.def-history li{font-family:var(--serif);font-size:.98rem;line-height:1.55;color:var(--ink-muted);padding:.7rem 0;border-bottom:1px solid var(--rule)}
.dh-ed{font-family:var(--mono);font-size:.62rem;letter-spacing:.12em;text-transform:uppercase;color:var(--accent);margin-right:.7em}
.term-body{display:grid;grid-template-columns:1fr 280px;gap:3rem;align-items:start}
.term-posts{display:flex;flex-direction:column}
.term-post{display:flex;justify-content:space-between;align-items:baseline;gap:1rem;padding:.7rem 0;border-bottom:1px solid var(--rule)}
.term-post a{color:var(--ink)} .term-post a:hover{color:var(--accent)}
.tp-title{font-family:var(--serif);font-size:1rem}
.tp-meta{font-family:var(--mono);font-size:.6rem;letter-spacing:.08em;text-transform:uppercase;color:var(--ink-faint);white-space:nowrap;flex-shrink:0}
/* appearance kind badge — Defined (newsletter) vs Discussed (essay) */
.ap-kind{display:inline-block;font-family:var(--mono);font-size:.5rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;padding:.2em .5em;border-radius:2px;margin-right:.6em;vertical-align:.12em}
.ap-defined{background:color-mix(in oklch,var(--accent) 15%,transparent);color:var(--accent-deep,var(--accent))}
.ap-discussed{background:color-mix(in oklch,var(--teal) 15%,transparent);color:var(--teal)}
.term-side{position:sticky;top:70px}
.term-side-block{margin-bottom:1.8rem}
.term-side-block h4{font-family:var(--mono);font-size:.62rem;letter-spacing:.16em;text-transform:uppercase;color:var(--ink-muted);margin-bottom:.7rem}
.term-role{display:inline-block;font-family:var(--mono);font-size:.6rem;letter-spacing:.14em;text-transform:uppercase;padding:.45em .85em;border-radius:2px;margin-bottom:.7rem}
.role-keystone{background:var(--teal);color:#fff}
.role-connector{background:var(--gold);color:#3a2600}
.role-headliner{background:var(--accent);color:#fff}
.term-role-note{font-family:var(--serif);font-size:.84rem;line-height:1.5;color:var(--ink-muted);max-width:260px}
@media(max-width:820px){.term-body{grid-template-columns:1fr;gap:2rem}.term-side{position:static}.term-stats{grid-template-columns:1fr 1fr;row-gap:1.2rem}}
'''
