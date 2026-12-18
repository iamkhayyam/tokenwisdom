# Decision log and resume notes

## Status (2026-12-11)
- Branch: `claude/lucid-pasteur-dk14wt` (off `origin/master` at 7c8a185c). No PR opened.
- Stage 1 (corpus read): **done**. `notes/01-theme-map.md`; raw reader notes in `notes/raw/`.
- Stage 2 (concepts): **done; owner chose Concept 1**. `notes/02-concepts.md`.
- Stage 3 (outline): **done, waiting at Gate 2**. `notes/03-outline.md`.
- Stages 4-5: not started. Do not start until the owner approves the outline.

## Decisions
| # | Decision | Owner call | Date |
|---|---|---|---|
| 1 | Primary source pool: `a-closer-look` essays (128, ~345k words); editions as pointer material only | Proposed by assistant after owner shared the A Closer Look tag page | 2026-12-11 (pending confirmation) |
| 2 | Concept: **1, structural argument book** | Owner replied "1" at Gate 1 | 2026-12-11 |
| 3 | Title | **Open** | |
| 4 | Relation to the announced *Knowware* book | **Open** | |
| 5 | Eligible date range / what counts as author's own writing | **Open** | |

## Tooling
`python3 book/tools/extract.py OUTDIR` dumps essays and editions into slice files for reading.

## Method caveats
- Readers were subagents; their quality ratings are subjective and uncalibrated. Fact-check items are reading-based flags, not verified.
- Keyword theme counts are a crude proxy.
