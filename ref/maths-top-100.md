---
created: 2027-01-01
tags: [ai, mathematics, ai-discovery, open-problems, data, timeline]
title: "The 100 most-studied open maths problems: 53 solved in 2026"
---

# The 100 most-studied open maths problems: 53 solved in 2026

On 1 January 2026 these were the 100 open problems mathematicians wrote about most. By 31 December, 53 had a claimed solution, 52 of them found with AI. On average those 53 had been open for 60 years.

![Ten by ten grid, one square per problem, most studied first. 53 are filled in: 52 orange, solved with AI, and one black, solved by people alone. 47 are still open. Three of the five Millennium Prize problems in the list are solved](/assets/maths-top-100-solved-2026-12-31.svg)

*Thick outline: a Millennium Prize problem. Riemann (1), Birch and Swinnerton-Dyer (5) and Navier–Stokes (16) have claimed solutions; P versus NP (3) and Hodge (13) are open.*

## Sized by how much was written about them

The problems aren't equal. About 2,500 papers name the Riemann hypothesis; the smallest here have under a hundred. The 53 that were solved account for 58% of all the papers.

![100 boxes, one per problem, sized by number of papers. The solved ones, in orange, include Riemann, cosmic censorship, Jacobian, abc and unique games](/assets/maths-top-100-by-size-2026-12-31.svg)

## The speed-up during 2026

![Running total of top-100 maths problems solved during 2026. None until late May, 3 by the end of August, 7 by the end of September, 29 by the end of October and 53 by 31 December. A dashed line shows the usual pace of one a year](/assets/maths-top-100-during-2026.svg)

*Dated by when a proof was made public. Labs release results in batches, so the big steps are release days.*

## As many in one year as in the 50 before it

Take the top 100 at the start of each year and count how many fell that year. From 1976 to 2025 the total was 53, and never more than four in a year. In 2026 alone it was 53.

![Blocks showing top-100 problems solved each year from 1976. Most years have none to four. 2026 has a column of 53, of which 52 are orange, solved with AI](/assets/maths-top-100-by-year-2026-12-31c.svg)

## How it's counted

- **The list** ranks problems by how many papers from 1996 to 2025 name them in the title or abstract, with recent papers counting more. The papers come from [zbMATH](https://zbmath.org/), the main index of maths research. Damon Binder, a physicist by training, did the counting for his [Mathocalypse tracker](https://defensesindepth.bio/mathocalypse-tracker/); the earlier years are from his [essay](https://defensesindepth.bio/quantifying-the-mathocalypse/). It measures attention, not difficulty. The 2026 list has four problems the earlier lists lack, so the comparison is close, not exact.
- **Our check:** we reran ten of his counts in zbMATH. Our looser searches gave the same or higher numbers, as you'd expect: 382 papers against his 377 for unique games, 487 against 466 for cosmic censorship.
- **Solved** means a proof or disproof is public and nobody has credibly disputed it. 45 of the 53 have a proof checked by computer in Lean as well as a written one. For three of them, the last step is a standard theorem not itself checked in Lean. Eight have only a written proof. Few have been through a journal.
- **With AI** means any use of AI in the solution. The tracker separates "AI" from "human + AI". We don't. Even on its stricter split, only three of the 52 are credited purely to people working with AI.
- **One we added:** Hadwiger–Nelson (85), in OpenAI's 31 December release but not in its release notes. The tracker said 52 when we read it on 1 January 2027.
- **Some came together.** One proof can settle several problems: the Riemann hypothesis also settles Lindelöf (38). So there are fewer than 53 separate breakthroughs.

The data and scripts are [on GitHub](https://github.com/life-itself/wayintoai/tree/main/data/maths-problems). For the story behind the results, see [[moc-ai-and-mathematics]].

## The list

<!-- table -->

| # | Problem | Open since | Solved | By | Proof |
|---|---|---|---|---|---|
| 1 | **Riemann hypothesis** | 1859 | 2026-11-20 | AI | [paper](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf), [Lean](https://github.com/homeowmorphism/riemann-hypothesis-original/blob/main/src/Main.lean#L4) |
| 2 | **Exponential time hypothesis** (false) | 1999 | 2026-10-26 | AI | [paper](https://github.com/anthropics/formal-math/blob/main/eth/paper.pdf), [Lean](https://github.com/anthropics/formal-math/blob/main/eth/Challenge.lean#L12) |
| 3 | P versus NP | 1971 | open |  |  |
| 4 | **Cosmic censorship** (false) | 1969 | 2026-12-31 | AI | [paper](https://github.com/openai/math/blob/main/preprints/Vacuum-gravitational-collapse-I-Failure-of-weak-and-strong-cosmic-censorship-in-vacuum-December-30-2026/paper.pdf), [Lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/CosmicCensorship.lean#L730) |
| 5 | **Birch and Swinnerton-Dyer conjecture** | 1965 | 2026-12-19 | AI | [paper](https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf), [Lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/BSD.lean#L55) |
| 6 | **Unique games conjecture** | 2002 | 2026-10-06 | AI | [paper](https://github.com/openai/math/blob/main/preprints/The-Unique-Games-Theorem-September-23-2026/paper.pdf), [Lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/UniqueGamesTheorem.lean#L231) |
| 7 | **Strong exponential time hypothesis** (false) | 1999 | 2026-10-26 | AI | [paper](https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf), [Lean](https://github.com/anthropics/formal-math/blob/main/eth/Challenge.lean#L12) |
| 8 | **abc conjecture** | 1985 | 2026-12-12 | AI | [paper](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf), [Lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/ClassicalABC.lean#L46) |
| 9 | **Baum-Connes conjecture** (false) | 1982 | 2026-10-06 | AI | [paper](https://github.com/openai/math/blob/main/preprints/A-Torsion-Free-Counterexample-to-Reduced-Baum-Connes-Injectivity-September-23-2026/paper.pdf) |
| 10 | Goldbach conjecture | 1742 | open |  |  |
| 11 | **Jacobian conjecture** (false) | 1939 | 2026-07-19 | AI | [paper](https://arxiv.org/abs/2609.17795), [Lean](https://github.com/Arthur742Ramos/jacobian-conjecture-lean/blob/main/Challenge.lean#L79) |
| 12 | Waring's problem | 1770 | open |  |  |
| 13 | Hodge conjecture | 1950 | open |  |  |
| 14 | Hilbert's sixteenth problem | 1900 | open |  |  |
| 15 | Dirichlet divisor problem | 1849 | open |  |  |
| 16 | **Navier-Stokes regularity** (false) | 1934 | 2026-09-08 | AI | [paper](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf), [Lean](https://github.com/openai/NavierStokesAndEuler/blob/main/ComparatorChallenges/NavierStokes.lean#L273) |
| 17 | Tamagawa number conjecture | 1990 | open |  |  |
| 18 | Existence of one-way functions | 1976 | open |  |  |
| 19 | **Ramanujan-Petersson conjecture** | 1916 | 2026-12-31 | AI | [paper](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/VII/paper.pdf), [Lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/GeneralizedRamanujan.lean#L314) |
| 20 | Graph isomorphism problem | 1970 | open |  |  |
| 21 | **Penrose inequality** | 1973 | 2026-10-06 | AI | [paper](https://github.com/openai/math/blob/main/preprints/The-spacetime-Penrose-inequality-and-enclosing-area-September-27-2026/paper.pdf), [Lean](https://github.com/Ghuffy1/spacetime-penrose-lean/blob/main/Proof/Penrose.lean#L30) |
| 22 | Tate conjecture | 1963 | open |  |  |
| 23 | **Novikov conjecture** | 1965 | 2026-12-18 | AI | [paper](https://hexagonmath.org/2612.04025v3), [Lean](https://github.com/FireflySentinel/novikov-conjecture/blob/main/NovikovChallenge/Novikov.lean#L11) |
| 24 | Collatz conjecture | 1937 | open |  |  |
| 25 | Inverse Galois problem | 1892 | open |  |  |
| 26 | **Bombieri–Lang conjecture** | 1974 | 2026-12-12 | AI | [paper](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/paper.pdf), [Lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/TruncatedVojta.lean#L406) |
| 27 | Standard conjectures | 1968 | open |  |  |
| 28 | Lehmer conjecture | 1933 | open |  |  |
| 29 | **Schanuel conjecture** | 1966 | 2026-12-12 | AI | [paper](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/paper.pdf), [Lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/Schanuel.lean#L40) |
| 30 | Gross-Prasad conjecture | 1992 | open |  |  |
| 31 | **Hadwiger conjecture (graph coloring)** (false) | 1943 | 2026-10-06 | AI | [paper](https://github.com/openai/math/blob/main/preprints/A-counterexample-to-Hadwigers-conjecture-September-23-2026/paper.pdf), [Lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/HadwigerCounterexample.lean#L49) |
| 32 | Farrell-Jones conjecture | 1993 | open |  |  |
| 33 | Manin conjecture (rational points) | 1989 | open |  |  |
| 34 | **Zauner's conjecture** | 1999 | 2026-10-10 | AI | [paper](https://www.danrad.net/papers/stark-reciprocity.pdf), [Lean](https://github.com/marozols/SIC-existence/blob/main/MainResults.lean#L62) |
| 35 | Minimum circuit size problem | 2000 | open |  |  |
| 36 | Polynomial hierarchy collapse | 1972 | open |  |  |
| 37 | **Artin conjecture (L-functions)** | 1923 | 2026-12-12 | AI | [paper](https://hexagonmath.org/2612.02665v2), [Lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/projects/14-l-function-zeros/src/Statements/ArtinHolomorphyProved.lean#L4) |
| 38 | **Lindelöf hypothesis** | 1908 | 2026-11-20 | AI | [paper](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf), [Lean](https://github.com/homeowmorphism/riemann-hypothesis-original/blob/main/src/Main.lean#L4) |
| 39 | Discrete logarithm in polynomial time | 1976 | open |  |  |
| 40 | **Sarnak conjecture** | 2010 | 2026-12-14 | AI | [paper](https://hexagonmath.org/2612.02033v2), [Lean](https://github.com/LeanPool/lean-pool/blob/main/LeanPool/OrdinaryChowla/Main.lean#L93) |
| 41 | Beilinson conjectures | 1984 | open |  |  |
| 42 | Soliton resolution conjecture | 1975 | open |  |  |
| 43 | Volume conjecture | 1997 | open |  |  |
| 44 | **Alperin weight conjecture** | 1986 | 2026-10-06 | AI | [paper](https://github.com/openai/math/blob/main/preprints/The-Blockwise-Alperin-Weight-Conjecture-September-23-2026/paper.pdf), [Lean](https://github.com/jerome-queck/alperins-weight-conjecture/blob/main/lean/Block/Theorem.lean#L24) |
| 45 | Twin prime conjecture | 1849 | open |  |  |
| 46 | **Invariant subspace problem** (false) | 1935 | 2026-12-02 | AI | [paper](https://github.com/anthropics/formal-math/blob/main/isp-hilbert-spaces/paper.pdf), [Lean](https://github.com/anthropics/formal-math/blob/main/isp-hilbert-spaces/Solution.lean#L22) |
| 47 | Center-focus problem | 1885 | open |  |  |
| 48 | Hardy-Littlewood prime tuples conjecture | 1923 | open |  |  |
| 49 | Greenberg conjecture | 1976 | open |  |  |
| 50 | Quantum unique ergodicity | 1994 | open |  |  |
| 51 | Littlewood conjecture (Diophantine approximation) | 1930 | open |  |  |
| 52 | Total coloring conjecture | 1965 | open |  |  |
| 53 | **Yau-Tian-Donaldson conjecture** | 1997 | 2026-05-28 | People | [paper](https://arxiv.org/abs/2605.30063) |
| 54 | **Stark conjectures** | 1971 | 2026-12-31 | AI | [paper](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XV.A/paper.pdf) |
| 55 | **Resolution of singularities in positive characteristic** | 1964 | 2026-12-06 | AI | [paper](https://hexagonmath.org/2612.02076v2), [Lean](https://github.com/CBirkbeck/resolutionOfSingularities/blob/main/Desingularization/SemistableReduction/LocalRefinement/ResolutionOverPerfectFields.lean#L134) |
| 56 | Cohen-Lenstra heuristics | 1984 | open |  |  |
| 57 | **Landau-Siegel zero problem** | 1935 | 2026-10-06 | AI | [paper](https://github.com/openai/math/blob/main/preprints/Uniform-exclusion-of-Landau-Siegel-zeros-October-1-2026/paper.pdf), [Lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/SiegelZeros.lean#L8) |
| 58 | **Leopoldt conjecture** | 1962 | 2026-12-12 | AI | [paper](https://github.com/openai/math/blob/main/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/paper.pdf), [Lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/PadicLogarithms.lean#L79) |
| 59 | **Arnold conjecture** (false) | 1965 | 2026-09-27 | AI | [paper](https://arxiv.org/abs/2609.33626), [Lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/ArnoldCounterexample.lean#L111) |
| 60 | Polynomial-time integer factorization | 1977 | open |  |  |
| 61 | **Restriction conjecture** | 1967 | 2026-10-26 | AI | [paper](https://github.com/openai/math/blob/main/preprints/Local-smoothing-for-the-Euclidean-wave-equation-October-25-2026/paper.pdf), [Lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/LocalSmoothing.lean#L109) |
| 62 | Weinstein conjecture | 1978 | open |  |  |
| 63 | Odd perfect numbers | 1638 | open |  |  |
| 64 | **Simple stochastic games in P** | 1992 | 2026-11-24 | AI | [paper](https://github.com/openai/math/blob/main/preprints/Strongly-polynomial-linear-programming-November-24-2026/paper.pdf), [Lean](https://github.com/IsaacRudich/SimpleStochasticGamesInP/blob/main/Challenge.lean#L259) |
| 65 | Yau conjectures | 1982 | open |  |  |
| 66 | **Matrix multiplication exponent** | 1969 | 2026-11-24 | AI | [paper](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf), [Lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/MatrixExponent.lean#L107) |
| 67 | Hidden subgroup problem | 1995 | open |  |  |
| 68 | **Finite-time blowup for 3D Euler** | 1925 | 2026-09-08 | AI | [paper](https://cdn.openai.com/pdf/315b36cd-ec98-4023-8342-93345194ece1/euler.pdf), [Lean](https://github.com/openai/NavierStokesAndEuler/blob/main/ComparatorChallenges/Euler.lean#L85) |
| 69 | Corona problem | 1941 | open |  |  |
| 70 | SYZ conjecture | 1996 | open |  |  |
| 71 | **Broué conjecture** | 1988 | 2026-12-18 | AI | [paper](https://hexagonmath.org/2612.12731v2) |
| 72 | **Kakeya conjecture** | 1971 | 2026-10-26 | AI | [paper](https://github.com/openai/math/blob/main/preprints/Local-smoothing-for-the-Euclidean-wave-equation-October-25-2026/paper.pdf), [Lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/LocalSmoothing.lean#L129) |
| 73 | Gauss circle problem | 1834 | open |  |  |
| 74 | **Parity conjecture (elliptic curves)** | 1966 | 2026-12-19 | AI | [paper](https://github.com/openai/math/blob/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/paper.pdf), [Lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/ShaAV.lean#L126) |
| 75 | **Zilber-Pink conjecture** | 2002 | 2026-12-12 | AI | [paper](https://github.com/openai/math/blob/main/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/paper.pdf), [Lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/EffectiveZilberPink.lean#L1003) |
| 76 | Nonnegative inverse eigenvalue problem | 1949 | open |  |  |
| 77 | **Finitistic dimension conjecture** (false) | 1960 | 2026-10-06 | AI | [paper](https://github.com/openai/math/blob/main/preprints/An-algebra-of-infinite-little-finitistic-dimension-September-23-2026/paper.pdf), [Lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/LittleFinitistic.lean#L23) |
| 78 | **Parity game problem** | 1991 | 2026-11-24 | AI | [paper](https://github.com/openai/math/blob/main/preprints/Strongly-polynomial-linear-programming-November-24-2026/paper.pdf) |
| 79 | **Cycle double cover conjecture** | 1973 | 2026-07-10 | AI | [paper](https://cdn.openai.com/pdf/04d1d1e4-bc75-476a-97cf-49055cd98d31/cdc_proof.pdf), [Lean](https://github.com/openai/cdc-lean/blob/main/CDCLean/Main.lean#L58) |
| 80 | Inviscid limit with no-slip boundary | 1984 | open |  |  |
| 81 | Černý conjecture | 1964 | open |  |  |
| 82 | **Auslander-Reiten conjecture** (false) | 1975 | 2026-10-06 | AI | [paper](https://github.com/openai/math/blob/main/preprints/An-explicit-counterexample-to-the-Auslander-Reiten-conjecture-September-23-2026/paper.pdf), [Lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/AuslanderReiten.lean#L70) |
| 83 | **Bloch conjecture (zero-cycles)** | 1975 | 2026-10-06 | AI | [paper](https://github.com/openai/math/blob/main/preprints/Blochs-Conjecture-for-Surfaces-with-pg-equals-q-equals-0-September-24-2026/paper.pdf) |
| 84 | **Kaplansky conjectures (group rings)** (false) | 1956 | 2026-10-06 | AI | [paper](https://github.com/openai/math/blob/main/preprints/A-Torsion-Free-Group-Algebra-with-Zero-Divisors-September-23-2026/paper.pdf), [Lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/TorsionFreeZeroDivisors.lean#L35) |
| 85 | **Hadwiger-Nelson problem** | 1950 | 2026-12-31 | AI | [paper](https://github.com/openai/math/blob/main/preprints/The-chromatic-number-of-the-Euclidean-plane-is-seven-December-9-2026/paper.pdf), [Lean](https://github.com/openai/math/blob/main/lean/docs/158.md) |
| 86 | Nirenberg problem | 1970 | open |  |  |
| 87 | **Falconer distance conjecture** | 1985 | 2026-10-06 | AI | [paper](https://github.com/openai/math/blob/main/preprints/The-Falconer-distance-conjecture-in-all-dimensions-September-23-2026/paper.pdf), [Lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/FalconerAllDimensions.lean#L11) |
| 88 | Union-closed sets conjecture | 1979 | open |  |  |
| 89 | Tutte flow conjectures | 1954 | open |  |  |
| 90 | Schinzel hypothesis H | 1958 | open |  |  |
| 91 | **Vojta conjecture** | 1987 | 2026-12-12 | AI | [paper](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/paper.pdf), [Lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/TruncatedVojta.lean#L282) |
| 92 | **Trace reconstruction problem** | 2004 | 2026-10-06 | AI | [paper](https://github.com/openai/math/blob/main/preprints/quantitative-lower-bounds-for-trace-reconstruction-September-24-2026/paper.pdf), [Lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/TraceReconstruction.lean#L79) |
| 93 | Degree-diameter problem | 1964 | open |  |  |
| 94 | **Amenability of Thompson's group F** | 1979 | 2026-10-06 | AI | [paper](https://github.com/openai/math/blob/main/preprints/Thompsons-group-F-is-nonamenable-September-23-2026/paper.pdf), [Lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/ThompsonNonamenability.lean#L78) |
| 95 | **Chowla conjecture** | 1965 | 2026-12-14 | AI | [paper](https://hexagonmath.org/2612.02033v2), [Lean](https://github.com/LeanPool/lean-pool/blob/main/LeanPool/OrdinaryChowla/Main.lean#L41) |
| 96 | **Abundance conjecture** | 1985 | 2026-10-06 | AI | [paper](https://github.com/openai/math/blob/main/preprints/Log-abundance-in-characteristic-zero-September-24-2026/paper.pdf) |
| 97 | **Artin primitive root conjecture** | 1927 | 2026-10-06 | AI | [paper](https://github.com/openai/math/blob/main/preprints/Primitive-roots-for-every-admissible-integer-base-October-4-2026/primitive-roots-all-integer-bases.pdf), [Lean](https://github.com/cadamcat/artin-primitive-roots-lean4/blob/main/Challenge.lean#L24) |
| 98 | **Köthe conjecture** (false) | 1930 | 2026-09-03 | AI | [paper](https://arxiv.org/abs/2609.07996), [Lean](https://github.com/tadamcz/koethe/blob/main/Challenge.lean#L56) |
| 99 | **De Giorgi conjecture** | 1978 | 2026-10-06 | AI | [paper](https://github.com/openai/math/blob/main/preprints/De-Giorgis-conjecture-in-dimension-eight-September-26-2026/article.pdf) |
| 100 | **Cancellation problem (Zariski)** (false) | 1949 | 2026-10-06 | AI | [paper](https://github.com/openai/math/blob/main/preprints/An-explicit-failure-of-complex-affine-space-cancellation-September-23-2026/paper.pdf), [Lean](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/ComplexCancellation.lean#L25) |
