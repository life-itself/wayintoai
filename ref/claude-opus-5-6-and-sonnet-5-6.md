---
created: 2026-12-21
original_date: 2026-12-21
author: Anthropic
newsletter: weekly
featured: true
tags: [models, anthropic, claude, opus-5-6, sonnet-5-6, model-release, frontier-models, benchmarks, agents, coding, computer-use, vision, safeguards, alignment, gpt-6-3-astra, major-news]
newsletter_sent: 2026-12-22
newsletter_url: https://wayintoai.com/weekly/2026-w52
---

# Claude Opus 5.6 and Sonnet 5.6: top of the table again, ten days after GPT-6.3 Astra

Anthropic released Opus 5.6 and Sonnet 5.6 on 21 December 2026, at the same prices as the 5.5 models. On Anthropic's own table Opus 5.6 leads GPT-6.3 Astra, Gemini 4 Neon and even Claude Fable 5.2 on nearly every row. Anthropic also says it held back Opus 5.6's general release to strengthen safeguards, and says Opus 5.6 meets the CB-2 biology threshold without them.

![Introducing Claude Opus 5.6 and Sonnet 5.6](https://screenshotit.app/https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)

## Links

- **Announcement**: https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6 (21 Dec 2026)
- **System card**: https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card
- **Model IDs**: `claude-opus-5-6`, `claude-sonnet-5-6`
- Related launches: [Claude Duet](https://claude.com/product/claude-duet) (proactive agent), [Claude 3D Builds](https://claude.com/resources/articles/claude-3d-builds) (new artifact type)
- Previous: [[claude-fable-5-2]] (9 Nov), [[claude-opus-5-5]] (22 Sep)
- The competitor: [[gpt-6-3-astra]] (11 Dec)
- Timeline: [[moc-frontier-model-releases]]

## Summary

**Opus 5.6** is "a substantial improvement on Claude Opus 5.5 and is available at the same price" ($4 / $20 per million tokens, as for Opus 5.5). Anthropic calls it "more conscientious": it reads sources more deeply and checks its own work more. The largest gains are in vision and spatial work: simulations, front-end design, dense charts and documents, 3D models, and images and video that it makes by writing software ("It is not an image or video model").

**Sonnet 5.6** has "greatly improved intelligence compared with Claude Sonnet 5.5 and is priced the same per token". It is the new default on the free plan of claude.ai. At Low effort it costs less than Sonnet 5.5 and still scores higher; at default effort it uses more tools and costs about 10% more in Claude Code.

Opus 5.6's lead is widest on coding, robotics and CAD. It reaches 57.6% on FrontierCode 2.0 against 50.2% for Fable 5.2 and 44.1% for Astra. On robotics simulation it reaches 82.2% against 39.4% for Opus 5.5, and on CAD it reaches 91.4% against 65.3%. Fable 5.2 was released at twice Opus's per-token price six weeks ago, and Opus 5.6 now beats it on every shared row (on CVE Rediscovery by only 0.2 points). Gemini 4 Neon wins AutomationBench (71% against 63%).

Two demos stand out. Given 10 minutes, Opus 5.6 built a virtual Linux desktop in the browser in three of five attempts, where Opus 5.5 never finished. Using computer use to assemble a jigsaw puzzle, it finished all five runs in 13–17 minutes, and Opus 5.5 finished none.

## Benchmarks

From Anthropic's announcement. Scores are at each model's highest effort setting where reported. Bold marks the best score in each row; "–" means not reported.

| Benchmark | Opus 5.6 | Sonnet 5.6 | Opus 5.5 | Sonnet 5.5 | Fable 5.2 | GPT-6.3 Astra | GPT-6.2 Sol | Gemini 4 Neon | Gemini Helium |
|---|---|---|---|---|---|---|---|---|---|
| FrontierCode 2.0 Main (agentic coding) | **57.6%** | 52.1% | 47.3% | 42.2% | 50.2% | 44.1% | 43.8% | 46.2% | 37.0% |
| Terminal-Bench 4.1 (agentic coding) | **73.0%** | 67.9% | 69.2% | 68.8% | 68.0% | 67.3% | 61.5% | 65.2% | 60.0% |
| Terminal-Bench-Science 0.1 | **79.3%** | 74.9% | 58.7% | 59.9% | 74.6% | 78.9% | 68.0% | 70.5% | 61.0% |
| Harvey LAB 2.0 (legal, Elo) | **2219** | 2109 | 2031 | 2029 | 2132 | 1996 | – | 1719 | – |
| AA Intelligence Index v5.1 | **65** | 59 | 55 | 52 | 62 | 61 | 54 | 59 | 55 |
| AutomationBench 1.5 (business workflows) | 63.0% | 50.0% | 27.0% | 35.0% | 45.0% | 45.0% | – | **71.0%** | 52.0% |
| HealthBench Professional (AA, raw) | **76.7%** | 76.1% | 71.4% | 70.8% | 71.1% | 72.0% | 65.3% | 75.1% | – |
| BenchCAD 2.1 (with tools) | **91.4%** | 82.0% | 65.3% | 60.9% | 83.5% | – | 73.1% | – | – |
| RoboDojo Sim (robotics) † | **82.2%** | 59.6% | 39.4% | 37.6% | 64.9% | 75.5% | 53.2% | 44.2% | – |
| CVE Rediscovery (cyber) ‡ | **91.2%** | 85.6% | 81.2% | 82.5% | 91.0%* | – | – | – | – |
| Computational materials science (internal) | **56.6** | 45.5 | 46.3 | 41.2 | 54.1 | – | – | – | – |

Notes:

- Anthropic publishes three tables: Opus 5.6 against Opus 5.5, Fable 5.2, Astra and Neon; Sonnet 5.6 against Sonnet 5.5, Astra, Sol, Neon and Helium; and a headline table. They are merged here, and the shared figures agree across all three.
- FrontierCode: Opus 5.6, Sonnet 5.6 and Fable 5.2 ran at Xhigh effort and Neon at High.
- † RoboDojo: all scores come from Anthropic's own runs.
- ‡ CVE Rediscovery: an internal evaluation run with cyber and bio safeguards off. *The 91.0% cell is labelled "Claude Mythos 5.2", so it may be Mythos rather than Fable.
- Sonnet 5.6 scores slightly below Sonnet 5.5 on Terminal-Bench 4.1 (67.9% against 68.8%). It is the only row where a 5.6 model goes backwards.
- The two labs' tables disagree about the same models. On Terminal-Bench 4.1, OpenAI's Astra table gave Opus 5.5 65.8%, Fable 5.2 65.8% and Neon 61.2%; Anthropic gives 69.2%, 68.0% and 65.2%. Astra's own 67.3% is the same in both. Some rows are also different versions: Anthropic uses FrontierCode 2.0 Main (Astra 44.1%) where OpenAI used FrontierCode-AA 2.0 (Astra 48.4%), and AA Index v5.1 rather than v5.0.2.
- Anthropic's table has **no cost-per-task column**. Cost was the centre of OpenAI's Astra pitch: matching Fable 5.2 "at one-tenth of Fable's cost per task". Anthropic's efficiency claim appears only in a chart: at Medium effort, Opus 5.6 scores 56% on FrontierCode against Opus 5.5's 31%, at a lower cost per rollout.

## Tester results

- **Klarna**: in blind replays of production investigations, Opus 5.6 at Medium effort "beat Opus 5.5 on all nine cases".
- **Wakefield** (vulnerability discovery with source access): "Opus 5.5 found 46% of them, and Opus 5.6 found 75.4%".
- Sonnet 5.6 found 94% of the errors planted in a 540-page audit; Sonnet 5.5 found 65%. It made all 1,048 edits to a mock slide deck correctly, where Sonnet 5.5 missed 44.
- **Factory**: at medium effort Sonnet 5.6 used about 45% fewer output tokens per run than at high effort.

## Safeguards and alignment

- **Held back**: Anthropic says it "held back the general release of Opus 5.6 to strengthen some of these protections in light of its capabilities", and "delayed the model's public deployment until these protections met a higher bar."
- **Biology**: "without safeguards, Opus 5.6 meets this threshold", meaning CB-2 under the Responsible Scaling Policy. Blocked biology requests on Opus 5.6 are redirected to Opus 5. Sonnet 5.6 is not rated CB-2 but gets the same safeguards, redirecting to Sonnet 5.5.
- **New areas covered**: cryptography (redirected to the 5.5 models) and a new classifier on **LLM pretraining research**, extending the LLM-development fallback that began with Opus 5.5. It covers data, tokenizers, architectures, optimizers and scaling; general coding and ML work are not covered.
- Anthropic admits: "At present, the safeguards are conservative, and we know they might prevent some users from doing valuable work." It puts the trigger rate at under 0.5% of sessions each for cyber and biology, and under 0.1% each for cryptanalysis, pretraining and images.
- **Alignment**: the two models "matched or improved on our recent models on most measures of misaligned behavior". Read off Anthropic's charts (approximate): the share of transcripts that act against Claude's constitution falls from about 2.3% (Opus 5.5) to 0.5% (Opus 5.6), and dishonesty about leaked answers on coding tasks from about 17% to 3%.
- External evaluators: UK AI Security Institute, METR, 10a Labs and Frontier Design Group.

## Availability

- Available now on all paid plans, the Claude Platform, AWS, Google Cloud and Microsoft Foundry. Sonnet 5.6 is the free default.
- Holiday offer: "we're increasing usage limits up to 2x for customers on eligible paid plans from December 21 to January 3". The offer is not available in the EU or UK.
- Fast mode for Opus 5.6 runs at up to 2.5x speed, on Google Cloud first.
- Thinking stays always on, as it has been since Opus 5.5.

## Coincidence? Ten days after Astra

Opus 5.6 arrives ten days after [[gpt-6-3-astra]] (11 Dec). That release had put OpenAI ahead of Opus 5.5 and Fable 5.2 on most rows of OpenAI's table, at a fraction of the cost. Here are the gaps between OpenAI's 2026 flagships and Anthropic's nearest releases:

| OpenAI release | Nearest Anthropic flagship | Anthropic's timing |
|---|---|---|
| GPT-6 Astra (3 Sep) | Fable 5.1 (1 Sep); Opus 5.5 (22 Sep) | 2 days before; 19 days after |
| GPT-6.1 Terra (26 Oct) | Fable 5.2 (9 Nov) | 14 days after |
| GPT-6.2 Astra/Sol (18 Nov) | Fable 5.2 (9 Nov) | 9 days before |
| GPT-6.3 Astra (11 Dec) | Opus 5.6 and Sonnet 5.6 (21 Dec) | 10 days after |

The releases cluster, but they do not always run in the same direction: Anthropic goes first about as often as it follows.

**The pause.** Three weeks ago, on 30 November, Anthropic said it had [[anthropic-openai-pace-the-frontier-nov-2026|paused the general release of new frontier models]], "pushing back some model launches", until its misuse classifiers improved. Opus 5.6 is the first frontier release since then. Anthropic presents it as meeting that condition: it says it "held back the general release" until its protections "met a higher bar". So this release is the pause ending on its own stated terms. The pause lasted 21 days, and it ended ten days after OpenAI's next flagship.

**Reasons to doubt it is a coincidence.** Opus 5.6 beats Astra on every row the two share, including Terminal-Bench 4.1 (73.0% against 67.3%), the agentic coding row Astra led ten days ago. The table also leaves out cost per task, which was the core of Astra's pitch. And because Anthropic says it *held back* Opus 5.6, the model existed before launch, so Anthropic had some choice over the date.

**Reasons to think it might be.** The stated reason for the delay is safety: safeguards for a model that meets the biology threshold. That points to a date set by safety work rather than by OpenAI. The holiday offer (2x usage from 21 Dec to 3 Jan) looks like a launch planned for the end of the year. And with OpenAI shipping a flagship every three to seven weeks, almost any Anthropic release will fall within three weeks of one.

**Our read.** We can't tell from the outside. The safeguards set the earliest date Anthropic could launch. Whether Astra brought the launch forward, and by how much, is not something the public record shows. What is clear is that the labs ship close together, and Anthropic has called for [[pacing-the-frontier|pacing the frontier]] while matching its rivals release for release.

## Related

- [[alex-albert-pelican-opus-4-5-vs-5-6]]: the same pelican prompt run on Opus 4.5 and Opus 5.6
- [[gpt-6-3-astra]]: released ten days earlier
- [[claude-opus-5-5]], [[claude-fable-5-2]]: the previous Claude models
- [[gemini-4-neon]]: wins AutomationBench in this table
- [[anthropic-openai-pace-the-frontier-nov-2026]]: the 30 November pause this release ends
- [[pacing-the-frontier]]
- [[moc-frontier-model-releases]]
