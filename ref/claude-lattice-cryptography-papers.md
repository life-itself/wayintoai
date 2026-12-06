---
created: 2026-12-06
author: Anthropic (results discovered by Claude)
tags: [ai, mathematics, cryptography, post-quantum, lattices, lwe, ml-kem, quantum-algorithms, claude, anthropic, lean, formal-verification]
---

# Claude's four lattice cryptography papers

On 30 November 2026 Anthropic published four papers on lattice problems, the maths under today's post-quantum cryptography, with a Lean proof of every main theorem. The results "were discovered by an internal research Claude model". The headline is quantum algorithms that break structured lattice problems in quasi-polynomial time, but only asymptotically: they are not practical against the deployed standards ML-KEM and ML-DSA.

![First page of paper 1, "Galactic quasi-polynomial quantum algorithms for integral and module lattices", Anthropic, November 2026](/assets/claude-lattices-paper1.png)

*First page of paper 1 (283 pages). Its last line: "not practical for the parameter sets of ML-KEM and ML-DSA".*

## Links

- **README, papers and Lean proof**: [anthropics/formal-math/lattices](https://github.com/anthropics/formal-math/tree/main/lattices)
- **Paper 1**: [Galactic quasi-polynomial quantum algorithms for integral and module lattices](https://github.com/anthropics/formal-math/blob/main/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf)

## The four papers

| # | Paper | Main statements |
|---|---|---|
| 1 | Galactic quasi-polynomial quantum algorithms for integral and module lattices | 81 |
| 2 | Approximate search SVP reduces to SIS and SIVP and, quantumly, to LWE and GapSVP | 24 |
| 3 | A converse of the dual attack, and a quantum equivalence of SIVP and LWE at small noise rates | 19 |
| 4 | Public-key encryption from GapSVP within Õ(n), classically | 8 |

*Source: [lattices README](https://github.com/anthropics/formal-math/tree/main/lattices). Lean also checks 190 further statements.*

## Why it matters

Post-quantum standards such as ML-KEM rest on the belief that module lattice problems stay hard even for quantum computers. Paper 1 gives quantum algorithms that, for module lattices of small rank, approximate shortest vectors and solve random search Module-LWE in quasi-polynomial time. It also recovers NTRU keys below a size bound. That is a big theoretical crack in a hardness assumption.

The papers call the algorithms "galactic": the running-time bounds only bite at sizes far beyond real use. They are "not practical for the parameter sets of ML-KEM and ML-DSA". Papers 2 to 4 point the other way: they tie lattice-based schemes more tightly to the worst-case hardness of standard lattice problems.

## Who did it and how it is checked

Paper 1 is credited to "Anthropic", not Claude by name; the README says the results came from an internal research Claude model and the formalization from AI models. Unusually, the cited results are formalized too, so the main theorems assume no published theorem. Algorithms are programs on a quantum machine model defined in about 1,000 lines of Lean. Comparator and the independent nanoda kernel re-check everything; the build takes over an hour on 12 cores.

Two days later the NSA told national security systems to move to post-quantum cryptography now, citing AI discoveries ([[nsa-post-quantum-advisory]]). It has not said which discovery prompted that, and the advisory backs ML-KEM, which these papers say they do not threaten in practice. See [[moc-ai-and-cryptography]] and [[moc-ai-and-mathematics]].
