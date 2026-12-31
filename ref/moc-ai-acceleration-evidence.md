---
created: 2026-12-24
updated: 2026-12-25
tags: [moc, ai-progress, acceleration, evidence, data, charts, benchmarks, recursive-self-improvement, epoch-ai, metr]
image: /assets/how-fast-is-ai-advancing-card.png
featured: true
newsletter: weekly
newsletter_sent: 2026-12-31
newsletter_url: https://wayintoai.com/weekly/2026-w53
---

# How fast is AI advancing?

**What AI can do now doubles every 3–4 months. Before 2024 it took 8.** It's not slowing down.

![Answer tree. AI's reach doubles every 3–4 months; before 2024 it took about 8. 1. Growing about twice as fast as before 2024 (solid). 2. It is passing experts, starting with maths (solid in maths). 3. AI is now speeding up its own development (likely). 4. Much more goes in, but that's not all of it (solid). 5. You can see a year's change in one prompt (anecdote). 6. Whether 2026 sped up again is still open (disputed)](/assets/ai-advance-answers-tree-2026-12.svg)
*Our answers. The word on the right says how far to trust each one.*

### AI went from 4-minute jobs to 40-hour ones since 2023

![Line chart on a log scale: the length of software task AI can finish half the time, 2019 to April 2026. GPT-2 about 3 seconds, GPT-4 4 minutes, o1 39 minutes, GPT-5 3.4 hours, Claude Opus 4.6 12 hours, Claude Mythos Preview about 17 hours. Doubling about every 8 months to 2023, and every 3 to 4 months since 2024](/assets/ai-task-length-metr-2026-12.svg)
*Blue: record-setters. Bars: 95% range. Data: [METR](https://metr.org/time-horizons/), CC BY; trend lines are ours.*

It still gets only half of them right. The 40 hours is a rough figure from newer, harder tests, so it isn't on this chart. [How the measure works](#1-how-fast-are-its-abilities-growing)

### Humans cracked about 4 famous maths problems a year. In 2026 it was 23

![Chart with one square per famous maths problem solved, 2000 to 2026. Grey squares, solved by people, run at 1 to 7 a year until 2025. In 2026 there are 23, and 22 are orange, solved with AI: among them the Jacobian conjecture, Navier–Stokes, the Riemann hypothesis, Poincaré in 4D, abc, and Birch and Swinnerton-Dyer. Thick rings mark Millennium Prize problems: one in 2000 to 2025, three in 2026](/assets/maths-problems-solved-2000-2026-millennium.svg)
*One square is one problem. Thick ring: a Millennium Prize problem. Our count from [Wikipedia's list](https://en.wikipedia.org/wiki/List_of_unsolved_problems_in_mathematics), CC BY-SA, plus three it covers elsewhere (25 Dec 2026).*

AI was used in 22 of them. Three were Millennium Prize problems; people had solved one in the 26 years before. The Riemann hypothesis stood for 167 years; one mathematician and Claude took six weeks. [Maths and other fields](#2-is-it-passing-human-experts)

### AI is now building AI

![Anthropic chart of its capability index for Claude models, January 2024 to December 2026: 15.3 points a year until October 2025, then 32.3 points a year, with internal models at about 180 to 186](/assets/anthropic-rsi-pace-fig1-aeci-frontier.png)
*Anthropic's index of Claude models, 10 Dec 2026. Full entry: [[anthropic-acceleration-in-ai-capabilities]].*

Outside testers estimate Anthropic is moving at about twice its old pace, mostly thanks to AI itself. Most of their best evidence was blacked out. [More on this](#3-is-ai-speeding-up-ai-research)

### Same prompt, one year apart

<div class="not-prose my-8 grid gap-6 sm:grid-cols-2">
<div>
<video controls preload="metadata" poster="/assets/pelican-bicycle-opus-4-5.jpg" src="/assets/pelican-bicycle-opus-4-5.mp4"></video>
<p>Best Claude at the start of 2026</p>
</div>
<div>
<video controls preload="metadata" poster="/assets/pelican-bicycle-opus-5-6.jpg" src="/assets/pelican-bicycle-opus-5-6.mp4"></video>
<p>Best Claude at the end of 2026</p>
</div>
</div>

If you think AI has plateaued, watch both. The prompt was a pelican riding a bicycle. [[alex-albert-pelican-opus-4-5-vs-5-6|Where it's from]]

### Did it speed up again in 2026? The labs say yes. Public data says barely

![OpenAI chart, "OpenAI ECI v1.3.1 over time": its best score rises 9.4 points during 2025 and 22.3 points from January to 1 December 2026, reaching about 177](/assets/openai-eci-over-time-2026-12.png)
*OpenAI's index of its own and rival models, 23 Dec 2026. Diamonds are internal models. Full entry: [[openai-eci-over-time]].*

OpenAI's own index rose 9 points in 2025 and 22 in 2026. On Epoch's public one, its models rose 16, then 20. [The doubts](#6-how-sure-can-we-be)

## The questions behind it

![Question tree. How fast is AI advancing, and is the pace picking up? 1. How fast are its abilities growing? 2. Is it passing human experts? 3. Is AI speeding up AI research? 4. How much more is going in? 5. Can you see it yourself? 6. How sure can we be?](/assets/ai-advance-question-tree-2026-12.svg)

The answer also depends on how far back you look:

| Time scale | What we can measure | What it shows |
|---|---|---|
| **Decades** (1950 on) | Computing power used in training | Doubling every 20 months to 2010, every 6 since |
| **Since 2019** | Length of task | Doubling every 8 months or so to 2023, every 3–4 since |
| **Since 2023** | Capability indexes | Big gains every year from 2024 |
| **Last 12–15 months** | Labs' own indexes and internal data | About twice as fast again, on the labs' figures |

## 1. How fast are its abilities growing?

### Length of task: the best single measure

The [first chart above](#ai-went-from-4-minute-jobs-to-40-hour-ones-since-2023) shows how long a task takes a skilled person, for tasks AI gets right half the time.

**How to read it.** Each step up the side is a multiple, not an amount. A straight line means steady doubling, which is already very fast: at one doubling every four months, tasks get eight times longer each year. When the line gets *steeper*, the doubling itself is speeding up. That is what happened around 2024.

**Where it stops.** This chart ends in April 2026, because METR's original tests are too short to measure anything reliably above 16 hours. In November it [[metr-capability-update-q4-2026|added 36 harder tasks]]. On the new mix GPT-6 Astra (September) reaches about 40 hours, a working week, though the range starts at 13 hours and has no useful top.

**The two sets can't be joined.** On the harder mix Claude Opus 4.6 gets 6 hours, not 12. But the pace is much the same: doubling every 3.6 months since 2024.

### What a capability index is

A capability index combines many tests into one score. [[openai-eci-over-time]] explains how that works. As a rule of thumb, 5 points is one doubling in length of task.

### The public index: fast and fairly steady

![Line chart of the Epoch Capabilities Index, 2023 to December 2026, with every model as a grey dot and the best score so far in blue. The best score rises from 123 (GPT-4) to 141 (o1) at the end of 2024, 157 (GPT-5.2 Pro) at the end of 2025 and 177 (GPT-Ada) at the end of 2026: gains of 18, 16 and 20 points](/assets/epoch-capabilities-index-2023-2026-12.svg)
*Best score so far (blue) and every other model (grey). Data: [Epoch AI](https://epoch.ai/eci), 24 Dec 2026, CC BY; chart ours. 29 low scores are off the bottom.*

Epoch AI is a non-profit, and anyone can check its data. The best score rose 18 points in 2024, 16 in 2025 and 20 in 2026. That is a doubling every three to four months, every year, with 2026 only a little faster.

Epoch puts the earlier change of pace down to "reasoning" models, which work through a problem before answering. The first came out in September 2024.

### The labs' own indexes: a sharp bend

These include models the labs haven't released. [OpenAI's](#did-it-speed-up-again-in-2026-the-labs-say-yes-public-data-says-barely) rose more than twice as much in 2026 as in 2025. [Anthropic's](#ai-is-now-building-ai) has climbed twice as fast since October 2025. Both charts are at the top of the page.

### Side by side

| Index | Earlier pace | Recent pace | Speed-up | Doubling time |
|---|---|---|---|---|
| **Anthropic's own** | 15.3 a year to Oct 2025 | 32.3 a year since | 2.1× | 4 → 2 months |
| **OpenAI's own** | +9.4 in 2025 | +22.3 in 2026 | 2.4× | 6 → 3 months |
| **All labs, METR's analysis** ([[metr-anthropic-ai-rd-acceleration]]) | 17 a year to Oct 2025 | 24 a year since | 1.4× | 3½ → 2½ months |
| **Epoch's public index** | +16.2 in 2025 | +20.1 in 2026 | 1.2× | 4 → 3 months |

*Points on each index. Doubling times are ours, rounded, from the 5-point rule, so treat them as rough. Scores can't be compared between indexes. The labs' own rows include unreleased models.*

All four agree that recent progress is very fast: a doubling every two to three months. They disagree about how slow things were before. The more a measure relies on a lab's private tests and unreleased models, the bigger the speed-up. Either the labs see it first, or they flatter themselves.

For single tests and release dates, see [[moc-frontier-model-releases]].

## 2. Is it passing human experts?

An index can hide the moment AI overtakes people in a field. Maths is the clearest case.

From 2000 to 2025, people solved about four famous problems a year ([chart](#humans-cracked-about-4-famous-maths-problems-a-year-in-2026-it-was-23)). In 2026 the count was 23, and AI was used in 22 of them. Three are Millennium Prize problems: Navier–Stokes, the Riemann hypothesis, and Birch and Swinnerton-Dyer.

**Read it with care.** Wikipedia's editors decide what is famous, and may add AI results faster than others. Outsiders have checked some of these proofs, including Riemann, but not all.

| Field | State of play | Go to |
|---|---|---|
| **Maths** | Several Millennium Prize problems claimed as solved since September 2026 | [[moc-ai-and-mathematics]] |
| **Hacking** | Break-ins cut from weeks to minutes | [[moc-ai-cyber-attacks]] |
| **Physics** | Agents chose, solved and wrote up a paper | [[herzog-stergiou-ai-physics-cft]] |
| **History and literature** | First real discoveries, late 2026 | [[moc-ai-and-humanities]] |
| **Software** | Anthropic says AI writes over 90% of the changes to its core code | [[claude-fable-5-2]] |

*Gaps: we have nothing yet on biology, medicine or chemistry.*

## 3. Is AI speeding up AI research?

This matters most, because progress could then feed itself. The full map is [[recursive-self-improvement]].

![Anthropic chart of code merged per engineer by quarter, 2021 to 2026: flat at about 1× until the end of 2024, then 2.5× by late 2025 and 8× in the second quarter of 2026](/assets/anthropic-recursive-self-improvement-code-per-person.png)
*Code merged per engineer at Anthropic, against its pre-2025 average. Anthropic calls this measure "almost certainly an overstatement". Full entry: [[anthropic-recursive-self-improvement]].*

- **Outside audit:** [[metr-anthropic-ai-rd-acceleration]]. METR estimates Anthropic is progressing about twice as fast as before, and guesses about 80% of the speed-up comes from AI. Most of the evidence was redacted.
- **OpenAI's metrics:** [[openai-research-acceleration-view-inside]] (September) and its [November report](https://openai.com/index/research-acceleration-jagged-frontier/). Agents finished 46% of two-to-four-hour research tasks without help in October, up from 23% in March.
- **Forecasts built on this:** [[ai-futures-timelines-2027-after-all]], [[anthropic-acceleration-in-ai-capabilities]].

## 4. How much more is going in?

Training an AI model takes a huge number of calculations. This chart shows how many went into each notable model since 1950. It is the one measure that goes back decades.

![Scatter chart on a log scale of computing power used to train 550 notable AI models, 1950 to December 2026. It doubled about every 20 months to 2010 and about every 6 months since, from Theseus in 1950 to GPT-6 Astra in 2026](/assets/ai-training-compute-1950-2026-12.svg)
*The computing power used to train AI models: how many calculations went into making each one. One dot is one model, and many are estimates. Data: [Epoch AI](https://epoch.ai/data/ai-models), Dec 2026, CC BY; trend lines are ours and match [Epoch's own 2022 finding](https://epoch.ai/publications/compute-trends).*

Computing power sped up around 2010 and has grown at a similar rate since. So it helps explain why AI advances fast, but not why it sped up in 2024. METR is also "confident" that faster growth in computing power isn't behind Anthropic's recent speed-up.

- **Money:** the cost of training the largest models is up about 3.5× a year since 2020 ([Epoch](https://epoch.ai/trends), Nov 2026).
- **Better methods:** [[anthropic-roadshow-compute-multiplier-slide]]. Bends upward, but the axis has no numbers.
- **Learning from raw text:** at OpenAI this has improved 4 to 10 times faster since early 2026 than in 2022–25 ([METR](https://metr.org/blog/2026-11-24-interpreting-a-recent-acceleration-in-pretraining-loss/), Nov 2026). Test scores haven't jumped to match, and METR's staff disagree about what that means.

## 5. Can you see it yourself?

Weak as proof, but the quickest way to feel it.

- [[moc-ai-progress-side-by-side]]: the same prompt, old model and new.
- [[karpathy-december-coding-agents-breakthrough]]: a leading programmer on the moment coding agents started to work.
- [[jacob-tsimerman-riemann-herald]]: a Fields Medallist who says he has no career to go back to.
- [[ai-capability-perception-gap]]: why many people don't see it.

## 6. How sure can we be?

That AI is advancing fast: very. That it sped up again in 2026: not yet.

- **The tests are running out.** Near 100%, a test can't tell a good model from a better one, so the newest scores are the least certain.
- **You can choose your dates.** OpenAI drew [one straight line](/ref/openai-eci-over-time#is-the-speed-up-real) through its index two days before publishing the "accelerated" chart above.
- **Some see no speed-up.** Paul Kedrosky finds [no significant change of pace](https://paulkedrosky.com/the-ai-re-acceleration-that-wasnt/) when every model on Epoch's index is counted, not only the record-setters. He also says relative gains have shrunk since a 2024 peak. That is the nearest we found to a case that AI is slowing (Sep 2026; full method paywalled).
- **METR's own index sees no clear change.** Across all the public models it tested, up to September 2026, it found [[metr-capability-update-q4-2026|no strong acceleration or deceleration]]. It did see hints of a change at some companies, but isn't sure of them.
- **It isn't everywhere.** Epoch found a speed-up on [three of four measures](https://epoch.ai/publications/have-ai-capabilities-accelerated) (Apr 2026), mostly in coding and maths, where answers are easy to check.
- **Catching up isn't speeding up.** Anthropic trailed the leaders before late 2025, so part of its jump may be catch-up.
- **The labs mark their own work.** They pick the tests, and they gain from looking fast.

### What would settle it?

- Harder tests and longer tasks, so the next models don't all score near 100%.
- The labs publishing their private tests, or letting outsiders run them.
- Another six months of Epoch's public index. If the labs are seeing something real, it should bend too.

## Related

- [[recursive-self-improvement]]: AI building better AI, in full
- [[moc-metr]]: everything METR, the main outside tester, published in 2026
- [[stanford-ai-index-2026]]: the yearly statistical overview
- [[ai-graduates-employment]]: effects on jobs, which this page leaves out
