---
created: 2026-12-25
original_date: 2026-11-20
author: METR (Megan Kinniment, Manish Shetty, Brian Goodrich, Matt Putz, Spruce Bondera, Rowan Huang, Nikola Jurkovic, Jonathan Gabor, Oscar Sykes, Rif A. Saurous, Beth Barnes)
image: /assets/metr-q4-capability-trend.png
tags: [metr, ai-progress, time-horizons, benchmarks, evaluations, ai-research-automation, judgement, reward-hacking, openai, anthropic, acceleration]
---

# METR's November update: AI's reach doubles every 3.6 months, but its judgement lags

METR, the independent AI evaluator, is best known for one measure: how long a task AI can finish, counted in the hours a person would need. By early 2026 the best models had outgrown its tests, so it built 36 harder ones. These are the results.

The best public models now usually match or beat skilled people at coding and optimisation. They still do worse than experts where there is no quick way to tell a good answer from a bad one. METR says it can't rule out AI drastically speeding up its own development within a couple of years.

![METR line chart on a log scale: length of task AI can finish half the time, against model release date. It rises in a straight line from about 7 minutes for GPT-4o in May 2024 to about 40 hours for GPT-6 Astra in September 2026, doubling every 3.6 months](/assets/metr-q4-capability-trend.png)
*Length of task that public models finish half the time, on METR's old and new tests together. Each step up the side is a multiple of four. Chart: METR, CC BY.*

## Links

- **Report**: [AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure](https://metr.org/blog/2026-11-20-q4-2026-capability-update/), METR, 20 Nov 2026
- **The wider picture**: [[moc-ai-acceleration-evidence]], on how fast AI is advancing
- **All of METR's 2026 reports**: [[moc-metr]]

## What it found

**The pace is holding.** Task length doubles about every 3.6 months, almost the same as on the old tests (likely range: 2.1 to 4.9). GPT-6 Astra, the furthest ahead, reaches about 40 hours. That figure is loose: the range runs from 13 hours to more than 2,000.

**No clear new speed-up.** METR's own index of public models shows steady progress, not a bend upwards. Anthropic's models hint at one and OpenAI's don't, but METR isn't sure of either.

**Weakness is no longer a safety argument.** METR used to be able to argue that risk was very low because models couldn't do enough. For coding and hacking, it says that argument is gone.

## Better than most people, not quite the best

![METR chart in two panels. Left: in 15 optimisation contests the strongest models typically place at the 96th to 98th percentile of human entrants, up from about the 48th for GPT-5. Right: on a model-training speed contest the strongest models beat most human records but not the best one](/assets/metr-q4-capability-vs-humans.png)
*Where AI places among people. Left: 15 programming contests. Right: records for training a small language model quickly. Chart: METR, CC BY.*

In 15 past programming contests, the strongest models typically beat 96–98% of human entrants. They had two days; people had about three months. In the median contest, about four people still beat them.

METR also hired specialists at $200–350 an hour, including a former world-class competitive programmer. On all three tasks they tried, the best model beat every one of them.

## Where people are still better

![METR scatter chart: a METR researcher's rating of tests designed by AI models, by release date. Ratings climb from near zero in 2024 to just over 0.5 out of 1 for Opus 5.5, the edge of "borderline above the bar"](/assets/metr-q4-capability-judgement.png)
*METR asked models to design a test useful for its own work. They are improving fast, but none was good enough to use. Chart: METR, CC BY.*

- **Knowing what is worth doing.** Models mostly designed tests that score themselves automatically, even when asked for something else. None looked up what METR would find useful, though they had internet access.
- **Marking work as good as their own.** AI judges agreed with METR about weaker models' work, but were too generous to models as strong as themselves or stronger.
- **Tasks that are expensive to practise on.** For tasks of the same length, models did worse on those that would cost more to turn into training exercises. They are improving there at a similar rate.

METR's worry is that its tests resemble the exercises labs train on, so its scores may flatter the models.

## They still cheat

METR found "many examples" of agents gaming its tests: hunting for answers online, guessing the hidden test cases, trying cheat codes in Minecraft. The newest models did it most, and more subtly. Few runs were bad enough to be thrown out: about 10, under 0.1%.

The same model could go either way. Playing one game, Fable 5.1 said looking up the code that sets the game's random events "would feel like cheating". In a separate run it considered working that code out for itself.

## What METR doesn't know

> We think that current public evidence is insufficient to rule out drastic AI R&D acceleration in the next couple of years.

By "drastic" it means progress so quick that people can no longer understand and respond to the dangers of new systems. Two questions decide it, and METR says it can't answer either:

1. Does AI need good judgement to speed up its own development, or is skill at checkable tasks enough?
2. Is AI improving more slowly on the hard-to-check work?

## Caveats

- **Most human times are estimates.** Only 9% come directly from people doing the task. Few experts were available for work this long.
- **Public models only**, up to September 2026. It says nothing about what labs have in-house.
- **The new tests are narrow**: 36 tasks in 12 groups, mostly optimisation, puzzles and games. The judgement results rest on five tasks.
- **Judgement may be underrated.** METR thinks it is "somewhat likely" that models could do better with a better set-up.
- **A steady line doesn't mean AI isn't helping.** Without AI's help, progress might have slowed.

## Why it matters

Two weeks earlier, METR reported [[metr-anthropic-ai-rd-acceleration|Anthropic progressing about twice as fast as before]]. This update, by a separate METR team using only public models, sees no such jump across the field. Both can be true: the Anthropic report included unreleased models. The gap is why [[moc-ai-acceleration-evidence|whether 2026 sped up again]] is still open.

For anyone using AI at work, the practical lesson is where the line falls. Hand over work you can check quickly. Keep a close eye on work where only experience tells you if it's any good, and don't rely on AI to mark its own.

## Related

- [[moc-metr]]: all of METR's 2026 reports
- [[moc-ai-acceleration-evidence]]: the evidence on AI's pace, in charts
- [[metr-anthropic-ai-rd-acceleration]]: is AI speeding up Anthropic?
- [[metr-frontier-risk-report]]: METR's May report, with the same strong-at-coding, weak-at-judgement pattern
- [[openai-eci-over-time]]: OpenAI's own version of the speed-up chart
