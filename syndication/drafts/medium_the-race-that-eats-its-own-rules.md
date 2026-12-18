<!--
STATUS: DRAFT - NOT FOR PUBLICATION. Nothing here has been posted anywhere.
PLATFORM: Medium (discovery; ideally submitted to a relevant publication by the owner)
VARIATION: D - Medium-style opinion cut: new headline, claim-first, ~1,050 words from 3,064
SOURCE: https://tokenwisdom.org/posts/the-race-that-eats-its-own-rules  (published 2026-03-06, A Closer Look W10)
CANONICAL: if posted via Medium's "Import a story" tool it sets rel=canonical to the tokenwisdom.org URL
           automatically (per Medium help center, see PLATFORMS.md). This cut is shorter and re-headlined
           but the argument is the same, so keep the canonical link: do NOT also let it be indexed as original.

DEPARTURES FROM THE SOURCE (deliberate; owner must approve each)
  1. The source says every major company with LLM capability "in 2022 ... decided not to release it."
     That is broader than the sources support (to my recollection Meta publicly released and then pulled Galactica in
     Nov 2022, which I have NOT verified here). Draft says Google and others "held back", and Bard/ChatGPT
     sequence is kept. [OWNER: confirm or restore your original wording.]
  2. I DROPPED the source's final inference about a named individual ("If he bends that easily ... the inference about
     what happened to the safety evaluations is not paranoia"). It is speculation about a living person, not
     supported by the essay's own sources, and it is the weakest link in an otherwise structural argument.
  3. I DROPPED "signed agreements with the US government that sit in direct opposition to the mission" because the
     essay gives no source for it.
  Nothing was added that is not in the source.

OWNER TODO BEFORE USE
  [ ] Medium's AI-content policy bars primarily-AI-written text from the Partner Program paywall and asks for
      disclosure. This is an AI-assisted trim of your own writing; edit it into your voice, and treat disclosure as your call.
  [ ] Images: the source page has a few GIFs; none are used in this cut.
  [ ] "Pick a publication" decision (see PLAN.md open questions).

CLAIM CHECK (all from the source essay's "Key sources")
  - Bard demo error, ~$100B Alphabet market-cap loss (NPR/CNN, Feb 2023) ........ ok per source list
  - GPT-4 Technical Report quote about withheld details (arXiv:2303.08774) ........ quote reproduced as in source
  - Nov 2023 board removal and reinstatement; ~600 employees threatened to leave .... source notes figures vary
    (505 / ~600 / "nearly all of 770"); draft says "hundreds"
  - Franck Report, June 1945, seven-member committee; Soviet test four years later ... source; draft avoids naming a count
  - Hinton quote (MIT Tech Review, 2 May 2023) ......................................... source
-->

# The AI Race Isn't Run by Villains. That's the Problem.

*Better founders won't fix it. The structure produces the outcome, and we have run this experiment before.*

> "When you see something that is technically sweet, you go ahead and do it and you argue about what to do about it only after you have had your technical success." — attributed to J. Robert Oppenheimer

The comfortable story about the AI race goes like this: Google was slow and bureaucratic, and a scrappy upstart out-innovated it by moving fast.

The less flattering reading is that the organizations that held back had thought through what it means to ship a system that confabulates with total confidence. Google's whole business is a trust relationship built on retrieval. A system that invents citations in perfect prose is hostile to that trust, so they waited. OpenAI had no such relationship to protect. It had a funding model to justify and a competitive window that wouldn't stay open. So it moved, and once it did, race logic consumed everyone, including Google, which rushed Bard to market so visibly unready that an error in its own launch demo wiped roughly $100 billion off Alphabet's market value in a day.

That is not a story about innovation. It's a story about what happens to judgment when the race is real.

## "Hallucination" is a choice of word

The industry picked *hallucination*, a word that implies a mind briefly slipping its moorings. It points away from design and toward accident. It is exactly the word you'd choose if you needed a failure mode to sound like weather rather than a decision.

Mechanically, these models generate statistically probable text. A fabricated citation isn't a malfunction; it's the system doing what it was built to do. "Plausible" and "true" are different properties, and the architecture doesn't distinguish them. Mitigations such as retrieval and grounding produce real reductions in constrained domains. But reducing the rate costs money, adds latency, narrows apparent capability and slows deployment, and every one of those costs runs against the logic of the race.

## The idealism had a half-life

OpenAI was founded in 2015 as a nonprofit to ensure AGI benefits humanity, on the thesis that concentrated, secretive, commercially driven AI development was specifically dangerous. By 2019 it had a capped-profit subsidiary. By 2023 Microsoft was inside the structure. And the GPT-4 technical report said, in its own words, that it contained "no further details about the architecture (including model size), hardware, training compute, dataset construction, training method, or similar."

A company named OpenAI published a scientific paper designed to prevent science from being done on it. You cannot audit what you cannot see.

Then November 2023: the board removed Sam Altman over concerns about his candor with the board. Within days, under pressure from investors and employees whose equity depended on his leadership, he was back, and co-founder Ilya Sutskever, who had voted to remove him, reversed course. Sutskever later left to found Safe Superintelligence. Geoffrey Hinton left Google so he could speak freely: "As long as I'm paid by Google, I can't do that." Yoshua Bengio stayed in academia and spent his public platform warning about what he helped build.

When the architects of a technology dedicate their later careers to arguing it needs slowing down, that is data.

## We've run this experiment before

In June 1945, a committee of Manhattan Project scientists led by James Franck, including Glenn Seaborg, urged against using the bomb on a civilian target without a prior demonstration, because doing so would set off an arms race the US could not ultimately win. The recommendation was ignored. The Soviet Union tested its first device four years later.

The pattern is identical. A small group develops a capability that confers enormous power. It starts idealistic, careful, open. A competitive signal arrives and the idealism collapses, because race logic is totalizing: if you don't move, someone else does, and you lose both the power and any chance to shape how it's used. Safeguards bend to deployment speed. The people who understand the risks best adapt or leave.

It's worse this time because nothing physical constrains it. Nuclear weapons need fissile material and a footprint that satellites and spies can monitor. A competitive model needs compute, data and a download. The nonproliferation toolkit of controlling inputs, verifying inventories and signing treaties took thirty years to build and barely held, and the AI equivalent barely exists.

## The race selects against caution

The November 2023 episode is the cleanest illustration. Hundreds of millions in employee equity, a multi-billion-dollar partnership and a valuation that demanded momentum made one person's removal functionally catastrophic, independent of whether the board's concerns were valid. The pressure wasn't ideological; it was structural. People with the most to lose from a safety-first posture had accumulated enough leverage, through the ordinary mechanics of startup financing, to reverse a board decision in days.

That's a system behaving as designed. Valuations, investor commitments and equity become more powerful over time than anyone's stated principles. The safety-conscious either adapt to survive or leave. The ones who stay are described as "maturing"; the ones who leave as idealists who couldn't handle the real world. Both framings make the outcome look inevitable rather than chosen.

Which is why this can't be solved by finding better people. The Franck Report scientists were better informed and more concerned about the long term than the people who overruled them. It didn't matter. Better founders, better boards and better stated commitments will produce the same result inside the same structure, because the structure is what generates the result. The race is driving. The people are passengers who believe they're steering.

## What follows

Strip away the product announcements and the benchmark charts and what's left is race logic acting on rational actors inside a system with no institutions built to constrain it. The hallucination problem, the governance crisis and the idealism-to-revenue pipeline are all symptoms. The disease is the race.

You are not buying a product. You are buying the output of a race.

---

*Adapted from an essay in* A Closer Look *by Token Wisdom. The original, with sources, is at [tokenwisdom.org](https://tokenwisdom.org/posts/the-race-that-eats-its-own-rules).*

---

## Companion pieces (for this post only)

**Headline alternatives:** "You Are Not Buying a Product. You Are Buying the Output of a Race." / "Why Better AI Founders Won't Save Us" / "The Franck Report Was Right About the Race, Too"

**Subtitle/dek (Medium shows ~140 characters):** Better founders won't fix it. The structure produces the outcome, and we have run this experiment before.

**Suggested Medium tags (max 5):** Artificial Intelligence, AI Safety, Technology, OpenAI, History

**Publication fit (owner to check each publication's own submission rules before sending):** general tech/AI-opinion publications. I have not verified any publication's current guidelines.
