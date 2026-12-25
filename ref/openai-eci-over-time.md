---
created: 2026-12-24
original_date: 2026-12-23
author: OpenAI
image: /assets/openai-eci-over-time-2026-12.png
tags: [openai, oeci, epoch-ai, capabilities-index, acceleration, ai-progress, benchmarks, data, gpt-ada]
---

# OpenAI's own index: more than twice the gain in 2026 as in 2025

OpenAI's chart of its own capability index. Its best model gained 9.4 points in 2025 and 22.3 points from January to 1 December 2026. OpenAI says progress "has accelerated on this metric".

![OpenAI chart, "OpenAI ECI v1.3.1 over time", December 2024 to December 2026. OpenAI's best score rises from about 145 (o1) to about 155 (GPT-5.2) during 2025, a gain of 9.4 points, then to about 177 (GPT-Ada) by 1 December 2026, a gain of 22.3 points. Claude Opus 5.6 sits at about 176 and Gemini 4 Neon at about 173](/assets/openai-eci-over-time-2026-12.png)
*OpenAI, 23 December 2026. Blue is OpenAI (diamonds are internal models), grey is other labs. Bars are 90% intervals.*

> **Rufus's note (2026-12-24):**
> I still don't quite get how they compute it and what it means. The shift from 2024 to now is extraordinary, from basic maths to superintelligence. What would a score of 200 mean on this scale? But charts like this are very useful.

## Links

- **Chart**: [Research acceleration: The jagged frontier](https://openai.com/index/research-acceleration-jagged-frontier/), OpenAI, 18 Nov 2026, updated 23 Dec 2026
- **Definition of the index**: [GPT-Ada system card addendum (PDF)](https://deploymentsafety.openai.com/gpt-ada/gpt-ada.pdf), p. 33, OpenAI, 21 Dec 2026
- **The original index**: [Epoch Capabilities Index](https://epoch.ai/eci) and [how it is calculated](https://epoch.ai/data/eci-documentation/methodology), Epoch AI

## How the score is worked out

It works like a school exam system where pupils sit different papers. Each AI model has taken some tests and not others. A statistical model looks at all the results together and estimates two things at once: how hard each test is, and how able each AI is.

Both go on one scale. A model whose score equals a test's difficulty is expected to get about 50% on it. Well above, and it gets nearly everything right; well below, nearly nothing.

Epoch AI, a non-profit research group, invented the index. It fixed the scale by setting Claude 3.5 Sonnet at 130 and GPT-5 at 150. OpenAI's version uses a similar method but adds its own private tests: 179 test versions in 108 groups. OpenAI's report doesn't list the private ones, so outsiders can't recompute it.

## What a score means

**On its own, nothing.** Epoch says so: "Absolute ECI values are meaningless by themselves." Only gaps between models mean something. There is no zero and no maximum, so 177 is not "22% better" than 145.

**The gaps are bigger than they look.** When the index launched, Epoch noted that 5 points roughly matched a doubling in the length of task a model can do. By that rule, the 32 points on this chart are six doublings: tasks about 80 times longer. That is why "basic maths to frontier research" shows up as only 145 to 177.

This is what Epoch's version predicts for three tests:

![Line chart of expected results against Epoch Capabilities Index score. PhD-level science: 70% at o1's 141, 94% at GPT-5.2 Pro's 157, 99% at GPT-Ada's 177. Research-level maths: 1%, 42%, 99%. Paid freelance projects: 0%, 5%, 50%, and 97% at a score of 200](/assets/capability-index-score-meaning-2026-12.svg)

| Expected result | o1 (141) | GPT-5.2 Pro (157) | GPT-Ada (177) | 200 |
|---|---|---|---|---|
| PhD-level science (GPQA) | 70% | 94% | 99% | 100% |
| Research-level maths (FrontierMath Tier 4) | 1% | 42% | 99% | 100% |
| Paid freelance projects (Remote Labor Index) | 0% | 5% | **50%** | **97%** |

*Our calculation from [Epoch's published difficulty and slope for each test](https://epoch.ai/data/edi_scores.csv), 24 Dec 2026 (CC BY). These are the curve's predictions, not the models' actual results. Scores are on Epoch's scale, which differs slightly from OpenAI's.*

## So what would 200 mean?

Nothing special happens at 200, and neither OpenAI nor Epoch says what it would look like. Our reading:

- **About one more 2026.** It is 23 points above GPT-Ada. At this year's pace that arrives around the end of 2027.
- **Tasks about 24 times longer than today,** if the 5-point rule still holds. Anthropic's economists put today's best at about a week of human work ([[anthropic-acceleration-in-ai-capabilities]]), so that would be roughly half a year.
- **Today's tests would be finished.** Epoch's curves predict over 95% on 52 of its 59 tests. GPT-Ada is already there on 29. We'd need harder tests to know whether a model was at 200 or 230.

It doesn't mean "superintelligence". The index measures tests with checkable answers, not judgement, originality or running a company.

## Is the speed-up real?

Partly. How big it looks depends on whose index you use and how you draw the line.

| Gain in OpenAI's best score | 2025 | 2026 | Speed-up |
|---|---|---|---|
| **OpenAI's index** | +9.4 | +22.3 | **2.4×** |
| Epoch's index | +16.2 | +20.1 | 1.2× |

*OpenAI's figures run to 1 December. Epoch row: our calculation from [its public scores](https://epoch.ai/data/eci_scores.csv), 24 Dec 2026. It includes the "Pro" versions; without them it is +13.4 and +22.8, or 1.7×.*

- **The two agree about 2026:** 20 to 23 points. They disagree about how slow 2025 was.
- **On Epoch's index every recent year was fast:** 18 points in 2024, 16 in 2025, 20 in 2026 ([chart](/ref/moc-ai-acceleration-evidence#1-how-fast-are-its-abilities-growing)).
- **OpenAI drew it as a straight line two days earlier.** The GPT-Ada system card plots v1.3 of the same index, public releases only, with one line of 14.1 points a year from o1 to GPT-6.3 Astra. No bend is claimed there.
- **The new chart uses internal dates and models,** and compares two calendar years. That shows recent progress sooner, but any start and end point is a choice.
- **The top scores are the shakiest.** GPT-Ada's 90% interval is 170.9 to 179.5, from only 43 of the 108 test groups. Epoch warns that many tests are close to maxed out.
- **OpenAI's mix favours OpenAI.** It says its models score higher against rivals here than on Epoch's index, "likely due to differences in the benchmark mixture".

OpenAI doesn't claim to know the cause. It says it will keep watching the index "to determine whether capabilities progress is accelerating due to RSI" (AI improving AI).

## See also

- [[moc-ai-acceleration-evidence]]: how fast AI is advancing overall, in charts
- [[anthropic-acceleration-in-ai-capabilities]]: Anthropic's version of the same index, with the same kind of bend
- [[metr-anthropic-ai-rd-acceleration]]: an outside check of Anthropic's
- [[openai-research-acceleration-view-inside]]: OpenAI's September report on AI speeding up its own research
