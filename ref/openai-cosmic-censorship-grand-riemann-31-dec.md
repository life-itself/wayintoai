---
created: 2027-01-01
original_date: 2026-12-31
author: OpenAI
tags: [ai, mathematics, physics, openai, proofs, lean, formal-verification, general-relativity, cosmic-censorship, black-holes, langlands-program, riemann-hypothesis, navier-stokes, n-body-problem, hadwiger-nelson, major-news]
newsletter: weekly
featured: true
---

# OpenAI's New Year's Eve maths drop: naked singularities, the grand Riemann hypothesis and a stronger Navier–Stokes

On 31 December 2026 OpenAI added 57 papers, 25,576 pages in all, to its [maths repo](https://github.com/openai/math). They come from an unnamed internal model. The most startling says Einstein's equations allow a singularity with no black hole around it, and that the same starting point can then lead to infinitely many futures.

![First page of OpenAI's paper "Failure of weak and strong cosmic censorship in vacuum", dated 30 December 2026](/assets/openai-cosmic-censorship-paper.png)

*First page of the lead gravity paper (732 pages). The byline is just "OpenAI".*

> **Rufus's note (2027-01-01):**
> Another massive maths release from OpenAI.

## How big is each result?

| Result | What it says | How big, if it holds |
|---|---|---|
| **Cosmic censorship fails** | Gravity alone can make a singularity that isn't hidden in a black hole, and the future after it isn't fixed | Overturns two central conjectures about Einstein's theory, both tracing back to Roger Penrose |
| **The arithmetic tensor curve** | The grand Riemann hypothesis, plus the Langlands correspondence for GLₙ over number fields | The biggest for mathematics, though an anonymous proof covering much of it came out [two days earlier](/ref/anonymous-langlands-gln-lean-proof) |
| **Navier–Stokes blows up by itself** | A smooth fluid can break down in finite time with no outside force, and nudging the start doesn't prevent it | Stronger than OpenAI's [September proof](/ref/openai-navier-stokes-millennium-proof), which needed a force. Buckmaster and Alpöge claimed the unforced case in November |
| **Newtonian explosions** | Six bodies under ordinary gravity can fly off to infinity in finite time, and not just by freak accident. For random starts, no program can work out the odds to any accuracy you ask for | Disproves a conjecture of Barry Simon's for six or more bodies, proves it for five or fewer, and ties gravity to the limits of computing |
| **The plane needs seven colours** | Colour every point so that no two points one unit apart match: you need exactly seven | Ends the Hadwiger–Nelson problem, a famous puzzle from 1950 |

*The rankings are ours. OpenAI says [Lean](https://github.com/openai/math/tree/main/lean), a proof checker, confirms main results from all five. We found no outside check as of 1 January.*

Two terms to know. The Riemann hypothesis is about how the primes are spread out, and the grand version covers a vast family of similar functions. The Langlands program links number theory to highly symmetric functions, so a proof on one side becomes a tool on the other.

## Links

- **Release notes**: [history.md, 31 December 2026](https://github.com/openai/math/blob/main/history.md#december-31-2026)
- **Announcement**: [Dan Roberts (OpenAI) on X](https://x.com/danintheory/status/2138766014485864878): "We made a singular update to our math repo."
- **Cosmic censorship**: [lead paper](https://github.com/openai/math/blob/main/preprints/Vacuum-gravitational-collapse-I-Failure-of-weak-and-strong-cosmic-censorship-in-vacuum-December-30-2026/paper.pdf), [all six](https://github.com/openai/math/blob/main/CONTENTS.md#family-390), [what Lean covers](https://github.com/openai/math/blob/main/lean/docs/390.md)
- **Arithmetic tensor curve**: [36-page guide](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/guide/guide.pdf), [all 39 papers](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/guide/README.md), [what Lean covers](https://github.com/openai/math/blob/main/lean/docs/389.md)
- **Navier–Stokes**: [five papers](https://github.com/openai/math/blob/main/CONTENTS.md#family-388), [what Lean covers](https://github.com/openai/math/blob/main/lean/docs/388.md)
- **Newtonian explosions**: [five papers](https://github.com/openai/math/blob/main/CONTENTS.md#family-391), [what Lean covers](https://github.com/openai/math/blob/main/lean/docs/391.md)
- **Seven colours**: [two papers](https://github.com/openai/math/blob/main/CONTENTS.md#family-158), dated 9 December and added without a mention in the release notes
- **The Hawking bet**: [OfficeChai](https://officechai.com/ai/an-openai-model-may-have-settled-a-30-year-old-bet-between-stephen-hawking-john-preskill-and-kip-thorne/), 1 January

## Cosmic censorship: what it means

A singularity is a place where the curvature of space and time grows without limit and general relativity stops working. In 1969 Penrose suggested nature always hides them inside black holes. That is **weak** cosmic censorship. The **strong** version says the present fixes the future. Both are now stated for typical starting conditions, so a freak exception doesn't count.

OpenAI's paper claims both fail together:

- **No matter is needed.** Gravitational waves focus on a point in empty space. They can start from a past that is perfectly flat.
- **Nothing hides it.** No black hole forms, and light from regions of unlimited curvature escapes in every direction.
- **The future splits.** Almost every falling observer passes smoothly beyond the region the starting conditions determine. Infinitely many continuations fit Einstein's equations equally well.
- **It isn't a knife-edge.** It happens for an "open set" of starting conditions: a whole neighbourhood, not a single point. A small enough nudge doesn't remove it. The best-known earlier example, from 1990s computer simulations, needed exact tuning.

### Hawking's bet

Stephen Hawking bet against naked singularities twice, with John Preskill and Kip Thorne. He conceded the first in 1997 on a technicality, because the counterexample needed perfect tuning. The second bet, made the same year, closed that loophole: the singularity has to survive small changes to the start. That is what this paper claims.

Preskill wrote on 1 January that, "if correct", the result "seems to settle in our favor" the 1997 bet. He added that he was "not completely sure".

## Is this the same Langlands proof as the anonymous one?

Separate release, heavily overlapping results. Two days earlier an unnamed account posted [18 million lines of Lean](/ref/anonymous-langlands-gln-lean-proof) proving much the same core.

| | Anonymous, 29 December | OpenAI, 31 December |
|---|---|---|
| **Shared claims** | Langlands reciprocity for GLₙ over number fields, grand Riemann, Ramanujan, strong Artin, Hasse–Weil | The same |
| **Also claims** | Its Lean file states Grothendieck's section conjecture and the Grothendieck–Katz p-curvature conjecture as theorems | The Bloch–Kato conjecture on orders of vanishing, and results for a wider range of groups than GLₙ (the anonymous proof covers some) |
| **Papers** | None | 39, running to 19,125 pages |
| **Lean** | Everything | Main results from 11 of the 39 papers |
| **Outside check** | 6 of 8 checks passed at MIT, 2 gave no verdict | None found yet |

*Sources: OpenAI's [release notes](https://github.com/openai/math/blob/main/history.md#december-31-2026) and [Lean notes](https://github.com/openai/math/blob/main/lean/docs/389.md); the [anonymous repo](https://github.com/constantterm/gln); [Andrew Sutherland's audit](https://math.mit.edu/~drew/gln/).*

OpenAI's notes say some of its results "have also been established elsewhere" and that it makes "no priority claim" for those. They don't name the anonymous proof. What OpenAI adds is an explanation: one geometric object, the "arithmetic tensor curve", from which the results follow. It grew out of the tensor methods in its [12 December proofs](/ref/openai-schanuel-abc-erh-12-dec).

Neither is the whole Langlands program. Both centre on GLₙ, the general linear groups.

If both hold, much the same theorems have been proved twice within days. That has [become a pattern](/ref/moc-openai-mathematics).

## The race on Navier–Stokes

Tristan Buckmaster (NYU) and Levent Alpöge (Anthropic), using Claude, [claimed an unforced blow-up](https://www.scientificamerican.com/article/ai-just-solved-the-real-navier-stokes-problem/) on 20 November. A key numerical check was missing. On 31 December they [published](https://github.com/tristanbuckmaster/navier-stokes) a new version of the paper, the checking program and 1.4 TB of data. Their repo was last updated at 22:02 UTC. OpenAI's papers went live at 22:34.

The two differ. Buckmaster and Alpöge's numerical check sits outside their Lean proof. OpenAI says its Lean proof covers the unforced blow-up, and also shows that it survives small changes to the starting flow.

## Caveats

- **It is a day old.** Nobody outside OpenAI seems to have confirmed any of it. Even a clean Lean check leaves experts to confirm that the formal statements say what the famous names suggest.
- **Lean covers part of it.** Most of the 39 tensor-curve papers are not in Lean.
- **"Open set" has a technical meaning.** It depends on how you measure closeness between starting conditions. Experts may argue over whether this is what Penrose or Hawking had in mind. The paper itself says it does not settle one stricter version of weak censorship, due to Demetrios Christodoulou.
- **It is maths, not astronomy.** The result concerns Einstein's classical equations. It doesn't say such collapses happen in nature, and it leaves out quantum effects.
- **OpenAI calls these "raw research data"**, not polished papers. It withdrew three from its [October release](/ref/openai-math-results-release).

## See also

- [[moc-ai-and-physics]]: what AI has found in physics, including an October claim about censorship near black holes
- [[moc-openai-mathematics]]: every OpenAI maths release, with a timeline
- [[moc-ai-and-mathematics]]: the wider record, across all labs
- [[anonymous-langlands-gln-lean-proof]]
- [[openai-navier-stokes-millennium-proof]]
- [[openai-schanuel-abc-erh-12-dec]]
