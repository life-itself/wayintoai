---
created: 2026-12-27
original_date: 2026-12-25
author: OpenAI
tags: [ai, mathematics, openai, proofs, lean, formal-verification, birch-swinnerton-dyer, elliptic-curves, abelian-varieties, l-functions, number-theory]
newsletter: weekly
featured: true
newsletter_sent: 2026-12-31
newsletter_url: https://wayintoai.com/weekly/2026-w53
---

# OpenAI proves the full Birch and Swinnerton-Dyer conjecture, six days after the rank part

OpenAI has published eight more papers from its internal model, dated 25 December 2026 and posted on 27 December. They claim the whole of the **Birch and Swinnerton-Dyer (BSD) conjecture**, including the exact formula that its [19 December release](/ref/openai-birch-swinnerton-dyer-rank-conjecture) left open. The result covers every abelian variety over every number field, far beyond the elliptic curves over the rationals that the Millennium Prize asks about.

![OpenAI's release notes for 25 December 2026, announcing the full Birch and Swinnerton-Dyer result](https://screenshotit.app/https://github.com/openai/math/blob/main/history.md)

The main theorem comes with a Lean proof, which a computer can check. **Update (29 Dec 2026):** Andrew Sutherland of MIT has [checked it independently](https://math.mit.edu/~drew/full-bsd), and all 88 checks passed.

> **Rufus's note (2026-12-27):**
> Another massive maths result. It extends the 19 December one: we now have a full proof of Birch and Swinnerton-Dyer.

## Links

- **Release notes**: [history.md, 25 December 2026](https://github.com/openai/math/blob/main/history.md#december-25-2026)
- **Announcement on X**: [Dan Roberts (OpenAI)](https://x.com/danintheory/status/2137083755848438014), 27 December: "We made a (belated) merry update to our math repo."
- **Main paper**: [The Birch and Swinnerton-Dyer conjecture for abelian varieties over number fields](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/paper.pdf) (99 pages, resting on six of the others)
- **Elliptic curves over ℚ**: [The strong Birch and Swinnerton-Dyer conjecture for elliptic curves over ℚ](https://github.com/openai/math/blob/main/preprints/The-strong-Birch-and-Swinnerton-Dyer-conjecture-for-elliptic-curves-over-Q-December-25-2026/paper.pdf) (192 pages)
- **All eight papers**: [family 387](https://github.com/openai/math/blob/main/CONTENTS.md#family-387)
- **What Lean covers**: [lean/docs/387.md](https://github.com/openai/math/blob/main/lean/docs/387.md); main statement in [NumberFieldBSD.lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/NumberFieldBSD.lean)
- **Coverage**: [OfficeChai](https://officechai.com/ai/openai-now-claims-the-full-birch-and-swinnerton-dyer-conjecture-days-after-claiming-the-1-million-rank-version/) (27 December), with a plain summary of each paper

## What is new since 19 December

BSD makes two predictions about an elliptic curve, an equation like y² + y = x³ + x² − 2x. Both concern its L-function, which is built by counting the equation's solutions modulo each prime.

1. **The rank.** How fast the L-function vanishes at s = 1 tells you how many independent rational solutions of infinite order there are. This is the prize version.
2. **The leading coefficient.** The number in front is given exactly by a formula built from the curve's arithmetic.

For the curve above, the rank is 2, so near s = 1 the L-function behaves like 0.7593 × (s − 1)². The formula gives that number as the period (4.9804) times the regulator (0.15246), with every other factor equal to 1.

| | 19 December | 25 December |
|---|---|---|
| **Rank** | Elliptic curves over ℚ | Every abelian variety over every number field |
| **Exact formula** | Left open in general over ℚ; proved over function fields | Every abelian variety over every number field |
| **In Lean?** | Yes | Yes, both rows |
| **Outside check of the Lean?** | Yes, [Andrew Sutherland (MIT)](https://math.mit.edu/~drew/openai-bsd/) and [Jack McCarthy](https://jackmccarthy.org/bsd-check) | Yes, [Sutherland](https://math.mit.edu/~drew/full-bsd), 29 December |

*Sources: OpenAI's Lean notes for families [386](https://github.com/openai/math/blob/main/lean/docs/386.md) and [387](https://github.com/openai/math/blob/main/lean/docs/387.md), and the two checkers' pages.*

Abelian varieties are the higher-dimensional relatives of elliptic curves. Number fields are the rationals extended by roots of equations, such as √2.

## How it works, briefly

The papers build a new theory, "synthetic arithmetic cohomology", in which the quantities in the formula become a single volume. For elliptic curves over ℚ, each curve is compared with two twisted versions of itself, of rank 0 and rank 1. For abelian varieties, the volume gives the size of the coefficient, and a separate argument about cancellation between primes shows it is positive.

## Why it matters

This ranks with the Riemann hypothesis among the great problems of number theory. Both are on the Clay list of seven. Riemann is about how the primes are spread out. BSD is about when a cubic equation in two unknowns has infinitely many solutions in fractions, part of one of the oldest questions in mathematics. If the proofs hold up:

- **It gives a way to find the solutions.** There was no method guaranteed to find every rational point on an elliptic curve. Andrew Wiles's [official statement of the problem](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf) says a proof of the stronger form, the one claimed here, "would give an effective means" of doing so.
- **A thousand-year-old puzzle is settled.** Which whole numbers are the area of a right-angled triangle whose sides are all whole numbers or fractions? The question goes back to Arab manuscripts of the 10th century. In 1983 Jerrold Tunnell found a simple counting test for it, but one direction of it relied on BSD. The rank part from 19 December is enough for this.
- **It is the whole conjecture.** The prize asks only for the rank statement over ℚ. This adds the exact formula, in every dimension and over every number field.
- **The gap closed in six days.** OpenAI's 19 December notes said the leading coefficient was undetermined in general.
- **More came with it.** Lean also covers the Sato–Tate law for abelian varieties over number fields, which describes how solution counts vary from prime to prime.

## Caveats

- **The checks needed a fix.** For 9 of the 11 statements checked, including the main one, Sutherland had to apply two patches from OpenAI's authors, because Lean ran out of memory on the published version. And even a clean Lean check leaves people to confirm that the formal statement says what the conjecture says.
- **No human review that we could find.** The eight papers run to 2,478 pages, on top of about 2,570 on 19 December.
- **Twisted versions are only partly done.** For a refinement that uses extra symmetries (Artin twists), the papers claim the order of vanishing and the size of the leading coefficient. They leave its phase, its direction as a complex number, open in general. Lean covers only the order.
- **One correction already.** OpenAI fixed a sentence in a proof in the 19 December paper on Tate–Shafarevich groups, which the new work uses. It says the theorem is unchanged.
- **The prize is a separate matter.** Clay requires publication and at least two years of acceptance.

## See also

- [[openai-birch-swinnerton-dyer-rank-conjecture]]: the 19 December release, with more background
- [[openai-schanuel-abc-erh-12-dec]]: the 12 December release (Extended Riemann Hypothesis, abc, Schanuel)
- [[riemann-hypothesis-proved]]: how the Lean community checked the Riemann proof
- [[moc-ai-and-mathematics]]
