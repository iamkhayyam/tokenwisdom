# Research papers from the essays: assessment

## Short answer

**Roughly 1 in 12, not 1 in 2.** Of 145 eligible essays, about **15-18** have enough sourcing and a self-contained thesis to be *worth scoping* as a paper, and only a handful are close. A realistic target is **2-3 position papers in the first six months** and **6-10 over eighteen months**, if the owner treats each as a real writing project. "About every other essay" (~85) would mean papers that are essays with a reference list added; they would not survive moderation or peer review, and would damage the credibility of the better ones.

How I counted (script: `audit.py`, rule of thumb, not a verdict):

| Filter (public, not `#unlisted`, ≥700 words) | Essays |
|---|---|
| ≥ 2,500 words **and** ≥ 5 distinct external links | 39 |
| ≥ 2,500 words and ≥ 10 external links | 18 |
| Heuristic "paper potential" score ≥ 60 / 100 | 15 |
| Essays with ≤ 1 external link | 34 (opinion/narrative; not paper material) |

The score rewards citations phrases, link density, formal vocabulary (model, mechanism, framework), numbers and structure. It cannot judge whether the argument is *true* or *new*. Treat it as a way to avoid reading 145 essays, not as a ranking of quality.

## What "paper" would really mean here

An essay becomes a paper when it gains things the essay form is allowed to skip:

1. **A scoped claim.** "AI killed anonymity" → "at commodity cost, LLM pipelines re-identify X% of Y text types".
2. **Primary sources, read.** Essays cite papers by paraphrase; a paper must quote what each source *actually* shows. Every figure gets re-checked.
3. **Related work.** What do labour economists, privacy researchers or STS scholars already say, and where does this differ?
4. **A method or argument structure.** For position papers: premises, objections, replies, and falsifiable predictions. For empirical: data, method, limits. None of the shortlisted essays currently has new data.
5. **Length and form.** ~6,000-10,000 words, 25-45 references, abstract, LaTeX or journal template.
6. **Counter-evidence and limits.** The essays often *state* limits (Double Collapse and Data/Oil both do); most do not engage the strongest opposing literature.

Effort estimate per paper (my guess, not measured): 30-60 hours of the author's time with research assistance, mostly in reading sources and building related work. Machine drafting is the cheap part and the risky part: fabricated citations are the failure mode to guard against, so any reference must be opened and read by a human.

## Where they could go (verification status)

| Venue | What I found | Status |
|---|---|---|
| **arXiv** | Endorsement was tightened in 2026: from 2026-01-21 an institutional email alone no longer qualifies a new author; newcomers need prior authorship in the area or a personal endorsement; extended to all sections (arXiv blog summary) **[T]**. A secondary source says CS position papers and surveys now require documented prior peer review; the arXiv blog post on this was not read **[?]**. arXiv also does not take very short works **[T]**. | Check `info.arxiv.org/help/endorsement.html` and the CS moderation post before planning; I could not open them. |
| **SSRN** | Typical home for law/economics/political-economy working papers; fits "Double Collapse" better than arXiv. | **Unverified**: host not reachable this session. |
| **Peer-reviewed** | Workshop or journal on AI & labour, privacy or institutional design. | Outline's later phase. |
| **Zenodo / institutional repository** | A DOI-minting preprint without moderation hurdles. | Not researched; mention for the owner to evaluate. |

Do not describe any of these as "research" or "peer reviewed" in syndicated copy until they are. The essays remain essays.

## Shortlist: paper candidates (triage only; the first three I read in full, the rest from headings/excerpts)

| ID | Essay | Why it could be a paper | What's missing / risk |
|---|---|---|---|
| **TWP-01** | [The Double Collapse](https://tokenwisdom.org/posts/the-double-collapse) | Explicit thesis; two named 2026 arXiv sources; limits section | See `papers/TWP-01_double-collapse_outline.md`. Numbers unverified; C4 and C8 weak. |
| TWP-02 | The Cost of Being Right | Strong mechanism claim ("wrong beliefs persist in proportion to the non-epistemic functions they serve"), 23 links, five cases | Needs a *case selection rule* and testable form. Many 2026 facts unverified. Two cases (GLP-1, psychiatry) carry medical-claims risk. |
| TWP-03 | Data Is Not the New Oil | Clean conceptual-analysis structure (four axes), real papers (Jakesch CHI '23; Kleinberg-Raghavan PNAS '21) | Conceptual analysis of a metaphor; the best fit is a short essay-paper or a workshop. Claim 3 is explicitly unsettled. |
| TWP-04 | The Race That Eats Its Own Rules | Race-dynamics + Franck Report analogy | Arms-race literature already exists in depth (model-of-competition, safety-washing); would need to position against it. The named-individual inferences must be cut. |
| TWP-05 | Human-in-the-Room / Compliance Is an Evidence Problem | "Liability absorption layer" and "evidence problem" are paper-shaped concepts | Compliance essay discloses the author's commercial stake: needs a conflict-of-interest statement. Human-in-the-Room not read in full. |
| TWP-06 | The 10% Delusion | Critique of how "Attention Is All You Need" was read; 6,186 words | **Highest-risk factual claims** about a specific paper and its authors; every sentence must be checked against the original. Not read in full. |
| -- | Threading a Very Fine Needle (score 90.8) | Many numbers | **Do not advance until verified.** Internal date inconsistency (event given as 9 Feb 2025 in an essay published 12 Feb 2026), a name spelled two ways, and a causal leap ("that's the poison spreading") that the cited study does not obviously support. See PLAN.md §6. |

## Programme-adjacent essays: route to the programme, don't pipeline them

These essays contain Khayyam's Triangle / ternary / constitutional-sieve material (matches counted by script): [`when-twos-company-threes-a-revolution`](https://tokenwisdom.org/posts/when-twos-company-threes-a-revolution) (21), [`the-cow-came-last`](https://tokenwisdom.org/posts/the-cow-came-last) (32), `the-proentropic-weed-manifesto` (6), `no-heir-no-lesson` (5), `the-wrong-name-on-the-door` (3, attribution / Pascal's triangle), `the-proof-was-never-the-point` (math/AI verification), plus several weekly editions in Oct-Nov 2025 and Mar-Apr 2026.

- The `constitutional-forcing-programme` registry has **nine papers (p01-p09) and an explicit companion-essay system** (Essay 01..09); the next free number is **p10**; queue slots Q-A to Q-F are empty-but-reserved. I did not read the paper PDFs or the programme repo (not in this session's scope).
- **Therefore:** do not assign a `p`-number, do not add a queue row, and do not cite any programme paper from these drafts. Whether any of these essays is a companion essay to an existing paper (or the seed of a future one) is a decision for the owner, using the registry's own promotion rules (title + abstract + complete draft first; number assigned when finalised).
- Mathematical claims in those essays are outside what I can verify. They should be checked by the owner against the actual papers, not against each other.
- Do not syndicate them under "research" framing until the owner confirms how the Token Wisdom essays and the programme papers relate publicly (see open questions).

## Claims I flagged as needing sources I cannot supply

- All 2026 events cited in "The Cost of Being Right" (APA DSM announcement, Dietary Guidelines of 2026-01-07, eNeuro/Nature/AAAI items).
- Every number in "The Double Collapse" (DAS recall figures, 67%/90%, $1-4, ~86% of federal revenue, Erlich genomic claim).
- The 2022 "everyone held back" claim in "The Race That Eats Its Own Rules" and the 600-employee figure (the essay itself notes sources differ).
- "Threading a Very Fine Needle": the date and name inconsistency; the claimed trend; "800 million weekly users".
- "The 10% Delusion": any statement about what a specific paper's authors meant.
- Health claims in "The Speed Trap" (ADHD, "faster, not disordered"): not a paper candidate and a medical-claims risk even as syndicated copy.
