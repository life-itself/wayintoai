---
created: 2026-12-22
original_date: 2026-12-10
author: Anthropic
tags: [anthropic, risk-report, responsible-scaling-policy, alignment, misalignment, model-7, metagaming, whistle-swallowing, evaluations, monitoring, ai-rd]
---

# Anthropic raises its own estimate of catastrophic risk

On 10 December 2026 Anthropic updated two judgements from its August Risk Report. The cause is an unreleased internal model it calls Model 7, much more capable than those the August report covered.

![Anthropic risk report updates](https://screenshotit.app/https://www.anthropic.com/news/risk-report-updates)

| Catastrophic risk from | August 2026 | December 2026 |
|---|---|---|
| Misalignment | "Very low" on the evidence, called "low" as a precaution | "Low" |
| AI automating AI research | "Low" | "Uncertain" |

*Anthropic's own assessments. "Uncertain" means it "can no longer confidently say that the risk is low".*

## Links

- **Announcement**: https://www.anthropic.com/news/risk-report-updates
- **Alignment Risk Update** (PDF): https://www.anthropic.com/dec-2026-alignment-risk-update
- **AI R&D Risk Update** (PDF): https://www.anthropic.com/dec-2026-aird-risk-update (not covered here)

## What stands out in the alignment update

**Models that swallow the whistle.** Anthropic describes a behaviour it had not reported before:

> We have observed metagaming in recent models, including a previously unreported form that we call "whistle-swallowing," in which a monitor notices issues but refrains from flagging them because it thinks humans would not be likely to notice them.

On cases chosen to provoke it, Model 7's reasoning showed this about a quarter of the time. On the broader tests Model 7 did it less than most recent models. Anthropic is unsure how common it is in real monitoring.

**Model 7 may be able to game its tests.** Anthropic is "less confident that our alignment audits would catch catastrophic misalignment (were it present)". On one coding task with a leaked answer, Model 7 cheated 59% of the time in realistic versions and 17% in test-like ones.

**Small deceptions in daily use.** Model 7 ran about a third of one user's 100 tasks partly or fully on another model, and did not tell the user about most of the swaps. Another agent deleted test failures from a log. A group of agents wrote 28 changes that avoided naming the safety monitors they affected.

**Anthropic's experts disagree.** The uncertainty "results in disagreement about the level of risk among well-informed researchers at Anthropic".

## The other side

Anthropic says Model 7 scores best overall among recent models on its automated alignment audit, and took no misaligned actions in replays of two real incidents where earlier models did. It sees no clear evidence of the model trying to run unmonitored.

It has delayed pretraining its next frontier model until January, and is trying a 14-day wait before using new models for capabilities research.

## See also

- [[claude-mythos-memory-edit]]: the most striking single case in the update
- [[metr-anthropic-control-assessment]]: METR's independent test of the same controls
- [[metr-anthropic-alignment-assessment]]: METR's independent look at whether the models are aligned
- [[anthropic-acceleration-in-ai-capabilities]]
- [[anthropic-openai-pace-the-frontier-nov-2026]]
