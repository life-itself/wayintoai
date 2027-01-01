---
title: Famous maths problems solved, 2000 to 2026
publish: false
---

## Top 100 (current)

Behind [the top-100 page](/ref/maths-top-100) and its graphics.

- `top-100.csv`: the 100 most-studied open problems on 1 January 2026: when each was posed, how many papers name it, when and how it was solved, whether AI was used, and links to the proofs.
- `our-additions.csv`: solutions we found that the tracker lacks. An entry is ignored once the tracker has it.
- `solved-by-year.csv`: how many of each year's top 100 were solved that year, 1975 to 2026.
- To update: `python3 top100.py`, then `python3 top100_chart.py` (change `STAMP` and the image links, because images are cached).

Source: Damon Binder's [tracker](https://defensesindepth.bio/mathocalypse-tracker/) and [essay](https://defensesindepth.bio/quantifying-the-mathocalypse/). Our rule differs: any AI in the solution counts as AI. The tracker's ranking adds four problems the essay's lacks, so 2026 and earlier years are close to like for like, not exactly.

## Earlier count from Wikipedia (replaced 1 January 2027)

Replaced because Wikipedia's list lags and mixes famous problems with minor ones. Data behind the chart `assets/maths-problems-solved-2000-2026-millennium.svg`.

- `problems.csv`: 120 problems, one row each, with year, who solved it and whether AI was used.
- `2026.csv`: the 2026 rows, typed in by hand with dates and AI systems. `build.py` adds them to `problems.csv`.
- `build.py`: reads the 2000 to 2025 rows from Wikipedia. `chart.py`: draws the chart.

### Source and rules

[Wikipedia's list of unsolved problems in mathematics](https://en.wikipedia.org/wiki/List_of_unsolved_problems_in_mathematics), CC BY-SA 4.0, section "Problems solved since…". The page dropped its pre-2020 entries during 2026, so 2000 to 2025 uses both [the version of 23 December 2025](https://en.wikipedia.org/w/index.php?title=List_of_unsolved_problems_in_mathematics&oldid=1329047636) and the one read on 25 December 2026.

- Only top-level entries count. Results listed as consequences of another (abc under Vojta, for example) don't.
- The Riemann hypothesis and its generalized and extended versions count once.
- We added three that Wikipedia covers elsewhere: Navier–Stokes, the smooth 4D Poincaré conjecture, and Birch and Swinnerton-Dyer.
- A thick ring marks the four Millennium Prize problems counted here: Poincaré (2002), Navier–Stokes, Riemann, and Birch and Swinnerton-Dyer. Yang–Mills is left out because only the existence half has been claimed.
- "With AI" means AI was used in the solution, whether or not people worked on it too.

### Limits

- Editors choose what counts as famous, and AI results in 2026 were probably added faster than older ones were.
- Some 2026 proofs have been checked by outsiders (Riemann, for one). Others haven't. None has been through a journal yet.
- Erdős problems are left out. That count (593 of 1,221 solved on 25 December 2026) mixes new proofs with old ones found in the literature, and its keepers [stopped showing a tally](https://www.erdosproblems.com/forum/thread/blog:9) because they don't want it read as a scoreboard.
