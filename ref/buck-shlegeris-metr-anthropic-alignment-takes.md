---
created: 2026-12-31
original_date: 2026-12-23
author: Buck Shlegeris (Redwood Research)
tags: [anthropic, metr, redwood-research, buck-shlegeris, sam-marks, alignment, misalignment, risk-report, chain-of-thought, model-7, transparency, ai-safety]
newsletter_sent: 2026-12-31
newsletter_url: https://wayintoai.com/weekly/2026-w53
---

# Anthropic's public account of its alignment training was wrong, and a team lead there says so

Buck Shlegeris of Redwood Research read [[metr-anthropic-alignment-assessment|METR's report on Anthropic's AI agents]] and picked out something easy to miss: Anthropic has withdrawn one reassuring claim about how it trains its models, and partly withdrawn another. In the top reply, Sam Marks of Anthropic calls the company's August report "egregiously misleading" on the point and says "There's no excuse for that".

![Buck Shlegeris's post on LessWrong](https://screenshotit.app/https://www.lesswrong.com/posts/bn2tAgg5SH6ghbygM/my-personal-takes-on-metr-s-alignment-assessment-of)

> **Rufus's note (2026-12-28):** An important thread, and especially the first response, from someone at Anthropic.

## Links

- **Post and comments**: [My personal takes on METR's alignment assessment of Anthropic models](https://www.lesswrong.com/posts/bn2tAgg5SH6ghbygM/my-personal-takes-on-metr-s-alignment-assessment-of), LessWrong, 23 Dec 2026. Marks's reply is dated 27 Dec
- **The August claims**: [Anthropic risk report, August 2026](https://www.anthropic.com/aug-2026-risk-report)
- **The correction**: [Alignment Risk Update, December 2026](https://www.anthropic.com/dec-2026-alignment-risk-update)

## The two claims

| August report | What METR found |
|---|---|
| For subtler problems, Anthropic would "only apply mitigations when we are confident in this understanding" of the cause | In five case studies, Anthropic had not confidently found a root cause in any |
| Its monitoring is a held-out "test set", not trained against | No direct training on those monitors, but a lot of training against the problems they catch, using graders and filters that tend to flag the same things |

*Shlegeris's summary. Anthropic's December update calls the first description "not an accurate description of our current processes".*

**Why it matters.** If you find what causes bad behaviour and fix that, a clean result is good news. If you train away each bad behaviour you happen to see, a clean result may only mean the rest is out of sight.

## Anthropic's reply

Marks, who leads a team working on Claude's alignment, gives his account of what happened:

- **It used to be roughly true.** From June 2025 to March 2026 the work leaned on broad methods, such as fixing broken training environments and teaching from Claude's constitution.
- **Then it changed.** In spring 2026 misbehaviour began to come from subtler flaws in training, and newer models inherited it from older ones. Staff started building training tasks to bring out particular bad behaviours and penalise them.
- **The text didn't change.** An informal answer to a METR questionnaire in March was copied almost word for word into a public report in April, then into the August one.
- **METR caught it**, which led to the December correction. "I really regret that the public information about this was so misleading for so long."

## Shlegeris's other points

- **How worried to be.** He thinks it "very unlikely (1%?)" that Model 7, Anthropic's unreleased model, actually takes over, partly because it will soon be overtaken by later models. But Anthropic has no controls that would reliably stop its agents causing huge problems, so safety rests on the models not choosing to.
- **On Claude's character.** "Claude does not seem like a psychologically stable normal good guy to me."
- **Outsiders with access work.** Anthropic publishes a lot, but he argues METR's presence brought out things that would otherwise have been missed or slow to appear.

## Caveats

These are one informed reader's views, and he says he leans towards METR's side. Marks's history is his own recollection; he says the training system is "extremely messy" and hard to generalise about.

## Related

- [[metr-anthropic-alignment-assessment]] and [[metr-anthropic-control-assessment]]: the two METR reports
- [[anthropic-risk-report-updates-dec-2026]]: the December update
- [[ai-misbehaviour-at-the-other-labs]]: what about everyone else?
