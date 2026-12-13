---
created: 2026-12-09
original_date: 2026-12-04
author: OpenAI
tags: [ai, mathematics, openai, proofs, lean, formal-verification, topology, four-manifolds, poincare-conjecture, exotic-spheres, khovanov-homology]
newsletter: weekly
featured: true
newsletter_sent: 2026-12-09
newsletter_url: https://wayintoai.com/weekly/2026-w50
---

# OpenAI disproves the smooth four-dimensional Poincaré conjecture

On 4 December 2026 OpenAI released six papers from its internal model showing that the smooth Poincaré conjecture is false in dimension four: there are "exotic" four-spheres, shaped like the ordinary sphere but not smoothly the same. A Lean proof of the core claim came with them.

![First page of "Exotic four-spheres detected by Khovanov homology", credited to OpenAI](/assets/openai-exotic-four-spheres-paper.png)

*First page of the lead paper (177 pages). The byline is just "OpenAI".*

> **Rufus's note (2026-12-07):**
> Important: OpenAI's (dis)proof of the Poincaré conjecture in 4D.

## Links

- **Lead paper**: [Exotic four-spheres detected by Khovanov homology](https://github.com/openai/math/blob/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/paper.pdf) ([README](https://github.com/openai/math/tree/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026))
- **Family 381** in the manuscript map: [Exotic four-spheres and the smooth Poincaré conjecture](https://github.com/openai/math/blob/main/CONTENTS.md#family-381)
- **Lean scope note**: [lean/docs/381.md](https://github.com/openai/math/blob/main/lean/docs/381.md)
- **Release notes**: [history.md](https://github.com/openai/math/blob/main/history.md), 4 December 2026 entry
- **X trending story**: https://x.com/i/trending/2129037700250382575

## What it claims

The Poincaré conjecture says that anything shaped like a sphere, in the loose sense of topology, is a sphere. Perelman proved the three-dimensional case in 2003, which was the Clay Millennium Prize problem. Freedman settled the topological four-dimensional case in 1982. What stayed open was the *smooth* version in dimension four: is every smooth four-manifold that is topologically a four-sphere also smoothly the standard one?

OpenAI says no. It builds smooth homotopy four-spheres that cannot be smoothly identified with the standard four-sphere, and goes further: there are infinitely many of them. The smooth 4D case is not itself a Millennium problem, but it is one of the central open questions of geometric topology.

## The six papers

The papers give two independent routes to the same answer, one through Khovanov homology and one through counting nonabelian monopoles.

| Paper | What it shows |
|---|---|
| [Exotic four-spheres detected by Khovanov homology](https://github.com/openai/math/blob/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/paper.pdf) | Exotic four-spheres whose every handle decomposition needs one- and three-handles |
| [Gluing, sweep operators and skein width in dimension four](https://github.com/openai/math/blob/main/preprints/Gluing-sweep-operators-and-skein-width-in-dimension-four-December-4-2026/paper.pdf) | The gluing theory the lead paper relies on |
| [A smoothly knotted two-sphere with infinite cyclic knot group](https://github.com/openai/math/blob/main/preprints/A-smoothly-knotted-two-sphere-with-infinite-cyclic-knot-group-December-4-2026/paper.pdf) | Disproves the smooth unknotting conjecture for two-knots |
| [Polynomial monopole degrees and infinitely many exotic four-spheres](https://github.com/openai/math/blob/main/preprints/Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026/paper.pdf) | Infinitely many distinct smoothings of the four-sphere |
| [The exact Yamabe invariant of an exotic four-sphere](https://github.com/openai/math/blob/main/preprints/The-exact-Yamabe-invariant-of-an-exotic-four-sphere-December-4-2026/paper.pdf) | An exotic sphere told apart from the standard one by a curvature invariant |
| [The connected-sum monoid of smooth homotopy four-spheres](https://github.com/openai/math/blob/main/preprints/The-connected-sum-monoid-of-smooth-homotopy-four-spheres-December-4-2026/paper.pdf) | The exotic spheres do not reduce to finitely many building blocks |

*Source: [openai/math CONTENTS.md, family 381](https://github.com/openai/math/blob/main/CONTENTS.md#family-381).*

## Checking it

- **Lean.** The formal proof shows "a smooth four-manifold exists which is homeomorphic but not diffeomorphic to the standard four-sphere". It follows a different route from the papers, using a monopole count directly ([scope note](https://github.com/openai/math/blob/main/lean/docs/381.md)).
- **Not yet reviewed.** OpenAI calls its manuscripts "raw research data". Outside topologists have not yet published a verdict.

## Context

This is the latest in a run of famous problems claimed by AI from the two leading labs in under three months: Navier–Stokes in September, the quasi-Riemann hypothesis in October, the Riemann Hypothesis and VP ≠ VNP in November, and the invariant subspace problem two days earlier. See [[moc-ai-and-mathematics]] and [[openai-math-results-release]].
