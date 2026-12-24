---
created: 2026-12-11
original_date: 2026-12-10
author: Charles I. Jones, Johannes Hermle, Benjamin F. Jones, Anton Korinek, Christopher Tonetti, Peter McCrory (Anthropic Institute)
newsletter: weekly
featured: true
image: /assets/anthropic-rsi-pace-fig2-paths-to-300.png
tags: [anthropic, anthropic-institute, recursive-self-improvement, acceleration, intelligence-explosion, aeci, economics, pacing, ai-safety, major-news]
newsletter_sent: 2026-12-16
newsletter_url: https://wayintoai.com/weekly/2026-w51
---

# Anthropic economists: superhuman AI likely by end of 2028

Six economists at the Anthropic Institute, led by Charles Jones of "ideas are getting harder to find" fame, fit a growth model to Anthropic's own capability index. Without deliberate pacing, the index passes 300 by end of 2028 in 69% of the scenarios they run. That is as far beyond today's frontier as today's frontier is beyond GPT-2. Their own bottom line: "a better than even chance that by the end of 2028, AI will be vastly more capable than the best humans at most cognitive tasks."

![Figure 2: Paths of Anthropic's capability index (AECI) to 300 in three versions of the model. 44% of constant-compute-elasticity cases, 94% of rising-compute-elasticity cases and 1 of 3 uneven-progress examples reach 300 by the end of 2028; median dates Feb 2029 and Jan 2028](/assets/anthropic-rsi-pace-fig2-paths-to-300.png)
*Figure 2, the headline chart. Black dots are Claude models. Dotted lines are simple extrapolations of the 2025 and 2026 pace. Every modelled path bends upward from the 2026 line.*

![Anthropic: Understanding the acceleration in AI capabilities](https://screenshotit.app/https://www.anthropic.com/research/acceleration-in-ai-capabilities)

## Links

- **Article**: [Understanding the acceleration in AI capabilities](https://www.anthropic.com/research/acceleration-in-ai-capabilities), Anthropic, 10 Dec 2026
- **Paper (PDF, 45 pp)**: [Recursive Self-Improvement and the Pace of AI Progress](https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf), Anthropic Institute Working Paper 2026-04
- **Working paper page**: https://www.anthropic.com/research/working-papers/2026-04
- **Data behind it**: Anthropic, "AI R&D Risk Update: December 2026", https://anthropic.com/dec-2026-aird-risk-update
- **Related**: [[openai-eci-over-time]] (OpenAI's version of the same index), [[moc-ai-acceleration-evidence]], [[metr-anthropic-ai-rd-acceleration]], [[anthropic-openai-pace-the-frontier-nov-2026]], [[recursive-self-improvement]], [[anthropic-recursive-self-improvement]], [[ai-2027]]

## The argument in brief

- **The measure.** The AECI is Anthropic's version of Epoch AI's Epoch Capabilities Index. It is in log units: about 5 points doubles the length of software task a model can do with 50% success (the METR time horizon). Claude 3 Opus scored about 124; the newest internal model about 186.
- **The data.** The AECI rose 15.3 points a year until October 2025, then 32.3 a year since. The newest internal model sits above even that line. This is the same break METR found ([[metr-anthropic-ai-rd-acceleration]]).
- **The model.** Four forces: research inputs (compute and researchers, with diminishing returns λ), ideas getting harder to find (β), automation (AI doing a rising share of research, the compute elasticity s_K) and weak links (the research task AI improves slowest on, θ). The feedback ratio λ·s_K·θ / β decides it: above 1, capabilities go to infinity in finite time (the model's "singularity"); below 1, growth speeds up and then settles.
- **The finding.** The data cannot tell the two cases apart yet. But near-term progress is fast in both. 216 scenarios fit the 2024–26 data; in 69% of them the AECI tops 300 by end of 2028, roughly double the 53 points of the last two years. If the compute elasticity rises as AI takes over research, which the authors call plausible, 82% of cases explode and 94% hit 300 by end of 2028.
- **What 300 means.** At 5 points per doubling, task length goes from about a week of human work today to more than 100,000 years. The authors call the number "almost meaningless", and say that is the point.
- **Pacing.** Freezing compute and headcount postpones 300 by about a year at the median, but only about 3 months in the explosive cases. Making labs wait before using a new model for AI research works better per unit of pain: a 1-month wait buys as much as a permanent freeze in the explosive cases. Only shrinking inputs exponentially (by more than 46% a year in one example) stops an explosion outright.

Paper's abstract:

> Absent efforts to pace AI's progress, we find that the AECI, around 186 today, exceeds 300 by the end of 2028 in 69 percent of the cases we examine. For comparison, this is at least as far above today's frontier as today's frontier is above GPT-2, a 2019 model that could barely string together a few coherent sentences.

## The scary graphs

### 1. The kink: progress doubled in October 2025

![Figure 1: Anthropic capability index (AECI) of Claude models, Jan 2024 to Dec 2026. 15.3 points a year until October 2025, 32.3 points a year after; internal Models 4 to 7 at about 180 to 186 at the top](/assets/anthropic-rsi-pace-fig1-aeci-frontier.png)
*Figure 1. Everything else in the paper is an attempt to explain this bend. Model 7, the newest internal model, is above even the steeper line.*

"Over these two years, the AECI rose from 133 to 186. This is what 53 points of progress looks like. Now imagine making that much progress again, or two or four more times." In those two years models went from failing to count the R's in "strawberry" to writing over 90% of Anthropic's new code.

### 2. Paths to 300: every scenario beats the 2026 trend

See the headline chart above (Figure 2). Even plain extrapolation of the 2026 pace reaches 254 by end of 2028 and 300 by June 2030. Every modelled path is faster than that. Median date for 300: January 2028 with a rising compute elasticity, February 2029 with a constant one.

### 3. Dates for infinity

![Figure 5: AECI projected forward with constant compute elasticity 0.75. λ=0.1 reaches infinity May 2028, λ=0.25 July 2029; λ=0.5 and λ=1 rise then settle; a one-slope-change line rises slowest](/assets/anthropic-rsi-pace-fig5-projecting-forward.png)
*Figure 5. Four versions of the model fit the past equally well and then split. Two of them hit infinity, in May 2028 and July 2029.*

![Figure 7: Twelve paths with a rising compute elasticity, for c = 4, 6 and 8. Eleven reach infinity between July 2027 and December 2028; one settles at 3,435 points a year](/assets/anthropic-rsi-pace-fig7-rising-elasticity.png)
*Figure 7. Let the compute share rise as AI does more of the research and 11 of 12 sample paths explode, the latest in December 2028. The one that does not "settles" at 3,435 AECI points a year, over 100 times the recent pace.*

### 4. Freezing compute barely helps in the explosive cases

![Figure 13: Delay from freezing compute and researchers on 1 Jan 2027, by λ and starting compute elasticity, on a log scale from 1 week to 10+ years. Constant-elasticity curves give years of delay; rising-elasticity curves, especially c=4, give weeks to a few months](/assets/anthropic-rsi-pace-fig13-freeze-delay.png)
*Figure 13. Orange (constant elasticity): a freeze buys years. Blue (rising elasticity, the authors' preferred view): often weeks to months. A freeze can postpone an explosion but never prevent one.*

![Figure 14: AECI after a 50% cut in inputs on 1 Jan 2027. Baseline hits 300 in Jan 2028; cut and freeze in May 2029; cut then shrink 40% a year in Aug 2030; only cut then shrink 75% a year levels off, at 246](/assets/anthropic-rsi-pace-fig14-cut-and-shrink.png)
*Figure 14. Halving compute and researchers, then cutting another 40% every year, still reaches 300 by August 2030. Only shrinking inputs faster than 46% a year stops the explosion.*

### 5. The lever that works: waiting before using new models

![Figure 15: AECI with a waiting period before new models are used for AI research. Baseline reaches 300 in Jan 2028; 1-, 2-, 3-, 6- and 12-month waits delay this by 5, 8, 11, 17 and 27 months](/assets/anthropic-rsi-pace-fig15-waiting-period.png)
*Figure 15. Waiting slows the feedback loop itself, so its delay is longer than the wait. Anthropic has announced a 14-day wait and a pretraining delay of at least six weeks.*

| Policy from 1 Jan 2027 | Cases at 300 by end 2028 | Median delay, all cases | Explosive cases | Transition cases |
|---|---|---|---|---|
| Baseline | 69% | – | – | – |
| Wait 1 month | 57% | 3.5 mo | 3.4 mo | 3.5 mo |
| Wait 3 months | 39% | 9.0 mo | 7.9 mo | 9.1 mo |
| Freeze inputs | 42% | 12.6 mo | 3.4 mo | 67.4 mo |
| Freeze and wait 3 months | 20% | 30.7 mo | 15.7 mo | 95.9 mo |

*Table 1, abridged. Even the strongest combination leaves one case in five at 300 by end of 2028.*

### The counterweight: weak links

![Figure 11: AECI when some research tasks improve slowly (θ=0.5). No slow tasks: infinity in April 2028. With 2% or 10% slow tasks, or the 2% hardest, the AECI surges then slows, ending 2028 at 335, 290 and 260](/assets/anthropic-rsi-pace-fig11-uneven-progress.png)
*Figure 11. If some tasks, such as research taste, resist AI, the explosion turns into a surge then a slowdown. But even here the AECI ends 2028 at 260 to 335, against 254 on the 2026 trend.*

## Caveats the authors give

- **The index may mislead.** It mixes many evals, weighted to verifiable domains like code and maths, and estimates eval difficulty and model ability together. In their data the October 2025 slope change is 2.1× (95% interval 1.7× to 2.6×). At the low end only 39% of cases reach 300 by end 2028; at the high end, 96%.
- **The past may not hold.** Progress could get much harder at today's level.
- **"Intelligence is not GDP."** A country of geniuses in a datacenter still needs experiments, trials and regulators before cures arrive.
- **It is a choice.** "The acceleration of AI capabilities results from choices that the frontier labs make under rules and regulations; it is not a law of nature."
- The percentages are shares of a parameter grid, not probabilities. The "better than even chance" is the authors' subjective guess.

## Why it matters

Here a frontier lab's own economists put a date and odds on superhuman AI, using the lab's internal data. It turns METR's finding that AI is doubling Anthropic's pace into a forecast, and its policy section gives the case for the pause-style measures Anthropic and OpenAI announced last month ([[anthropic-openai-pace-the-frontier-nov-2026]]): input freezes alone are weak, while slowing the AI-builds-AI loop itself is what bites. The authors also name the downside plainly: the same capabilities "could be turned to cyberattacks, designing bioweapons, autonomous drone attacks, and social manipulation."
