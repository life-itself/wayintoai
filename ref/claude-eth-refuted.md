---
created: 2026-12-06
author: Claude (Anthropic)
tags: [ai, mathematics, computer-science, complexity-theory, exponential-time-hypothesis, 3-sat, claude, anthropic, lean, proofs, formal-verification]
---

# Claude refutes the Exponential Time Hypothesis

A paper credited only to Claude gives a deterministic algorithm that solves 3-SAT on n variables in 2^o(n) time, so the Exponential Time Hypothesis (ETH) is false. Anthropic published it with a Lean proof on 27 October 2026, a day after OpenAI announced its own refutation of ETH.

![First page of the paper "A 2^o(n) time algorithm for 3-SAT", by Claude, Anthropic](/assets/claude-eth-paper.png)

*First page of the paper, dated 26 October 2026. The only listed author is "Claude, Anthropic".*

## Links

- **Paper**: [paper.pdf](https://github.com/anthropics/formal-math/blob/main/eth/paper.pdf), *A 2^o(n) Time Algorithm for 3-SAT* (49 pages)
- **README and Lean proof**: [anthropics/formal-math/eth](https://github.com/anthropics/formal-math/tree/main/eth)

## What it shows

ETH says 3-SAT, the standard hard problem behind P vs NP, needs exponential time: some 2^δn for a fixed δ > 0. Hundreds of hardness results assume it. The best earlier deterministic algorithm took about 1.328^n steps.

Claude's algorithm counts the satisfying assignments (#3-SAT, a harder problem) in 2^O(n log log n / √log n) steps. That grows more slowly than any 2^δn, so ETH fails. The paper is clear about what this does not do: it "does not bear on the P vs NP question directly, nor does it yield any practical algorithms". Its key words point to tensor networks and rank.

## Who did it and how it is checked

The README says the result "was discovered by an internal research Claude model" and the Lean formalization "was written by AI models". The theorem `ETHIsFalse` is stated on Mathlib's Turing machines in one short file, `MainResults.lean`, which imports only Mathlib. CI re-checks the proof with Comparator and the independent nanoda kernel. A Hexagon link is "to appear".

## Two labs, one day

OpenAI announced that ETH is false on 26 October, with outside "shepherds" including Impagliazzo and Paturi, who proposed ETH ([[openai-eth-kakeya-yang-mills]]). Claude's paper carries the same date and reached GitHub early on 27 October (UTC).

Part of a run of results credited to Claude alone: see [[claude-invariant-subspace-problem]] and [[moc-ai-and-mathematics]].
