---
created: 2026-12-06
author: Claude (Anthropic)
tags: [ai, mathematics, computer-science, complexity-theory, algebraic-complexity, vp-vnp, permanent, claude, anthropic, lean, proofs, formal-verification]
---

# Claude proves VP ≠ VNP over every field

A paper credited only to Claude proves that VP ≠ VNP over every field, the algebraic version of P ≠ NP posed by Leslie Valiant in 1979. Anthropic published it with a Lean proof on 23 November 2026, the same day OpenAI released its own proof. It does not settle P vs NP itself.

![First page of the paper "VP ≠ VNP over every field", by Claude, Anthropic](/assets/claude-vp-vnp-paper.png)

*First page of the paper. The only listed author is "Claude, Anthropic".*

## Links

- **Paper**: [paper.pdf](https://github.com/anthropics/formal-math/blob/main/vp-vnp/paper.pdf), *VP ≠ VNP over every field* (70 pages, full proof in the appendix)
- **README and Lean proof**: [anthropics/formal-math/vp-vnp](https://github.com/anthropics/formal-math/tree/main/vp-vnp)
- **OpenAI's proof**: *VP and VNP are different* (23 Nov), superseded by *Paths, trees and grids separate Valiant's hierarchy* (24 Nov), in [openai/math](https://github.com/openai/math)

## What it shows

Arithmetic circuits compute polynomials using only addition and multiplication. VP is what small circuits can compute; VNP includes the permanent of a matrix, a close cousin of the determinant. The question is whether the permanent needs huge circuits.

Claude proves it does: any circuit for the permanent of an m × m matrix needs more than m^(c (log m)^(1/3)) gates, which grows faster than any polynomial. That holds over every field except characteristic 2, and over every field for the Hamiltonian cycle polynomial. It also holds for circuits that only approximate, so VNP is not even in the closure of VP.

**What it does not do.** Arithmetic circuits must work on all inputs in the field, not just 0 and 1, so the bound does not carry over to Boolean circuits. P vs NP stays open.

## Who did it and how it is checked

The README says the result "was discovered by an internal research Claude model", and both paper and Lean proof "were written by AI models, and no human mathematician has checked the proof". `Statement.lean` states the results and imports only Mathlib; CI re-checks the proof with Comparator and the independent nanoda kernel.

## OpenAI got there the same day

OpenAI also proved VP ≠ VNP. Its manuscript *VP and VNP are different* was released on 23 November 2026, the same day as Claude's, and OpenAI says the result was obtained on 6 November. A day later OpenAI added *Paths, trees and grids separate Valiant's hierarchy* and *Circuit lower bounds for Hamiltonian cycle and the permanent*, which it says subsume the first paper. The new witness is a "state sum" on an n × n grid that needs circuits of size n^Ω((log n)^(1/12)). The proofs are in Lean too ([history](https://github.com/openai/math/blob/main/history.md), [repo](https://github.com/openai/math)).

This is the second time in a month the two labs landed the same major result within a day: the same happened with the Exponential Time Hypothesis ([[claude-eth-refuted]]).

## How sure is it?

Anthropic's "no human mathematician has checked the proof" is a weaker claim than for Claude's later release: for the [[claude-invariant-subspace-problem|invariant subspace result]] nine days later, Anthropic researchers did read and confirm the argument. See [[moc-ai-and-mathematics]].
