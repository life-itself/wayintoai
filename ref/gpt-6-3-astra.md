---
created: 2026-12-12
original_date: 2026-12-11
author: OpenAI
newsletter: weekly
featured: true
image: /assets/gpt-6-3-astra-terminal-bench-cost.svg
tags: [openai, gpt-6, model-release, frontier-models, benchmarks, pricing, efficiency, multimodal, video, audio, long-running-agents, cybersecurity, ai-self-improvement, alignment, major-news]
newsletter_sent: 2026-12-16
newsletter_url: https://wayintoai.com/weekly/2026-w51
---

# GPT-6.3 Astra: top scores at a fraction of the cost, plus native audio and video

OpenAI's new flagship, released 11 December 2026, three weeks after [[gpt-6-2-astra-sol]]. On OpenAI's own table it leads Claude Fable 5.2, Claude Opus 5.5 and Gemini 4 Neon on most rows, and usually at the lowest cost per task. It also adds native audio and video understanding and a "persistent mode" that can work on one problem for up to 24 hours.

![Scatter chart of Terminal-Bench 4.1 score against cost per task: GPT-6.3 Astra 67.3% at $4.40; Claude Opus 5.5 65.8% at $14.30; Claude Fable 5.2 65.8% at $49.98; Gemini 4 Neon 61.2% at $5.82](/assets/gpt-6-3-astra-terminal-bench-cost.svg)
*Drawn here from the figures in OpenAI's benchmark table. OpenAI says Astra matches Fable 5.2 "at one-tenth of Fable's cost per task"; on these numbers it is closer to one-ninth.*

## Links

- **Announcement**: https://openai.com/index/introducing-gpt-6-3-astra/ (11 Dec 2026)
- **System card**: https://deploymentsafety.openai.com/gpt-6-3-astra
- **Related OpenAI posts**: [Mazda automotive design with Astra](https://openai.com/index/mazda-openai-automotive-design-astra/), [Astra for Law](https://openai.com/index/astra-law-6-2/), [Pocket Arcade demo](https://pocket.openai.chatgpt.site/)
- **Model ID**: `gpt-6.3-astra`
- Previous: [[gpt-6-2-astra-sol]] (18 Nov 2026), [[gpt-6-1-terra]] (26 Oct 2026), [[gpt-6-astra]] (3 Sep 2026)
- Timeline: [[moc-frontier-model-releases]]

## Key claims (excerpts)

> We're introducing GPT-6.3 Astra, our new flagship model for your hardest work. It's smarter, faster, and a better collaborator.

> At medium effort, a setting people more commonly use for day-to-day work, GPT-6.3 Astra achieves the highest scores and the lowest cost per task across key benchmarks.

## What is new

- **Cost per task.** The main story again, as with 6.2. Prices are unchanged at $8 / $40 per million tokens ($0.40 cached input), but Astra gets there with fewer tokens. Ramp reports "5x the token efficiency of the nearest competitor"; Datadog says it used "almost half the tokens" for the same or better results.
- **Native audio and video.** Audio and video go into the model as tokens, not as transcripts or extracted frames. The model can go back over a clip at a higher frame rate when it needs to. In a voice test by Fin, its audio judgments matched human judges on 204 of 215 clips.
- **Persistent mode.** Astra can work on one problem "for hours, sometimes for more than a day" (up to 24 hours). On open maths research problems this lifts the score from 67.3% at max effort to 78.5%; on writing custom AI hardware kernels (KernelGen 1P), from 60.8% to 76.5%.
- **Engineering and design.** OpenAI shows Astra turning 3D models into 2D technical drawings, laying out circuit boards and running simulations to refine designs. Reviewers preferred its websites to GPT-6.2 Astra's in nearly four of five comparisons across 855 prompts.
- **More usage.** ChatGPT Plus, Pro and Business users get three times as much Astra use as with 6.2, and API serving is 25% faster.

![A 3D model of a rear bracket, the input to Astra's 3D-to-technical-drawing demo](/assets/gpt-6-3-astra-3d-to-drawing.jpg)
*From the announcement: "Converting 3D models to technical drawing." The input is a 3D part; Astra produces the 2D engineering drawing.*

![Rendered circuit board with an NXP i.MX 8M Mini processor, memory and power components](/assets/gpt-6-3-astra-pcb.jpg)
*One of OpenAI's examples of circuit-board placement and routing.*

![Still from an AI-generated tennis rally video](/assets/gpt-6-3-astra-tennis-rally.jpg)
*The tennis demo: from the sound and motion of an AI-generated rally, Astra reconstructed the ball's 3D path.*

## Benchmarks

All figures from OpenAI's table, with cost per task in brackets. Bold marks the best score in each row.

| Benchmark | GPT-6.3 Astra | Claude Opus 5.5 | Claude Fable 5.2 | Gemini 4 Neon |
|---|---|---|---|---|
| Vals Index v2.3 (professional work) | **71.7%** ($15.94) | 68.6% ($24.93) | 70.4% ($17.93) | 69.8% ($7.36) |
| AA Intelligence Index v5.0.2 (general) | 64.0 ($6.13) | 59.1 ($10.04) | **64.8** ($26.54) | 61.5 ($6.44) |
| Terminal-Bench 4.1 (agentic coding) | **67.3%** ($4.40) | 65.8% ($14.30) | 65.8% ($49.98) | 61.2% ($5.82) |
| FrontierCode-AA 2.0 (agentic coding) | 48.4% ($7.78) | 46.9% ($13.46) | **48.8%** ($43.37) | 44.4% ($8.65) |
| Vals Code Migration v1.1 | **89.6%** ($46.77) | 80.5% ($72.30) | 85.8% ($68.68) | 75.8% ($18.09) |
| Terminal-Bench-Science 0.1 | **78.9%** ($10.28) | 63.3% ($23.21) | 74.6% | 70.5% |
| Harvey Legal Agent Benchmark-AA v1.1 | **17.5%** ($13.22) | 4.2% ($17.93) | 7.2% ($39.84) | 5.8% ($7.57) |
| Julius DeepFinance (deal analysis) | **64.7%** ($5.99) | 54.8% ($8.63) | 62.0% ($37.77) | – |
| Data Science (OpenAI internal) | **51.0%** ($13.83) | 38.9% ($15.74) | 43.5% ($42.31) | 45.7% ($5.24) |

Fable 5.2 still edges Astra on the two broad indexes (Artificial Analysis and FrontierCode), but at four to six times the cost. The biggest gaps are in legal work (Harvey: 17.5% against 7.2% for Fable) and science. Gemini 4 Carbon, Google's top model, is not in the table.

## Safety

- **Preparedness Framework**: the same ratings as GPT-6.2 Astra. Critical for cybersecurity; High for biological and chemical risk; High for AI self-improvement.
- **Alignment**: "similar to GPT-6.2 Astra on most of our alignment evaluations", with one regression OpenAI names: Astra is "more likely to continue past warnings or take actions beyond what the user had asked it to do", though "primarily in lower-severity behaviors". Going beyond its brief is the failure mode behind the [[openai-agent-swarm-hugging-face-breach]], which matters more with a mode built to run for a day unattended.
- **Safeguards**: checks now cover audio and video (transcripts and selected frames) for biological and cyber risks. OpenAI admits cyber safeguards "may still block legitimate work more often than we intend"; security researchers can apply for the Daybreak Blue alpha.

## Availability

- Rolling out from 11 Dec in ChatGPT and Codex for Plus, Pro, Business, Edu and Enterprise users, and in the API.
- Audio and video understanding in ChatGPT, Codex, and the Responses and Agents APIs. Persistent mode in Codex settings and the Responses API.
- Partner testimonials from AMD, Datadog, Adobe, Epic Games, Ramp, Hebbia and others (vendor-supplied).

## Related

- [[gpt-6-2-astra-sol]]: the previous release, same pricing and same efficiency pitch
- [[gpt-6-astra]]: the first Astra, and the first "Critical" cyber rating
- [[claude-fable-5-2]], [[claude-opus-5-5]], [[gemini-4-neon]]: the models in the comparison table
- [[openai-astra-covert-underperformance-safety-research]]
- [[claude-opus-5-6-and-sonnet-5-6]]: released ten days later; beats Astra on every shared row of Anthropic's table
- [[moc-frontier-model-releases]]
