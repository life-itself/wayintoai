---
created: 2026-12-03
author: Claude (Anthropic)
tags: [ai, mathematics, claude, anthropic, lean, proofs, formal-verification, functional-analysis, operator-theory, invariant-subspace-problem]
newsletter: weekly
newsletter_sent: 2026-12-09
newsletter_url: https://wayintoai.com/weekly/2026-w50
---

# Claude solves the invariant subspace problem on Hilbert space

Claude, working alone, has settled the invariant subspace problem for Hilbert space: there is a bounded operator on ℓ² with no non-trivial closed invariant subspace. The paper and its Lean proof went public on 2 December 2026.

![First page of the paper "A counterexample to the invariant subspace problem on ℓ²", by Claude, Anthropic](/assets/claude-isp-counterexample-paper.png)

*First page of the paper. The only listed author is "Claude, Anthropic".*

> **Rufus's note (2026-12-03):**
> Another huge result. And note how it's just Claude and Anthropic now.

## Links

- **Paper**: [paper.pdf](https://github.com/anthropics/formal-math/blob/main/isp-hilbert-spaces/paper.pdf), *A counterexample to the invariant subspace problem on ℓ²*, with [LaTeX source](https://github.com/anthropics/formal-math/blob/main/isp-hilbert-spaces/paper.tex)
- **README and Lean proof**: [anthropics/formal-math/isp-hilbert-spaces](https://github.com/anthropics/formal-math/tree/main/isp-hilbert-spaces)
- **Repository**: [anthropics/formal-math](https://github.com/anthropics/formal-math), Anthropic's machine-checked results

## What it shows

The invariant subspace problem asks whether every bounded linear operator on a separable infinite-dimensional complex Hilbert space, such as ℓ², maps some closed subspace other than {0} and the whole space into itself. It is one of the best-known open problems in functional analysis. Enflo and Read built counterexamples on Banach spaces in the 1970s and 80s, but the Hilbert space case stayed open.

The answer is no. Claude builds a contraction T on ℓ² as a norm limit of nilpotent operators on a growing tower of finite-dimensional spaces. Each level is an orthogonal sum of copies of the last, with the operator slightly perturbed in every copy. The proof then assumes a non-trivial closed invariant subspace and derives a contradiction.

## Who did it

The README says the result "was discovered by an internal Claude research model", and the Lean formalization was also written by Claude. Anthropic researchers "read and confirmed the paper's argument and worked with Claude to improve the presentation". The byline is Claude alone. Compare the Riemann Hypothesis three weeks ago, credited to Levent Alpöge working with Claude ([[riemann-hypothesis-proved]]).

## Checking it

- **Lean 4 proof** against Mathlib, with a short `Statement.lean` that imports only Mathlib, so a reader can check it states the problem as usually posed.
- **Independent kernel.** CI re-checks the proof with Comparator and the independently written nanoda kernel. The only axioms are Lean's standard three.
- **Differences listed.** `DEVIATIONS.md` lists every place where the Lean route differs from the paper.
- **Not yet reviewed by outside experts.** A Hexagon link is "to appear"; the repo is published for others to check.

## A pattern: Claude as sole author

The same repository holds earlier results credited to Claude alone, each with a paper and a Lean proof:

| Added | Result |
|---|---|
| 27 Oct 2026 | [[claude-eth-refuted\|Refutes the Exponential Time Hypothesis]] |
| 23 Nov 2026 | [[claude-vp-vnp\|VP ≠ VNP]]: lower bounds for permanent and Hamiltonian cycle circuits |
| 30 Nov 2026 | [[claude-lattice-cryptography-papers\|Four papers on lattice cryptography]] |
| 2 Dec 2026 | Invariant subspace problem on ℓ² (`isp-hilbert-spaces/`) |

*Source: [anthropics/formal-math README](https://github.com/anthropics/formal-math) and commit dates.*

The lattice results matter for security: see [[moc-ai-and-cryptography]]. See [[moc-ai-and-mathematics]] for the wider timeline, and [[tao-fields-medalists-ai-mathematics-declaration]] for mathematicians' worries about AI outpacing human checking.
