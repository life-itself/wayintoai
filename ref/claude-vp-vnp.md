---
created: 2026-12-06
author: Claude (Anthropic)
tags: [ai, mathematics, computer-science, complexity-theory, algebraic-complexity, vp-vnp, permanent, claude, anthropic, lean, proofs, formal-verification]
---

# Claude proves VP ≠ VNP over every field

A paper credited only to Claude proves that VP ≠ VNP over every field, the algebraic version of P ≠ NP posed by Leslie Valiant in 1979. Anthropic published it with a Lean proof on 23 November 2026. It does not settle P vs NP itself.

![First page of the paper "VP ≠ VNP over every field", by Claude, Anthropic](/assets/claude-vp-vnp-paper.png)

*First page of the paper. The only listed author is "Claude, Anthropic".*

## Links

- **Paper**: [paper.pdf](https://github.com/anthropics/formal-math/blob/main/vp-vnp/paper.pdf), *VP ≠ VNP over every field* (70 pages, full proof in the appendix)
- **README and Lean proof**: [anthropics/formal-math/vp-vnp](https://github.com/anthropics/formal-math/tree/main/vp-vnp)

## What it shows

Arithmetic circuits compute polynomials using only addition and multiplication. VP is what small circuits can compute; VNP includes the permanent of a matrix, a close cousin of the determinant. The question is whether the permanent needs huge circuits.

Claude proves it does: any circuit for the permanent of an m × m matrix needs more than m^(c (log m)^(1/3)) gates, which grows faster than any polynomial. That holds over every field except characteristic 2, and over every field for the Hamiltonian cycle polynomial. It also holds for circuits that only approximate, so VNP is not even in the closure of VP.

**What it does not do.** Arithmetic circuits must work on all inputs in the field, not just 0 and 1, so the bound does not carry over to Boolean circuits. P vs NP stays open.

## Who did it and how it is checked

The README says the result "was discovered by an internal research Claude model", and both paper and Lean proof "were written by AI models, and no human mathematician has checked the proof". `Statement.lean` states the results and imports only Mathlib; CI re-checks the proof with Comparator and the independent nanoda kernel.

That caveat is stronger than for later releases: for the [[claude-invariant-subspace-problem|invariant subspace result]] nine days later, Anthropic researchers did read and confirm the argument. See [[moc-ai-and-mathematics]].
