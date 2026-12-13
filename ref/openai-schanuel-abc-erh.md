---
created: 2026-12-13
original_date: 2026-12-12
author: OpenAI
tags: [ai, mathematics, openai, proofs, lean, formal-verification, riemann-hypothesis, abc-conjecture, schanuel-conjecture, transcendence, number-theory, vojta, zilber-pink]
newsletter: weekly
featured: true
---

# OpenAI proves Schanuel, abc and the Extended Riemann Hypothesis, with Lean

On 12 December 2026 OpenAI added twelve manuscripts from its internal model to its [maths repo](https://github.com/openai/math). They claim three of the biggest open problems in number theory: **Schanuel's conjecture** (one consequence: e and π are algebraically independent), the **abc conjecture** (with a computable constant for ordinary integers), and the **Extended Riemann Hypothesis**, which includes the ordinary Riemann Hypothesis. OpenAI says Lean proves the core claims.

If that holds up, the Riemann Hypothesis has two separate machine-checked proofs from two rival labs: Anthropic's via Levent Alpöge and Claude on 20 November ([[riemann-hypothesis-proved]]), already certified by the Lean FRO, and now OpenAI's, not yet independently checked.

> **Rufus's note (2026-12-13):**
> Massive maths drop from OpenAI. They have also independently proved ERH, with a formal proof that Alpöge had not released. This implies RH.

## Links

- **Release notes**: [history.md, 12 December 2026](https://github.com/openai/math/blob/main/history.md#december-12-2026)
- **Manuscript map**: [family 382](https://github.com/openai/math/blob/main/CONTENTS.md#family-382) (transcendence), [family 383](https://github.com/openai/math/blob/main/CONTENTS.md#family-383) (Diophantine), [family 384](https://github.com/openai/math/blob/main/CONTENTS.md#family-384) (ERH)
- **Lean scope notes**: [382](https://github.com/openai/math/blob/main/lean/docs/382.md), [383](https://github.com/openai/math/blob/main/lean/docs/383.md), [384](https://github.com/openai/math/blob/main/lean/docs/384.md)
- **Key papers**: [Schanuel's conjecture](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/paper.pdf), [The abc conjecture](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf), [The extended Riemann hypothesis for Dedekind zeta functions](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf)
- **Announcement on X**: [Dan Roberts (OpenAI)](https://x.com/danintheory/status/2131803672946630736), 12 Dec 2026: "We made a transcendent update to our math repo." About 2 million views in a day.

## What it claims

| Family | Headline | In Lean? |
|---|---|---|
| 384 | **Extended Riemann Hypothesis**: for every number field, all nontrivial zeros of its Dedekind zeta function lie on Re(s) = 1/2. The rationals give the **Riemann Hypothesis**. Also GRH for primitive Dirichlet characters, the same for finite-order Hecke L-functions, and for Artin L-functions all zeros and poles in the strip on the line | Yes, all of these |
| 382 | **Schanuel's conjecture**, over ℂ and its p-adic analogue for every prime. A consequence: **e and π are algebraically independent**: e + π and eπ are transcendental | Yes |
| 382 | **π, ζ(3), ζ(5), … are algebraically independent**, so every odd zeta value is transcendental. Before, only ζ(3) was known to be irrational (Apéry, 1978), plus partial results such as infinitely many odd values being irrational. Also Zagier's dimension formula for multiple zeta values | Yes |
| 382 | The **four exponentials conjecture**; **Leopoldt's conjecture** (open since 1962) and Gross–Kuz'min for every number field and prime | Yes |
| 382 | **Tarski's question**: the theory of the real numbers with exponentiation is decidable, i.e. an algorithm can settle any yes/no question in it | No (paper only) |
| 382 | The **Mumford–Tate conjecture** for abelian varieties | No (paper only) |
| 383 | **abc over every number field**. For ordinary integers the constant is computable: for coprime a + b = c and rational ε > 0, the best K in c ≤ K·rad(abc)^(1+ε) can be computed (rad = product of the distinct primes dividing abc) | Yes |
| 383 | An effective **truncated Vojta** inequality for points of bounded degree (a form of Vojta's conjecture, not all of it), **Lang's** geometric conjecture and **strong Bombieri–Lang** | Yes |
| 383 | **Uniform Mordell**: on a curve of genus ≥ 2, the number of rational points is bounded by the genus and the number field alone | No (paper only) |
| 383 | **Effective Zilber–Pink** for mixed Shimura varieties: computable degree bounds and an algorithm listing the optimal subvarieties | Yes |

*Source: [CONTENTS.md](https://github.com/openai/math/blob/main/CONTENTS.md#family-382) and the Lean scope notes. "In Lean" means OpenAI says Lean proves the statement in its Comparator challenge files.*

## Where it came from

The transcendence results grew out of OpenAI's 24 November drop, which developed a "Euclidean geometry of tensors" to attack the complexity of algorithms: it claimed the matrix multiplication exponent is 9/4, among other results. OpenAI says that theory "developed into a theory of arithmetic tensor geometry that turned out to be useful for studying transcendence". A tool built for computer science ended up cracking classical number theory.

## The race with Anthropic

The release has a pointed note. On 7 December Alpöge announced that he, an unnamed colleague and Claude had obtained abc, Vojta, effective Zilber–Pink and "a new proof of ERH", but released only Lean statements, with no proofs ([[alpoge-claude-number-theory-claims]]). OpenAI's papers are dated 11 December, four days later, and cover several of the same problems (abc, Vojta, Zilber–Pink, ERH, though not effective Roth, effective Mordell or absolute shtuki):

> N.B. on December 7, 2026, Levent Alpöge announced that he and a colleague had used Claude to obtain results on several of the problems treated here … We wanted to share our own approach, especially the remarkable connection it reveals between number theory and the Euclidean geometry of tensors.

So as of 12 December, OpenAI has published papers and Lean proofs for results that Anthropic's side has only stated. OpenAI does not say how its ERH proof works or whether it differs from Alpöge's route. It is the third time the two labs have landed on the same result within days, after ETH ([[claude-eth-refuted]]) and VP ≠ VNP ([[claude-vp-vnp]]).

## Why it matters

- **A second proof of the Riemann Hypothesis.** Alpöge's Lean proof was certified in November. Now a different model at a rival lab has its own, with a paper alongside it. Once checked, it adds confidence, and gives mathematicians a second shot at the human-readable account that is still missing.
- **Transcendence was one of the field's most stubborn corners.** That e + π is transcendental is one of the best-known "obvious but unprovable" facts in mathematics. Schanuel's conjecture, from the 1960s, settles that and a huge range of similar questions about e, π and logarithms at once.
- **abc, with a twist.** Mochizuki's 2012 claim of abc is still not accepted by most experts. This one is in Lean, and for ordinary integers effective: it gives a way to compute the bound, so in principle some Diophantine questions become calculations.
- **Famous conjectures are falling in weeks.** Since 7 October the two labs have claimed quasi-RH, RH, GRH and now ERH, abc, a form of Vojta and Schanuel, though only some are independently verified, and big problems like BSD in general, twin primes and Goldbach remain open. See [[moc-ai-and-mathematics]].

## Caveats

- **Not everything is in Lean.** The Lean notes say the Comparator statements do not cover Tarski decidability, Mumford–Tate, the general tensor bounds or the genus-uniform Mordell bound. Those rest on the papers alone.
- **No outside verdict yet.** A day after release there is no independent certification, unlike the Lean FRO's sign-off on Alpöge's RH proof within a day.
- **OpenAI has retracted before.** It withdrew three Hodge manuscripts on the day of its October release ([[openai-math-results-release]]).
- **Statements do the work.** A Lean proof is only as good as its statement. The ERH statement checks the zeros of the analytic continuation in the open strip; experts will want to confirm it matches the standard conjecture, as happened for Alpöge's RH.

## See also

- [[moc-ai-and-mathematics]]
- [[riemann-hypothesis-proved]]: Alpöge and Claude, 20 Nov 2026, the first Lean proof of RH
- [[alpoge-claude-number-theory-claims]]: Alpöge's 7 Dec statements on the same problems
- [[openai-smooth-4d-poincare-disproof]]: OpenAI's previous drop, 4 Dec 2026
- [[openai-math-results-release]]: the October release, incl. quasi-RH
