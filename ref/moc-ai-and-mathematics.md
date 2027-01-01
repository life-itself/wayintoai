# MOC: AI and mathematics

Major discoveries and milestones where AI systems have contributed to — or independently produced — mathematical proofs, conjecture disproofs, and original research. For OpenAI's releases alone, with a timeline, see [[moc-openai-mathematics]].

![100 boxes, one per maths problem, sized by how many papers were written about it. 53 are solved, 52 of them with AI, including Riemann, cosmic censorship, Jacobian, abc and unique games](/assets/maths-top-100-by-size-2026-12-31.svg)

*The 100 open problems most written about at the start of 2026. Paper counts from zbMATH, by [Damon Binder](https://defensesindepth.bio/mathocalypse-tracker/). Not every proof has been checked by outsiders. [See all 100, with links to the proofs](/ref/maths-top-100).*

## 2026, month by month

![Running total of top-100 maths problems solved during 2026. None until late May, 3 by the end of August, 7 by the end of September, 29 by the end of October and 53 by 31 December. A dashed line shows the usual pace of one a year](/assets/maths-top-100-during-2026.svg)

*Dated by when a proof was made public. By the end of August it was 3. By the end of December it was 53. People had averaged about one a year since 1976.*

## 2025–2026: The acceleration

- **May 2026** — OpenAI's internal reasoning model disproves Erdős's unit-distance conjecture (planar unit distance problem). External mathematician Tim Gowers: "if a human had written the paper and submitted it to the Annals... I would have recommended acceptance without any hesitation. No previous AI-generated proof has come close to that." [[openai-unit-distance-problem-ai-proof]]
- **July 20, 2026** — Levent Alpöge proves the Jacobian conjecture is false (87 years open, since 1939). Terence Tao: not brute force, required genuine creative insight.
- **July 22, 2026** — Dmitry Rybin disproves Dinitz-Garg-Goemans conjecture (~30 years open) by literally asking ChatGPT for a counterexample and insisting it keep going.
- **July 23, 2026** — Jared Zoneraich proves Graffiti Conjectures 39 & 40 (40 years old); also refutes Brandt's Regular Supergraph Problem (~20 years).
- **July 23, 2026** — Shouqiao Wang solves 6 open Erdős problems in 5 days using GPT-5.6 Sol.
- **July 24, 2026** — Prabhanjan Ananth and Amit Sahai solve the unclonable encryption problem (6 years open, quantum cryptography) with GPT-5.6 Sol Ultra.
- **July 25, 2026** — Digvijay Bokey disproves Levit–Mandrescu conjecture (~20 years open).
- **July 26, 2026** — Three groups independently solve the same 26-year-old quantum information theory problem; two used GPT-5.6 Sol with basic prompts.
- **July 28, 2026** — Zhengqing proves a 22-year-old probability problem with GPT-5.6 Pro (37% chance bound on sums of independent random variables).
- **July 30, 2026** — Tencent's Hyra research agent solves a 57-year-old combinatorics problem (distinct sums vs. distinct differences); arXiv:2607.27199.
- **July 30, 2026** — Dominik Peters uses GPT-5.6 Sol Ultra to settle a 25-year-old voting theory question (combining 3 ranked choices is fundamentally hard).
- **July 31, 2026** — Philip Arathoon disproves the Maxwell conjecture (153 years open) via counterexample found by GPT-5.6 Sol.
- **August 1, 2026** — OpenAI's Astra model solves 10 major open problems in mathematics, quantum complexity, and theoretical computer science. Cost: <$2,000 at Sol API prices. Includes flagship problems of entire fields.
- **September 8, 2026** — OpenAI announces a Lean-formalized proof that the Navier–Stokes equations can blow up in finite time — resolving one of the seven Clay **Millennium Prize Problems** (~90 years open). Produced by ~10,000 concurrent agents in ~88 hours, using an *unreleased internal model training only since August 28* that OpenAI's own chart puts at 2–3× Astra's pass rate. Contested on priority/conduct grounds by an NYU/Anthropic team (Buckmaster & Alpöge); Terence Tao warns of "strip-mining" the field. [[openai-navier-stokes-millennium-proof]]

- **September 11, 2026** — 25 Fields Medallists (including Tao, Deligne, Hairer, Scholze, Smirnov, Viazovska, Zelmanov, and others) sign a declaration protesting the AI industry's rush to solve major mathematical problems as a benchmark. Argues the goals of AI companies and the mathematical community are "severely misaligned," warns of mass-producing "true/false" statements destroying the field's fertile ground, and calls out attribution/plagiarism issues from rushed AI-produced proofs. [[tao-fields-medalists-ai-mathematics-declaration]]
- **October 7, 2026** — OpenAI releases 719 manuscripts (372 result families) from its internal model on GitHub, ~42% Lean-formalized. Headline: the **quasi-Riemann hypothesis** (zeta zero-free for Re(s) > 7/8), plus BSD for Selmer corank ≤ 1 and the Hodge conjecture for CM abelian varieties. Alex Kontorovich: "If a human did this, it would be an instant Fields Medal." Three Hodge papers withdrawn the same day over a sign error. [[openai-math-results-release]]
- **October 26, 2026** — **OpenAI: ETH is false, Kakeya in all dimensions, Yang–Mills exists.** Three Lean-checked results from its internal models, handed to outside expert "shepherds". [[openai-eth-kakeya-yang-mills]]
- **October 27, 2026** — **Claude refutes the Exponential Time Hypothesis**, a day after OpenAI's own claim. A paper credited only to Claude gives a 2^o(n) algorithm for 3-SAT (in fact counting solutions), with a Lean proof; no practical speed-up. [[claude-eth-refuted]]
- **November 20, 2026** — **Riemann Hypothesis proved by Anthropic and Claude, certified in Lean.** Anthropic mathematician Levent Alpöge says he and Claude proved RH (and GRH) in about six weeks. Released as Lean only, with no paper. On 21 Nov the Lean FRO and Mathlib Initiative certified both statement and proof as correct. On 27 Nov Fields Medallist James Maynard said the proof contains "gems", including a simpler proof of the Weil conjectures. [[riemann-hypothesis-proved]]
- **November 20, 2026** — **Buckmaster and Alpöge claim Navier–Stokes blows up with no outside force**, using Claude: a stronger statement than OpenAI's September proof. A key numerical check stayed unpublished until 31 December, when they released the [program and 1.4 TB of data](https://github.com/tristanbuckmaster/navier-stokes). [Scientific American](https://www.scientificamerican.com/article/ai-just-solved-the-real-navier-stokes-problem/)
- **November 23, 2026** — **Claude proves VP ≠ VNP over every field**, the algebraic version of P ≠ NP: the permanent needs superpolynomial arithmetic circuits. Paper and Lean proof written by AI; Anthropic says no human mathematician has checked it. P vs NP stays open. OpenAI released its own VP ≠ VNP proof the same day, its second same-day match with Claude after ETH. [[claude-vp-vnp]]
- **November 24, 2026** — **Beyond maths: history.** Historian Mark Humphries says GPT-6.2 Astra identified the artist of an anonymous 1808 sketchbook and found a forgotten diary that confirmed it, and argues historians are now where mathematicians were a year ago. [[humphries-gpt-6-2-historical-discovery]] More cases in [[moc-ai-and-humanities]].
- **November 30, 2026** — **Four lattice cryptography papers from Claude.** Quasi-polynomial quantum algorithms for module lattice problems, including Module-LWE, plus reductions that strengthen lattice hardness. Every main theorem is in Lean. "Galactic": not practical against ML-KEM or ML-DSA. [[claude-lattice-cryptography-papers]]
- **December 2, 2026** — **Claude, alone, solves the invariant subspace problem on Hilbert space.** Anthropic publishes a paper and Lean proof of a bounded operator on ℓ² with no non-trivial closed invariant subspace, settling a famous open problem in functional analysis. The byline is just "Claude, Anthropic": an internal Claude model found the result and wrote the Lean proof, and Anthropic researchers checked it and helped with presentation. It follows other Claude-only results in the same repo: refuting the Exponential Time Hypothesis (Oct), VP ≠ VNP (Nov 23) and lattice cryptography (Nov 30). [[claude-invariant-subspace-problem]]
- **December 4, 2026** — **"Riemann felt like the herald."** Fields Medallist Jacob Tsimerman tells NPR's *Machine Gods* that OpenAI's October results left him with no career to go back to, and that the Riemann proof meant "if they can do this, anything is possible". [[jacob-tsimerman-riemann-herald]]
- **December 4, 2026** — **OpenAI disproves the smooth four-dimensional Poincaré conjecture.** Six papers give two independent constructions of "exotic" four-spheres (via Khovanov homology and via nonabelian monopoles), including infinitely many of them, with a Lean proof that one exists. Open since the 1970s; not itself a Millennium problem (Perelman's 3D case was). [[openai-smooth-4d-poincare-disproof]]
- **December 7, 2026** — **Alpöge and Claude claim abc, effective Mordell, Vojta and more.** In an X post, Anthropic's Levent Alpöge says he, an unnamed colleague and Claude obtained abc over number fields, effective Roth and Mordell, Vojta, effective Zilber–Pink and new proofs of ERH and Artin. Only Lean statements are out so far, no proofs. [[alpoge-claude-number-theory-claims]]
- **December 12, 2026** — **OpenAI proves Schanuel, abc and the Extended Riemann Hypothesis, with Lean.** Twelve papers from its internal model. ERH includes RH, so this is a second Lean proof of the Riemann Hypothesis, from a rival lab (not yet independently certified). A consequence of Schanuel: e and π are algebraically independent. abc comes with a computable constant for ordinary integers. It covers several problems Alpöge stated on 7 Dec, with proofs. [[openai-schanuel-abc-erh-12-dec]]
- **December 19, 2026** — **OpenAI proves the Birch and Swinnerton-Dyer rank conjecture**, a Millennium Prize problem: for every elliptic curve over ℚ, the rank equals the order of vanishing of its L-function. Lean-checked, with finiteness of Tate–Shafarevich groups and full BSD over function fields. The leading-coefficient formula over ℚ was left open in general. Andrew Sutherland (MIT) and Jack McCarthy have since checked the Lean code. [[openai-birch-swinnerton-dyer-rank-conjecture]]
- **December 25, 2026** — **OpenAI proves the full Birch and Swinnerton-Dyer conjecture.** Eight more papers, posted on 27 December, add the exact leading-coefficient formula, for every abelian variety over every number field. The main theorem is in Lean, and an independent check at MIT passed on 29 December. [[openai-birch-swinnerton-dyer-full-conjecture]]
- **December 29, 2026** — **An anonymous Lean proof of a large part of the Langlands program.** 18 million lines on GitHub claim reciprocity for GLₙ over number fields, the grand Riemann hypothesis and more, with no paper and no named author. Six of eight checks at MIT passed and none rejected it; whether the statements match the conjectures is not yet confirmed. [[anonymous-langlands-gln-lean-proof]]
- **December 31, 2026** — **OpenAI: cosmic censorship fails, and the grand Riemann hypothesis holds.** 57 papers from its internal model. Einstein's equations allow a singularity with no black hole around it; a new "arithmetic tensor curve" gives the grand Riemann hypothesis and Langlands for GLₙ; Navier–Stokes blows up without a force; the plane needs seven colours. Main results are in Lean, with no outside check found yet. [[openai-cosmic-censorship-grand-riemann-31-dec]]

## Context

These are not AI "solving math" in the sense of finding entirely new branches or conjectures — but they are AI systems conducting original research across entire fields, producing proofs that mathematicians describe with Fields-medal-level framing. The 10 Astra proofs alone would, if produced by a single human, be considered "an entire generation's worth of research across several fields compressed into a single person's output."

## See also

- [[moc-ai-and-physics]] — AI's results in physics
- [[moc-openai-mathematics]] — OpenAI's releases in order, with a timeline
- [[moc-ai-and-humanities]] — the same pattern reaching history and literature
- [[ai-is-rewriting-mathematics]] — Nofil's Substack timeline and commentary
- [[openai-unit-distance-problem-ai-proof]] — May 2026 Erdős unit-distance disproof
- [[openai-navier-stokes-millennium-proof]] — Sep 2026 Navier–Stokes Millennium Problem claim + priority controversy
- [[tao-fields-medalists-ai-mathematics-declaration]] — Sep 11, 2026: 25 Fields Medallists declare "severe misalignment" of AI in mathematics
- [[openai-math-results-release]] — Oct 7, 2026: 719 AI-produced manuscripts incl. quasi-Riemann hypothesis
- [[riemann-hypothesis-proved]] — Nov 20, 2026: Anthropic and Claude claim RH/GRH, Lean-only
- [[claude-invariant-subspace-problem]] — Dec 2, 2026: Claude alone settles the invariant subspace problem on ℓ², with Lean proof
- [[claude-eth-refuted]] — Oct 27, 2026: Claude refutes the Exponential Time Hypothesis
- [[claude-vp-vnp]] — Nov 23, 2026: Claude proves VP ≠ VNP over every field
- [[claude-lattice-cryptography-papers]] — Nov 30, 2026: four Claude lattice cryptography papers, Lean-checked
- [[openai-smooth-4d-poincare-disproof]] — Dec 4, 2026: OpenAI disproves the smooth 4D Poincaré conjecture, with Lean proof
- [[alpoge-claude-number-theory-claims]] — Dec 7, 2026: Alpöge and Claude claim abc, effective Mordell, Vojta (statements only so far)
- [[openai-schanuel-abc-erh-12-dec]] — Dec 12, 2026: OpenAI proves Schanuel, abc and ERH (so RH again), with Lean
- [[jacob-tsimerman-riemann-herald]] — Dec 4, 2026: Fields Medallist Jacob Tsimerman: "Riemann felt like the herald" of an unrecognizable world
- [[proofatlas]] — LLM-ranked top 500 open maths problems, with status notes on AI resolution claims
- [[agent-psychosis]] — the psychological dimension of human-AI interaction in expert domains
