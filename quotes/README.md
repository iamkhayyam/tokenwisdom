# quotes/ — quote clips pipeline

Finds the most quotable lines in Token Wisdom and turns them into short branded clips
(MP4 for every platform, GIF for the square/portrait cuts). Output media is **never committed**
(`quotes/out/` and `quotes/.cache/` are gitignored); finished media belongs in R2, like the social cards.

```
select_quotes.py   score + extract verbatim candidates (essays, lexicon, optional PDF candidates)
shortlist.json     the ranked, owner-vetted list (source of truth)   → shortlist.md is the readable view
render_clips.py    quote → HTML/CSS animation → Playwright frames → ffmpeg MP4 + GIF
capture.js         deterministic frame capture (called by render_clips.py)
make_drafts.py     clips → zernio ContentItems → per-platform DRAFT captions (never sends)
pdf_ingest.py      PDF folder → candidates carrying document + page (plugs into select_quotes)
review_sheet.py    contact sheets of final frames for quick review
drafts/            committed caption drafts (text only)
```

## Run it

Needs: `ffmpeg`, Node + `playwright` (Chromium), Python 3 + Pillow. Fonts (Libre Caslon Display, Source Serif 4,
DM Mono) are fetched once from Google Fonts into `quotes/.cache/`, then renders work offline.
Set `SOCIAL_CARD_CHROME` only if Playwright's own Chromium isn't available.

```bash
# 1. a new essay → best candidates (printed, nothing rendered)
python3 quotes/select_quotes.py --slug the-cost-of-being-right --top 10

# 2a. render the top 3 auto-picked lines of that essay (all 3 formats + GIFs)
python3 quotes/render_clips.py --slug the-cost-of-being-right --top 3

# 2b. render one chosen line (must be verbatim in the post, or the script refuses)
python3 quotes/render_clips.py --slug human-in-the-room --quote "The blank page is not an obstacle to thinking; it is the instrument of thinking."

# 2c. render approved shortlist entries
python3 quotes/render_clips.py --ids q01,q02 --out quotes/out/batch1 --jobs 4

# 3. review, then draft captions (dry/draft only)
python3 quotes/review_sheet.py quotes/out/batch1
python3 quotes/make_drafts.py --batch batch1 --render-dir quotes/out/batch1
```

Options: `--formats square,portrait,story,landscape`, `--theme paper|dark|auto` (auto = paper for essays, dark
for lexicon), `--no-gif`, `--force`. A shortlist entry may carry `"emphasis": ["words","to","highlight"]`
(exact run of words in the quote); otherwise the last few content words are highlighted.
Rendering takes ~25-45 s per clip-format on 4 cores.

## Selection
`select_quotes.py` hard-rejects: wrong length (6-32 words), questions that run long, URLs/citations/numbers,
anything containing quotation marks (could be someone else's words), internal references ("above", "this section"),
dangling openers (This/That/But/It…), fragments. It then scores: tightness, negation-then-reframe, contrast,
universal claims, definition shape, own-paragraph, punch inside a long paragraph, parallel rhythm; it penalises
stock phrasing ("not just", "landscape", "rather than"…). Scoring only narrows 2,000+ candidates; the shortlist
was finished by hand. Quotes are single sentences or adjacent pairs, copied unchanged;
`verify()` asserts each is a substring of the source and `render_clips.py` re-checks before every render.
Podcast-blurb headers, epigraphs, reference lists and paywall boilerplate are stripped.
**Newsletter editions and `#unlisted` posts are skipped** (editions mix curated third-party text);
`--include-editions` exists but tags results `warning: verify authorship`.

## Animation approach — HTML/CSS (chosen) vs credit-based generation
| | HTML/CSS + Chrome + ffmpeg (built) | Higgy_Baby `generate_video` |
|---|---|---|
| Cost | free | quoted **56 credits for one 8 s 9:16 clip** (seedance_2_5, background only) |
| Text fidelity | exact: real fonts, verbatim | generative models garble text; text would still be overlaid by us |
| Brand match | uses make_social_cards palette/fonts | style drifts per generation |
| Repeatable | deterministic, re-run per essay | non-deterministic, paid per try |
| Output | 0.5-0.9 MB MP4, 2.5-3.7 MB GIF | larger, needs download |
Worth paying for only: a hero/launch piece, or an abstract motion *background* or sound bed under the same
overlay. Nothing in this pipeline spends credits; any use needs an owner-approved budget and a fresh estimate.

## Formats and limits
square 1080×1080 · portrait 1080×1350 · story 1080×1920 (IG/TikTok UI bands kept clear) · landscape 1280×720 (opt-in).
30 fps H.264 yuv420p, faststart, silent (captions = the animated quote, readable muted); 6-15 s (scaled to word
count); GIF 540 px / 12 fps. Visible: attribution (author, title, date), `tokenwisdom.org`, progress bar.
`render_clips.py` warns above 50 MB MP4 / 15 MB GIF (X) / outside 6-15 s. Silent video is accepted by the
platforms' upload UIs; add an audio bed only if the owner wants one.

## PDF side (not available in this session)
The edition/gap-filling PDFs live on the owner's drive (`lexicon.py` expects `/Volumes/SSD/✨ TOKN`). Once a folder
is reachable run `pdf_ingest.py <folder>`; candidates carry `document` + `page`, are flagged `needs_review`, and
render_clips refuses PDF quotes without both. Tested only on a PDF generated from an essay, not real editions.

## Publishing (NOT done)
Nothing has been uploaded, scheduled or posted. Planned flow once approved: upload approved MP4/GIF to R2 under
`clips/` (same bucket and signing code as `r2_sync.py`; a `clips` manifest in `data/` would mirror
`social_cards.json`), then feed `drafts/<batch>.jsonl` to `zernio.py` in draft mode.
Note: `zernio.py` links to `https://iamkhayyam.github.io/tokenwisdom/posts/<slug>.html`, while `seo.py` and
`shortlist.json` use the canonical `https://tokenwisdom.org/posts/<slug>`. Pick one before anything is posted.
