# Token Wisdom: upcycling plan for Substack, Beehiiv and Medium

**Status:** plan and drafts only. Nothing has been posted, sent, imported or scheduled; no accounts were created; no existing post, Ghost content or file under `docs/` was touched. Everything lives under `syndication/`.
**Date:** 2026-12-11. **Branch:** `claude/sharp-goldberg-kmckte` (off `origin/master`).

## 0. Executive summary

1. **The unit to syndicate is *A Closer Look*:** the weekly long-form essay series (128 posts, Jan 2024-Jun 2026, mean ~2,700 words). 123 of those pass the eligibility screen. The 109 weekly editions are link digests and mostly dependent on their week; leave them out except as the digest variation (§3).
2. **Don't paste; rewrite, and use each platform for one job.** Substack = the subscriber product (trimmed standalone cuts + Notes). Medium = discovery (opinion cuts, ideally via a publication; the only platform with a verified canonical mechanism). Beehiiv = growth experiments (series, welcome automation, referrals).
3. **The duplicate-content risk is the reverse of the owner's assumption.** "Almost nobody has read them" is *why* republishing is low-risk reputationally. But Substack and Medium domains are likely to out-rank a newer domain for the same text, so a verbatim copy can take the search traffic away from tokenwisdom.org. Controls: Medium via import-by-URL (auto canonical to the original), and **deliberately distinct, shorter rewrites on Substack and Beehiiv**, where I found no canonical control.
4. **Research papers: ~1 in 12, not 1 in 2.** Realistic: 2-3 position papers in six months, 6-10 in eighteen. One outline delivered (`papers/TWP-01`). Programme-adjacent essays must be routed to the Constitutional Forcing registry, not numbered here (§5).
5. **Several essays should not go out at all** until the owner decides: 18 essays are tagged `#unlisted` on the site, 2 essays are non-public (and across the whole corpus 31 posts are `members` and 1 is `paid`, nearly all editions); and a few have factual problems I could see (§6).
6. **Built:** `audit.py` (scoring), `export_post.py` (post → clean Markdown/HTML per platform, with warnings for everything it strips), three pilot drafts and one paper outline. **Not built:** any posting automation. None is recommended (§4).

## 1. Audit and ranked shortlist

### Corpus facts (from `data/all_posts.json`)

| | Count |
|---|---|
| Posts | 284 |
| Essays (non-edition, per the build's `is_newsletter()` rules) | 175 |
| Weekly editions | 109 |
| Essays in the *A Closer Look* series | 128 (123 eligible) |
| Essays pre-2024 | 40 (26 eligible): 2013-15 personal-advice and LinkedIn/Medium commentary, 2022-23 LayerZero/Ordinals/AI-hype |
| Excluded from scoring | 30: 2 non-public essays (1 `members`, 1 `paid`), 17 more `#unlisted`, 14 under 700 words (some overlap) |
| Eligible essays scored | 145 |

Full table: `syndication/audit_ranked.md` (generated) and `syndication/audit.csv`. Regenerate with `python3 syndication/audit.py`.

### How the score works, and its limits

`audit.py` scores 0-100: **evergreen (30)** (penalizes news-hook phrases, dated-year mentions, age); **length fit (15)** (1,800-5,000 words ideal); **argument proxies (20)** (headings, explicit thesis phrases, a distilled excerpt, numbers); **related material (15)** (margin notes, Lexicon-term hits, outbound links). It's a triage heuristic. The top 30 differ by only ~7 points, so **the shortlist below is curated by hand**: I read five essays in full (marked ●) and the rest from headings and excerpts. The heuristic would also have put "Threading a Very Fine Needle" at #1; I'm holding that one back (§6).

### Shortlist

Tier A = strongest standalone, evergreen, sourced. Variation letters are defined in §3.

| # | Essay (slug) | Date | Words | Why | Best first use |
|---|---|---|---|---|---|
| A1 | ● **Data Is Not the New Oil** (`data-is-not-the-new-oil`) | 2026-05 | 3,051 | One idea, four-axis argument, 11 real sources, honest about what's unsettled. Evergreen. | **Substack, A** (pilot drafted) |
| A2 | ● **The Race That Eats Its Own Rules** (`the-race-that-eats-its-own-rules`) | 2026-03 | 3,064 | Structural argument, Franck Report analogy, well-sourced. Dated facts are 2022-23, stable. | **Medium, D** (pilot drafted) |
| A3 | ● **The Cost of Being Right** (`the-cost-of-being-right`) | 2026-05 | 4,942 | Splits into natural sections; clear mechanism. | **Beehiiv, C** (pilot drafted) |
| A4 | ● **The Double Collapse** (`the-double-collapse`) | 2026-02 | 2,979 | Sharp thesis, two real 2026 sources. | Substack A later; **paper TWP-01** |
| A5 | AI Didn't Break Democracy. We Did. Four Decades Ago. | 2026-01 | 3,382 | Contrarian, well-structured (8 sections), 16 links. | Medium D |
| A6 | The Misinformation Industrial Complex | 2025-06 | 2,371 | 30 outbound links, clear anatomy. Check the "fake corporate exodus" examples for staleness. | Medium D or Substack A |
| A7 | Human-in-the-Room | 2026-05 | 3,874 | Strong concept ("liability absorption layer"); essay anticipates the strongest counter-case. | Substack A |
| A8 | The Persistence of Inferior Standards | 2026-02 | 2,424 | Standalone and timeless in theme (not read in full). | Substack A / Beehiiv C |
| A9 | The Bible: Humanity's First Large Language Model? | 2025-02 | 2,893 | High-concept, shareable; **needs a scholar's read** before going wide. | Medium D |
| A10 | Intelligence Without Experience | 2025-11 | 2,679 | Organoid hook; science claims need re-checking. | Substack A |
| A11 | When Intelligence Becomes Its Own Enemy | 2025-06 | 2,264 | Relatable opening, structural conclusion. | Beehiiv C |
| A12 | The Startup States of America | 2025-06 | 2,835 | Clear argument; some dated political context. | Medium D |

**Tier B: "what changed since I wrote this" (variation B).** These made time-bound predictions; the update is the product. *Each needs facts from the owner or a verified source; I did not research post-publication events.* `The Digital Biomarker Revolution: ...by 2030` (2024-09), `The Emerging Security Paradigm in AI Development` (2025-03; the "MAIM" frame), `The Strategic Manifesto: Anthropic's Calculated Move` (2024-11), `The Consulting Industry's Terminal Diagnosis` (2025-04), and the pair `No One Leaves a Good Company: An OpenAI Story` (2024-12) + `Again, No One Leaves A Good Company` (2025-12), which is a ready-made "then and now" series.

**Tier C: the *Dear ___* letters** (`Dear Dario,`, `Dear Sam,`): strong voice, but tied to events (Dear Sam scores 6 news hooks). Best as variation B, or left on-site.

**Hold / do not syndicate** pending the owner: all `#unlisted` (18, including `del-icio-us-was-right-we-built-claudacious`), all non-`public`; the 2013-14 personal/advice pieces and 2023 crypto/AI-hype pieces (dated, and the crypto ones raise disclosure questions); *The Speed Trap* (ADHD claims: medical-claims risk); *Threading a Very Fine Needle* (§6).

**Programme-adjacent essays** (`the-cow-came-last`, `when-twos-company-threes-a-revolution`, `the-wrong-name-on-the-door`, and others): see §5.

## 2. Platform strategy

Full research with sourcing labels: `PLATFORMS.md`. Key points:

| Platform | Job in this plan | Method | Verified limits |
|---|---|---|---|
| **Substack** | Subscriber product + Notes | Paste distinct trimmed cuts (A) from exporter output | No canonical setting found; no official publishing API; importer exists but don't use on the archive |
| **Medium** | Discovery | Import-by-URL where verbatim and canonical is wanted; otherwise paste opinion cut (D) and submit to a publication | Import sets canonical to the original and backdates; API closed to new integrations; AI-written text barred from the paywall and needs disclosure |
| **Beehiiv** | Growth experiments | Series (C) as welcome automation; referral and recommendations tests | Create-post API is beta with inconsistent plan requirements; no canonical field found; free vs paid recommendation tiers |

**Why not all three do the same thing:** Substack's reader wants a *subscription* reason; Medium's reader wants *a take*; Beehiiv's value here is the *mechanism* (automation + referral), not another archive.

## 3. Variation strategy

One idea, never the same text twice. Seven variations:

| | Variation | What it is | Fits | Needs the owner |
|---|---|---|---|---|
| **A** | Trimmed standalone | ~1,000-1,300 words, one idea, no weekly context | Substack | edit + approve |
| **B** | "What changed since I wrote this" | Short update: claim, what happened, verdict (right/wrong/partly) | Substack, Medium | **supplies the post-publication facts** |
| **C** | Series split | 3-5 emails of 600-800 words from one long essay; hand-offs between parts | Beehiiv | approve; set up automation by hand |
| **D** | Opinion cut | New headline, claim-first, fewer hedges, one strong analogy, ~1,000 words | Medium | edit; decide on AI disclosure |
| **E** | Weekly-edition digest | From a *weekly edition*, one theme + 5 curated links + one essay link | Substack/Beehiiv | links already curated in `data/links` |
| **F** | Lexicon explainer | One Lexicon term ("compliance evidence", "residual") defined with a short essay hook; the 2,058-term glossary is an unused asset | Notes, Beehiiv, Medium | pick terms |
| **G** | Thread/Notes split | 5-8 short posts from one essay's strongest passages | Substack Notes (and later the social layer via `zernio.py`) | approve |

**Rules:** (1) A given essay appears at most **once per platform**, and no more than **two platforms**, in different variations. (2) Each variation must be *shorter* than the source except C (which splits it). (3) Every piece links back to the canonical `https://tokenwisdom.org/posts/<slug>` with one line of origin copy. (4) No variation adds a claim not in the source; if an update (B) adds facts, they come with a source the owner has opened.

### Duplicate-content and SEO policy

- **What I verified:** Medium's import tool adds a canonical link to the source and backdates **[O]**. For Google, a search summary of its Search Central pages says cross-domain canonicals are still supported but no longer recommended as the way to handle syndication (partners' pages "are often very different"), and that the most effective fix is for partners to block indexing **[O via summary; I could not read the page]**. I found no canonical setting on Substack or Beehiiv.
- **So:** (1) **Medium:** where the post is verbatim, import by URL so the canonical points at the site. Where it's a rewrite, treat it as a distinct article and link back. (2) **Substack/Beehiiv:** only post *rewrites* (A, C, D, E), which are different enough to be their own pages, never full reposts. (3) **Never mass-import the archive** to any platform. (4) tokenwisdom.org already emits its own canonical on every page (`seo.py`), so the home copy is consistently marked.
- **Monitor** (after the first live pieces, owner's job): do the platform copies rank above the originals for the exact title? If yes, increase divergence or add noindex where the platform allows it. I have no tool to measure this.

## 4. Cadence

A **12-week pilot** after owner approval of the three drafts (nothing starts without that):

| Weeks | Output | Notes |
|---|---|---|
| 0 | Owner decisions (§7); fix drafts | no posting |
| 1-12 | **1 Substack trimmed cut per week** (A) + **1 Medium opinion cut every other week** (D) + **1 Beehiiv series in week 3 and week 9** (C) | all different essays; no essay on two platforms in the same week |
| every week | One short Notes thread (G) | optional |
| 12 | Review: subscribers gained per platform, per-piece reads, whether any copy outranks the canonical | decide scale-up or stop |

That's about 12 + 6 + 2 series = **~20 pieces from ~16 essays in a quarter**. At that rate the 123-essay series is a two-year program, not a sprint, which is the right pace for quality control (every piece needs the owner's read). The existing weekly site essay stays the lead; upcycle slots are *additional*, and shouldn't displace new writing. `zernio.py sync` runs on each build (dry-run) and would need to be told not to double-announce an upcycled essay once posting is ever enabled; nothing to change now.

## 5. Research papers

See `PAPERS.md` (assessment and venue status) and `papers/TWP-01_double-collapse_outline.md`.

- **Target:** 2-3 position papers in six months; 6-10 in eighteen. Not ~85.
- **Constitutional Forcing registry:** I read `constitutional-forcing-programme`. It lists p01-p09, next free **p10**, six empty queue slots, and a rule that numbers are assigned only when a paper is finalised. **I did not edit the registry or create any `p`-number or Q-slot.** The outline uses a made-up working label (`TWP-01`) that is explicitly not a programme number. Essays that discuss the triangle/ternary/sieve material (`the-cow-came-last`, `when-twos-company-threes-a-revolution`, etc.) are the owner's call on whether they are companion essays or seeds of programme papers.
- **Claims I can't verify** are enumerated in `PAPERS.md` and in each draft's header.

## 6. Problems found in the source essays (for the owner)

1. **Threading a Very Fine Needle** gives the departure date as "February 9th, 2025" but is published 2026-02-12, spells the researcher's name two ways ("Meranek"/"Mrinank"), and goes from a conversation-sample study to "that's the poison spreading through the system". Fix or confirm before anyone republishes.
2. **Race That Eats Its Own Rules:** "Every major... in 2022... decided not to release" is broader than I could support. The final inference about a named individual's safety decisions is speculation. Both are handled in the Medium draft's header.
3. **Bio blocks and footers** link to the gated `tokenwisdom.ghost.io`, and the images are hosted on the Ghost/Railway origin. The exporter strips/warns on both, but the on-site copies still have them.
4. **Typos** in published text (e.g. "workm" in The Double Collapse). Not changed; existing posts are out of scope.
5. **Excerpt prefix** `W22 -` / `W09 -` appears on most excerpts (week code). The exporter strips it from subtitles.
6. **Compliance Is an Evidence Problem** discloses the author's stake in the solution; any syndicated version must keep that disclosure.
7. **Three essays include "Pearls of Wisdom" bookmark-card promos at the end** (paywall stubs for the *next* edition). They'd read as broken on another platform; stripped by the exporter.

## 7. Open questions for the owner

1. **Posting authority and accounts:** do accounts exist on all three? Which plan on Beehiiv (it determines whether the Create-post API is even available)? Who clicks "publish"?
2. **Duplicate-content appetite:** are you happy with *rewrites only* on Substack/Beehiiv, accepting no canonical control? Or do you want verbatim copies and are prepared to accept the ranking risk?
3. **`#unlisted` posts:** what does the tag mean (hidden on purpose, or a leftover from the Ghost import)? Treated as "do not syndicate" until you say.
4. **Members and paid posts** (2 essays; 32 posts counting editions): confirm they are never to be syndicated.
5. **AI-use disclosure:** the drafts are AI-assisted trims of your own text. Medium has a policy on this; do you want disclosure on every platform, and how much editing makes it "yours"?
6. **Paywall:** is any of this meant to be paid on Substack/Beehiiv/Medium? I assumed free.
7. **Programme boundary:** do Token Wisdom essays ever carry the Constitutional Forcing programme's name or numbers? Are `the-cow-came-last` and `when-twos-company-threes-a-revolution` companion essays? Which affiliation should appear on a preprint?
8. **Papers:** are you willing to put 30-60 hours per paper in (the reading and source-checking cannot be delegated safely)? Which one first: TWP-01?
9. **"What changed since" updates (B):** I can structure them but can't supply what happened after publication; who sources the facts?
10. **Corrections:** are you happy for the factual problems in §6 to be fixed at the source (on the site) before they are syndicated?
11. **Images:** OK to re-host any needed image on the target platform by hand, since Ghost-origin URLs may disappear.

## 8. Tooling

| Tool | Status | Notes |
|---|---|---|
| `syndication/audit.py` | **built, run** | Reads `data/*`, writes `audit.csv`, `audit_ranked.md`. Read-only. Heuristic; document in header. |
| `syndication/export_post.py` | **built, run on 3 posts** | `python3 syndication/export_post.py <slug> --platform {markdown,substack,beehiiv,medium}`; `--list`, `--stdout`, `--no-refs`, `--keep-author`. Strips Ghost furniture and reports each removal; warns on Ghost-origin images and links, non-public posts, `#unlisted`, dated phrasing. Writes to git-ignored `syndication/out/`. No network, no posting. Stdlib only. **Limits:** no unit tests; handles the Ghost HTML in these posts but table, embed and gallery blocks are only passed through; footnote numbering is kept as written. |
| `syndication/tracker.csv` | **template** | One row per planned piece (slug, platform, variation, status, owner approval, canonical handling, URL, date). Statuses: `idea → draft → owner-approved → posted → measured`. Nothing is `posted`. |
| Claim-extraction helper | **proposed** | Pull every number, year, named person/organization and citation from an essay into a checklist so a human can verify each one. The highest-value next tool. |
| Posting automation | **not recommended** | Medium API is closed; Substack's is unofficial; Beehiiv's is beta and plan-gated. Human copy/paste keeps a person in the loop and avoids account/ToS risk. |

## 9. What's in this directory

```
syndication/
  PLAN.md                  this file
  PLATFORMS.md             platform research with source-quality labels
  PAPERS.md                paper assessment, venues, claim flags
  audit.py  audit.csv  audit_ranked.md
  export_post.py           exporter (outputs go to out/, ignored by git)
  tracker.csv              planning template
  drafts/
    substack_data-is-not-the-new-oil.md          (variation A)
    medium_the-race-that-eats-its-own-rules.md   (variation D)
    beehiiv_why-we-stay-wrong-series.md          (variation C; 3 emails)
  papers/
    TWP-01_double-collapse_outline.md
```

## 10. How I checked my own work

- `audit.py` and `export_post.py` were run against the real corpus; the exporter output was read for three posts and the HTML conversion for two. No automated tests exist.
- I read five essays in full and used headings and excerpts for others; the shortlist reflects that.
- Platform facts: see the labels in `PLATFORMS.md`. Four web-fetch agents could not reach the vendor help centers (blocked hosts), so most platform detail is second-hand.
- Draft claims were compared by me against the source essay, not against outside sources. Items I could not confirm are tagged `[VERIFY]` in the text or listed in each draft's header.
