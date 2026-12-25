---
created: 2026-12-24
tags: [moc, acceleration, ai-progress, evidence, data, benchmarks, recursive-self-improvement, epoch-ai, metr]
image: /assets/ai-acceleration-question-tree-2026-12.svg
---

# Is AI progress speeding up? A map of the evidence

**Short answer:** AI is improving very fast, and most measures say faster than before. How much faster is disputed: from no change to more than double, depending on the measure, the dates and whose models you count. The strongest figures come from the labs themselves.

This page breaks the question into six smaller ones. Each has its best evidence and how far to trust it. It favours data over opinion.

![Question tree. Is AI progress speeding up? 1. Are models improving faster? 2. Are they passing human experts? 3. Is AI speeding up AI research? 4. Is more going in? 5. Can you see it yourself? 6. What if it's an illusion?](/assets/ai-acceleration-question-tree-2026-12.svg)

## First: over what time scale?

"Accelerating" means different things over 50 years and over one. Long series are steadier, but mostly measure what goes in. Recent ones measure what models can do, but cover only a few years.

| Time scale | What we can measure | What it shows |
|---|---|---|
| **Decades** (1950 on) | Computing power used to train models | Doubled about every 20 months before 2010, then about every 6 ([Epoch, 2022](https://epoch.ai/publications/compute-trends)) |
| **Since 2023** | Capability indexes, length of task | Faster since "reasoning" models arrived in late 2024: 14 points a year on Epoch's index, up from 6 ([Epoch, Sep 2026](https://epoch.ai/data-insights/eci-frontier-trend)) |
| **Last 12–15 months** | Labs' own indexes and internal data | A second speed-up, about 2× in the labs' own figures; smaller or absent in public data |

The first two are fairly well established. The argument is about the third.

## 1. Are models improving faster?

### Capability indexes: many tests in one score

These are the best single charts. All three use Epoch AI's method: [[openai-eci-over-time]] explains what the scores mean. Don't compare scores between them, because each uses different tests.

| Index | Earlier pace | Recent pace | Speed-up |
|---|---|---|---|
| **Anthropic's own** ([[anthropic-acceleration-in-ai-capabilities]]) | 15.3 a year to Oct 2025 | 32.3 a year since | 2.1× |
| **OpenAI's own** ([[openai-eci-over-time]]) | +9.4 in 2025 | +22.3 in 2026 | 2.4× |
| **All labs, METR's analysis** ([[metr-anthropic-ai-rd-acceleration]]) | 17 a year to Oct 2025 | 24 a year since | 1.4× |
| **Epoch's public index**, best OpenAI model ([data](https://epoch.ai/data/eci_scores.csv)) | +16.2 in 2025 | +20.1 in 2026 | 1.2× |

*Points on each index. Last row is our calculation, 24 Dec 2026. The labs' own rows include unreleased models.*

The pattern: the more a measure relies on a lab's private tests and unreleased models, the bigger the speed-up. That could mean the labs see it first, or that they flatter themselves.

### Length of task

METR measures the longest software task, in human hours, that a model finishes half the time. Since 2023 that has doubled about every 4 months, against about 6 over the whole series ([METR](https://metr.org/time-horizons/)).

This was the best-known chart in the field, but it has run out. METR says measurements above 16 hours are unreliable, and stopped actively updating the page in September 2026.

### Single tests and release dates

- [[moc-frontier-model-releases]]: every major release, with the few test scores that stay comparable between them.

## 2. Are they passing human experts?

An index can hide the moment AI overtakes people in a field. These are cases, not trends, but they are hard to explain away.

| Field | State of play | Go to |
|---|---|---|
| **Maths** | Clearest case: several Millennium Prize problems claimed as solved since September 2026 | [[moc-ai-and-mathematics]] |
| **Cybersecurity** | Break-ins cut from weeks to minutes; strong trend data | [[moc-ai-cyber-attacks]] |
| **Physics** | Agents chose, solved and wrote up a paper | [[herzog-stergiou-ai-physics-cft]] |
| **History and literature** | First real discoveries, late 2026 | [[moc-ai-and-humanities]] |
| **Software** | Anthropic says AI writes over 90% of the changes to its core code | [[claude-fable-5-2]] |

*Gaps: we have nothing yet on biology, medicine or chemistry.*

## 3. Is AI speeding up AI research?

This matters most, because it could make the speed-up feed itself. The full map is [[recursive-self-improvement]]. The main data:

- **Outside audit:** [[metr-anthropic-ai-rd-acceleration]]. METR estimates Anthropic is progressing about twice as fast as before, and guesses about 80% of the extra comes from AI. Most of the evidence was redacted.
- **Anthropic's metrics:** [[anthropic-recursive-self-improvement]]. Code per engineer up 8×, which Anthropic itself calls "almost certainly an overstatement".
- **OpenAI's metrics:** [[openai-research-acceleration-view-inside]] (September) and its [November report](https://openai.com/index/research-acceleration-jagged-frontier/). Agents finished 46% of two-to-four-hour research tasks without help in October, up from 23% in March.
- **Forecasts built on this:** [[ai-futures-timelines-2027-after-all]], [[anthropic-acceleration-in-ai-capabilities]].

## 4. Is more going in?

If capability is speeding up, is that just more money and chips? Partly, but METR is "confident" that Anthropic's speed-up did not come from faster growth in training compute.

- **Computing power:** for the largest language models, up about 5× a year since 2020 ([Epoch](https://epoch.ai/trends), Nov 2026). Fast, but steady.
- **Money:** the cost of training them is up about 3.5× a year (same source).
- **Better methods:** [[anthropic-roadshow-compute-multiplier-slide]]. Bends upward, but the axis has no numbers.
- **Learning from raw text:** a basic measure of how well a model predicts text has improved 4 to 10 times faster at OpenAI since early 2026 than in 2022–25 ([METR](https://metr.org/blog/2026-11-24-interpreting-a-recent-acceleration-in-pretraining-loss/), Nov 2026). Test scores haven't jumped to match, and METR's staff disagree about what that means.

## 5. Can you see it yourself?

Weak as proof, but the quickest way to feel it.

- [[moc-ai-progress-side-by-side]]: the same prompt, old model and new.
- [[karpathy-december-coding-agents-breakthrough]]: a leading programmer on the moment coding agents started to work.
- [[jacob-tsimerman-riemann-herald]]: a Fields Medallist who says he has no career to go back to.
- [[ai-capability-perception-gap]]: why many people don't see it.

## 6. What if it's an illusion?

- **The tests are running out.** Near 100%, a test can't tell a good model from a better one, so the newest scores are the least certain.
- **You can choose your dates.** Paul Kedrosky finds [no significant change of pace](https://paulkedrosky.com/the-ai-re-acceleration-that-wasnt/) when all of Epoch's models are counted, not only the record-setters (Sep 2026; full method behind a paywall). OpenAI itself drew [one straight line](/ref/openai-eci-over-time#is-the-speed-up-real) two days before its "accelerated" chart.
- **It isn't everywhere.** Epoch found a speed-up on [three of four measures](https://epoch.ai/publications/have-ai-capabilities-accelerated) (Apr 2026), mostly in coding and maths, where answers are easy to check.
- **Catching up isn't speeding up.** Anthropic trailed the leaders before late 2025, so part of its jump may be catch-up. That is one reason the all-labs figure is lower.
- **The labs mark their own work.** They pick the tests, and they gain from looking fast.

## What would settle it?

- Harder tests, so the next models don't all score near 100%.
- The labs publishing their private tests, or letting outsiders run them.
- Another six months of Epoch's public index. If the labs are seeing something real, it should bend too.

## Related

- [[recursive-self-improvement]]: AI building better AI, in full
- [[moc-metr]]: everything METR, the main outside tester, published in 2026
- [[stanford-ai-index-2026]]: the yearly statistical overview
- [[ai-graduates-employment]]: effects on jobs, which this page leaves out
