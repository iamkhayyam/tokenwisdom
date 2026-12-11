# TWP-01 (working ID): "The Double Collapse" - paper outline

**Status:** OUTLINE ONLY. Not a draft, not submitted, not numbered.
**Working ID note:** `TWP-01` is a *Token Wisdom paper pipeline* label made up for this plan. It is **not** a Constitutional Forcing Programme number. Per the `constitutional-forcing-programme` skill, programme numbers are assigned only when a paper is finalised for submission, the registry's next free number is p10, and the queue slots Q-A..Q-F are reserved for programme work. This paper is not a programme paper (no constitutional-forcing content), so it should not take a `p`-number or a Q-slot unless the owner decides it belongs to the programme. No registry file was edited.
**Source essay:** [The Double Collapse](https://tokenwisdom.org/posts/the-double-collapse) (A Closer Look W09, 2026-02-26, ~3,000 words, 7 sources in its own list)

## 1. Why this essay, and what it is (and is not)

It is the strongest paper candidate I read in full: a single argument stated explicitly ("Power concentrates when identification becomes cheap and resistance becomes costly"), built on two recent technical papers plus a historical pattern, with an honest limits section. It is a **conceptual / political-economy position paper**, not an empirical one. It makes no new measurements. That decides the venue (below) and the honesty of the abstract: it must say "we argue", never "we show".

## 2. Proposed title and abstract (draft, to be rewritten by the author)

**Title:** *The Double Collapse: Cheap Identification, Lost Leverage, and the Conditions of Collective Action*

**Abstract (about 150 words):** Recent work shows that language-model pipelines can link anonymous or pseudonymous text to authors at commodity cost. In parallel, advances in AI threaten the scarcity of human labour on which individual and collective bargaining power rest. We argue these are one development, not two. Anonymity has functioned as an operational precondition of collective action directed at concentrated power, and employment has functioned as a distribution of leverage as well as income. Historically, consolidations of economic power have required both the erosion of the economic basis of resistance and an increase in the capacity to identify and target resisters. We argue the present moment supplies both at unprecedented speed and without geographic exit, and that the switching costs are sharply asymmetric between individuals and deployers of identification tools. We identify what current legal and technical responses do not cover and outline research questions.

## 3. Claims the paper would make, with status

| # | Claim | Basis in essay | Status / what it needs |
|---|---|---|---|
| C1 | LLM pipelines deanonymize at commodity cost (a) peer-review authorship, (b) pseudonymous forum users | Zhang & Zhang (2026) DAS, arXiv:2601.12407: 44% recall@20 vs 0.13% baseline on 147,367 ICLR reviews, ~$1/query; Lermen et al. (2026), arXiv:2602.16800: 67% recall at 90% precision, $1-4/identity | **Must be re-read from the arXiv papers.** The essay's figures are unchecked by me. "338-fold" is the ratio 0.44/0.0013 ~ 338, consistent with the stated numbers, but the paper's own definition of recall@20 and baseline must be confirmed. |
| C2 | Anonymity is an operational precondition of collective action directed at concentrated power (organizing, whistleblowing, dissent) | Argument + NLRA 1935 as legal backstop | Conceptual. Needs labour-history and organizing-theory sources (below). |
| C3 | Employment distributes leverage, not only income; automation erodes the credibility of withdrawing labour | Argument; Autor polarization literature | Conceptual + literature. Essay itself says Autor's framework did not anticipate simultaneous routine and non-routine automation: needs recent task-based literature, and must engage *counter-evidence* that AI augments rather than replaces (a referee will ask). |
| C4 | Historically, consolidation required both (i) erosion of the economic basis of resistance and (ii) improved identification/monitoring of resisters (enclosure, factories, company towns, Pinkertons, parish records) | Essay asserts it as a pattern | **Weakest claim as written: asserted, not demonstrated.** Needs a small set of properly sourced historical cases and a stated selection rule so it is not cherry-picked. |
| C5 | Two differences make the present distinctive: speed, and absence of geographic escape | Argument | Needs support for "speed" (dates of capability inflection) and a precise sense of "no exit". |
| C6 | Genomic data adds a permanent, relative-mediated identification channel | Erlich et al. 2018, *Science* 362(6415) | Essay says ~3 million profiles could identify "a substantial fraction" of US people of European descent through third-degree relatives. **Check the paper's actual statement and wording before restating.** |
| C7 | Switching costs are maximally asymmetric: near-infinite for an individual regaining anonymity, near-zero for deployers | Adversarial stylometry (Brennan, Afroz & Greenstadt 2012) and cost figures from C1 | Reasonable; needs the stylometry claim ("partially obscure but cannot eliminate; obfuscation is itself detectable") checked against that paper. |
| C8 | Tax-base erosion is a *political*, not only fiscal, problem; "individual income + payroll taxes ~ 86% of federal revenue" | Essay figure | **Unsourced in the essay.** Needs a Treasury/CBO figure with year. |
| C9 | The same tools could enforce tax law, but the same pipes expose union organizing, donations, medical spending; the trade-off is undebated | Essay | Speculative; label as such or cut. |
| C10 | Existing frameworks (GDPR, CCPA, HIPAA) do not clearly cover LLM deanonymization of public unstructured text | Essay | Needs a legal-literature check; a lawyer should read it. |

## 4. Proposed structure (target 8,000-10,000 words, ~25-45 refs)

1. **Introduction**: the peer-review anecdote; the two 2026 results; thesis; contribution (a *unifying frame*, not new data).
2. **Technical background**: what DAS and the LLM re-identification pipeline do; costs; limits (what recall@20 means; adversarial settings; false positives). *Be conservative here: this is where a reviewer from ML will check you.*
3. **Anonymity as infrastructure of collective action**: organizing, whistleblowing, press, peer review; legal backstop (NLRA 1935).
4. **Employment as distributed leverage**: strikes and collective withdrawal; task-based automation literature; the AI-attacks-non-routine-work step.
5. **The pairing thesis**: the historical pattern (C4), with 3-5 well-sourced cases and a stated inclusion rule; counter-cases where one move alone sufficed or where the pairing failed.
6. **What is different now**: speed; no exit; genomic permanence (C5, C6).
7. **Asymmetry and political economy**: switching costs; why privacy is under-supplied (public-good argument, C7).
8. **Policy space and limits**: what regulation, technical countermeasures and labour interventions do and don't cover; the tax/transparency trade-off, if kept (C9).
9. **Objections**: (i) AI will create jobs/augment; (ii) deanonymization is limited to specific text types; (iii) the pairing is only correlation in history; (iv) anonymity was never that strong (it was "the high cost of being found", per the essay's own subtitle, which is actually a *strength*: it names the mechanism).
10. **Research agenda / falsifiable predictions** (this is what upgrades an essay into a paper): e.g., what would we observe in union-organizing or whistleblower attrition data if C2 is right? what in strike-credibility measures if C3 is right?

## 5. What it really takes

- **Method:** conceptual argument + comparative-historical cases + a small formal or illustrative cost model for C7 (optional but strengthens it). No new data required; a clearly labelled position paper.
- **Evidence work:** read every cited paper; replace essay paraphrases with exact figures; source C8; build the case set for C4. That is the bulk of the effort.
- **Counter-literature:** a section that engages the strongest opposing evidence on AI and labour, or referees will do it for the author.
- **Style:** the essay is polemical ("anonymity is gone"; "Not gradually. Now."). The paper must convert these to qualified, scoped claims (e.g. "at commodity cost, for some text types, with the recall reported").
- **Authorship/affiliation:** author's call. The essay biography gives an institute affiliation; the paper should use whatever the owner actually wants on a preprint. Not decided here.
- **AI-use disclosure:** if any drafting is machine-assisted, check the target venue's policy; arXiv and others have tightened rules in 2026 (see PAPERS.md).

## 6. Venue options (verified status in PAPERS.md)

| Option | Fit | Risk |
|---|---|---|
| **SSRN** (Law/Economics/Political-economy networks) | Best fit for an unaffiliated or cross-disciplinary position paper; fast, indexed | Not peer-reviewed; low prestige signal. I could not load SSRN's rules from this session (host blocked), so submission rules are **unverified**. |
| **arXiv cs.CY** (Computers and Society) | Right topic | Endorsement tightened in 2026; position papers in CS categories reportedly face stricter conditions (secondary source, see PAPERS.md). Needs verification before planning around it. |
| Workshop / journal on AI, labour or privacy policy | Where a peer-reviewed version should end up | Needs the literature and objections sections done properly first. |

## 7. Starting references (from the essay) and suggested reading

**From the essay's own list (still to be read and verified, not re-checked by me):**
- Lermen, Paleka, Swanson et al. (2026). *Large-scale online deanonymization with LLMs.* arXiv:2602.16800.
- Zhang & Zhang (2026). *De-Anonymization at Scale via Tournament-Style Attribution.* arXiv:2601.12407.
- Erlich et al. (2018). *Identity inference of genomic data using long-range familial searches.* Science 362(6415).
- Autor, D. (2003-2015). Labor-market polarization papers, AER / QJE (the essay lists no specific titles; pick them).
- Narayanan & Shmatikov (2008). *Robust de-anonymization of large sparse datasets.* IEEE S&P.
- Arrieta-Ibarra et al. (2018). *Should We Treat Data as Labor?* AEA Papers and Proceedings.
- Brennan, Afroz & Greenstadt (2012). *Adversarial stylometry.* ACM TISEC.

**Suggested starting points the author should find, read and confirm before citing (I have not opened these; they are names to look for, not verified entries):** Autor, Levy & Murnane (2003) on task content of technological change (QJE); Hirschman, *Exit, Voice, and Loyalty* (1970); Scott, *Seeing Like a State* (1998); NLRA/Wagner Act history; labour-history sources on company towns and the Pinkerton agency; law-review treatments of re-identification and anonymization.

## 8. Risks and things I could not supply

- Every number above comes from the essay and is unchecked. Do not quote the figures in any public summary until the source papers are read.
- C4 and C8 are the claims most likely to be challenged. C9 is speculation.
- "Anonymity is gone" is stronger than the evidence supports for all contexts; the paper must scope it.
- A lawyer should review C10 and any claim about GDPR/CCPA/HIPAA.
- Do not describe this as peer-reviewed or "research" in distribution copy until it is a paper. The essays are essays.

## 9. Format when/if the owner proceeds

The `latex-academic-publishing` skill can generate a `.tex` (arXiv-style article class). Not generated now: an outline does not need typesetting, and a placeholder `.tex` with unchecked numbers would just be a file that looks more finished than it is.
