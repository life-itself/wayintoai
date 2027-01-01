---
created: 2027-01-01
tags: [moc, openai, mathematics, proofs, lean, timeline]
---

# MOC: OpenAI's maths results

In May 2026 an OpenAI model settled one famous open problem. By New Year's Eve its maths repo held 821 papers, claiming results from the Riemann hypothesis to the failure of cosmic censorship. This page lists the releases in order. For every lab, see [[moc-ai-and-mathematics]].

![Timeline to scale, May to December 2026. Releases are months apart until September. December alone has six: the 4D Poincaré conjecture, extended Riemann with abc and Schanuel, Beal, the two Birch and Swinnerton-Dyer releases, and cosmic censorship with the grand Riemann hypothesis](/assets/openai-maths-timeline-2026-12.svg)

*Drawn to scale. Blue marks the five we think matter most.*

## The releases

| Date (2026) | What OpenAI claimed | Entry |
|---|---|---|
| **20 May** | Erdős's unit-distance conjecture is false. The first famous open problem solved by AI alone, OpenAI says | [[openai-unit-distance-problem-ai-proof]] |
| **1 Aug** | Ten open problems in maths and computer science, from the Astra model | [[ai-is-rewriting-mathematics]] |
| **8 Sep** | **Navier–Stokes can blow up** when an outside force is allowed: a Millennium Prize problem. Credit disputed | [[openai-navier-stokes-millennium-proof]] |
| **7 Oct** | **719 papers at once**, led by the quasi-Riemann hypothesis. Three Hodge papers withdrawn the same day | [[openai-math-results-release]] |
| **26 Oct** | The Exponential Time Hypothesis is false (some hard problems are easier than believed); the Kakeya conjecture, in geometry, holds in all dimensions; Yang–Mills theory, from physics, exists rigorously | [[openai-eth-kakeya-yang-mills]] |
| **23–24 Nov** | VP ≠ VNP, an algebraic cousin of P ≠ NP; a faster way to multiply large matrices, in theory; Smale's ninth problem, on linear programming | [Release notes](https://github.com/openai/math/blob/main/history.md#november-24-2026); see also [[claude-vp-vnp]] |
| **4 Dec** | The smooth Poincaré conjecture is false in four dimensions | [[openai-smooth-4d-poincare-disproof]] |
| **12 Dec** | **The extended Riemann hypothesis, abc and Schanuel** | [[openai-schanuel-abc-erh-12-dec]] |
| **14 Dec** | Beal's conjecture, with a new proof of Fermat's Last Theorem | [Release notes](https://github.com/openai/math/blob/main/history.md#december-14-2026) |
| **19 Dec** | **Birch and Swinnerton-Dyer, the rank part**: a Millennium Prize problem | [[openai-birch-swinnerton-dyer-rank-conjecture]] |
| **25 Dec** | Birch and Swinnerton-Dyer in full, for every abelian variety over every number field | [[openai-birch-swinnerton-dyer-full-conjecture]] |
| **31 Dec** | **Cosmic censorship fails; the grand Riemann hypothesis and Langlands for GLₙ**; unforced Navier–Stokes; the plane needs seven colours | [[openai-cosmic-censorship-grand-riemann-31-dec]] |

*Dates are OpenAI's own. The 25 December papers were posted on 27 December. Since October everything has gone into [github.com/openai/math](https://github.com/openai/math).*

## What to notice

- **The releases speed up.** Four by early October, six in December alone.
- **One thread runs through several.** Tensor methods made for computer science in November led to Riemann and abc on 12 December, Beal on 14 December and the arithmetic tensor curve on 31 December.
- **Rivals keep landing on the same results.** It happened with Navier–Stokes, the [Exponential Time Hypothesis](/ref/claude-eth-refuted), [VP ≠ VNP](/ref/claude-vp-vnp), [Riemann](/ref/riemann-hypothesis-proved) and [Langlands for GLₙ](/ref/anonymous-langlands-gln-lean-proof).
- **Nobody is named.** The byline is "OpenAI" and the model is unnamed.

## How much has been checked?

OpenAI's README says about 42% of its headline results are in Lean, a proof checker. That figure dates from October, when there were 719 papers. Outside checks are rarer. Andrew Sutherland at MIT has passed the Lean proofs for both Birch and Swinnerton-Dyer releases ([rank](https://math.mit.edu/~drew/openai-bsd/), [full](https://math.mit.edu/~drew/full-bsd), which needed two patches from OpenAI). We found none yet for 31 December.

A Lean pass shows the proof follows. Experts still have to confirm that the formal statement matches the famous conjecture.

## Related

- [[moc-ai-and-physics]]: the physics results, from all labs
- [[moc-ai-and-mathematics]]: all labs
- [[riemann-hypothesis-proved]]: Anthropic's Riemann proof
- [[tao-fields-medalists-ai-mathematics-declaration]]: 25 Fields Medallists object
- [[openai-research-acceleration-view-inside]]: OpenAI on how AI speeds up its own research
