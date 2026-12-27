---
created: 2026-12-21
original_date: 2026-12-19
author: OpenAI
tags: [ai, mathematics, openai, proofs, lean, formal-verification, millennium-prize-problem, birch-swinnerton-dyer, elliptic-curves, tate-shafarevich, tate-conjecture, number-theory]
newsletter: weekly
featured: true
newsletter_sent: 2026-12-22
newsletter_url: https://wayintoai.com/weekly/2026-w52
---

# OpenAI proves the Birch and Swinnerton-Dyer rank conjecture, a Millennium Prize problem

On 19 December 2026 OpenAI added four manuscripts from its internal model to its [maths repo](https://github.com/openai/math). They prove the rank part of the **Birch and Swinnerton-Dyer (BSD) conjecture**, one of the seven Clay Millennium Prize problems. For every elliptic curve over the rationals, the rank of its group of rational points equals the order of vanishing of its L-function at s = 1. OpenAI says this "resolves the Birch and Swinnerton-Dyer conjecture in its Millennium Prize formulation". Lean checks the core claim.

This adds to OpenAI's earlier claims on other Millennium problems: Navier–Stokes blow-up (September, [[openai-navier-stokes-millennium-proof]]), Yang–Mills existence without the mass gap (October, [[openai-eth-kakeya-yang-mills]]), and the Riemann Hypothesis via the Extended Riemann Hypothesis (12 December, [[openai-schanuel-abc-erh-12-dec]]). Anthropic's Levent Alpöge and Claude proved RH and GRH first ([[riemann-hypothesis-proved]]).

**Update, 27 December 2026:** OpenAI has now published proofs of the full conjecture, including the exact formula this release left open. See [[openai-birch-swinnerton-dyer-full-conjecture]].

> **Rufus's note (2026-12-21):**
> Birch and Swinnerton-Dyer is done. That's another Millennium problem proved. OpenAI have now proved three of them, and they also proved the generalized Riemann hypothesis, as did Anthropic.

## Links

- **Release notes**: [history.md, 19 December 2026](https://github.com/openai/math/blob/main/history.md#december-19-2026)
- **Manuscript map**: [family 386](https://github.com/openai/math/blob/main/CONTENTS.md#family-386)
- **Lean scope note**: [lean/docs/386.md](https://github.com/openai/math/blob/main/lean/docs/386.md); target statement [BSD.lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/BSD.lean)
- **Main paper**: [On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over ℚ](https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf) (896 pages)
- **Companion papers**: [Finiteness of Tate–Shafarevich groups of abelian varieties over number fields](https://github.com/openai/math/blob/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/paper.pdf), [The Riemann hypothesis for elliptic curves over ℚ and their symmetric powers](https://github.com/openai/math/blob/main/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/paper.pdf), [The Tate conjecture for divisors in positive characteristic](https://github.com/openai/math/blob/main/preprints/The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026/paper.pdf)
- **Announcement on X**: [Dan Roberts (OpenAI)](https://x.com/danintheory/status/2134458685774876774), calling it a "millennial update" to the repo
- **Clay problem statement**: [Birch and Swinnerton-Dyer conjecture (Wiles)](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf)
- **Coverage**: [The Next Web](https://thenextweb.com/news/openai-birch-swinnerton-dyer-rank-conjecture-proof) (20 Dec), [i10x: "still unchecked"](https://i10x.ai/news/openai-birch-swinnerton-dyer-rank-conjecture-proof-lean-unchecked) (20 Dec)

## What it claims

| Paper | Headline | In Lean? |
|---|---|---|
| Main | **BSD rank conjecture**: for every elliptic curve E over ℚ, rank E(ℚ) = order of vanishing of L(E, s) at s = 1 | Yes |
| Companion | **Tate–Shafarevich groups are finite** for every abelian variety over a number field (another part of BSD, long open) | Yes |
| Companion | **Riemann hypothesis for elliptic curves**: every zero of the completed L-function lies on the critical line, also for all symmetric powers | Elliptic curves yes (used in the rank proof); symmetric powers paper only |
| Companion | **Tate conjecture for divisors** in positive characteristic, giving **full BSD**, leading coefficient included, for all abelian varieties over global function fields | Function-field BSD yes; Tate for surfaces (dimension ≤ 2) only, the general case paper only |

*Source: OpenAI, [lean/docs/386.md](https://github.com/openai/math/blob/main/lean/docs/386.md).*

## Why it matters

An elliptic curve is an equation like y² = x³ + ax + b. Its rational solutions form a group, and the **rank** measures how many independent solutions generate infinitely many. There is no known general way to compute it. Birch and Swinnerton-Dyer conjectured in the 1960s, from early computer experiments, that the rank can be read off an analytic object: the L-function built from counting solutions modulo each prime. Before now it was proved only for analytic rank 0 or 1 (Gross–Zagier and Kolyvagin, 1980s), and OpenAI's October release extended the full formula to curves of low Selmer corank ([[openai-math-results-release]]).

## Caveats

- **Not the full conjecture.** (The [25 December release](/ref/openai-birch-swinnerton-dyer-full-conjecture) claims the rest.) OpenAI's release notes say "the rank result over ℚ leaves the leading coefficient undetermined in general". The full BSD formula also predicts the leading coefficient of the L-function. Clay's statement centres on the rank equality, which is why OpenAI calls the Millennium formulation resolved.
- **The Lean code is checked; the papers are not.** *(Updated 27 December.)* On 20 December MIT's Andrew Sutherland reported that [all 48 of his checks passed](https://math.mit.edu/~drew/openai-bsd/), and [Jack McCarthy's separate build](https://jackmccarthy.org/bsd-check) compiled without errors. We have found no expert review of the written papers.
- **Scale.** The four papers run to about 2,570 pages, and the Lean code is millions of lines. No human can read all of it soon. The Lean check of the stated theorem is what makes it credible.
- **Clay prize.** Clay requires publication and two years of acceptance. Clay president Martin Bridson is reported as saying the rules "were drawn up in a pre-AI era", so it is unclear whether an AI proof is eligible.

## See also

- [[openai-schanuel-abc-erh-12-dec]]: the previous week's drop (ERH, abc, Schanuel)
- [[openai-math-results-release]]: October BSD formula for low Selmer corank
- [[moc-ai-and-mathematics]]
