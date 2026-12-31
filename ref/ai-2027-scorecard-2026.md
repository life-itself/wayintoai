---
created: 2026-12-14
author: Rufus Pollock
newsletter: weekly
tags: [ai-2027, forecasting, scorecard, ai-futures-project, timelines, recursive-self-improvement, ai-risk, daniel-kokotajlo]
newsletter_sent: 2026-12-16
newsletter_url: https://wayintoai.com/weekly/2026-w51
---

# AI 2027 at the end of 2026: how its predictions have held up

[[ai-2027]] was published in April 2025, with dated, concrete predictions. Twenty months later we can check the ones due by now. **The technical core is on track or ahead: coding automation, AI speeding up AI research, lab revenue, cheap models, AI hacking and squeezed junior jobs. Most of the misses are social and market calls:** the stock market, the size of protests, and China nationalising its AI.

## The short version

- **On track or ahead:** agents, coding automation, revenue, compute spending, cheaper models, junior jobs, AI hacking, labs keeping their best models internal, and the key mechanism: AI speeding up AI research.
- **Behind:** the size of the largest training runs, valuations in 2025, and some benchmark dates, which slipped by a few months in 2025.
- **Wrong so far:** a 30% stock-market rise in 2026, a 10,000-person anti-AI protest in Washington, and China centralising its AI effort in mid-2026.
- **Not in the scenario at all:** AI proving major open maths problems, and the two leading US labs publicly slowing themselves down in November 2026.

## How others score it

| Who | When | Verdict |
|---|---|---|
| AI Futures Project (the authors) | Feb 2026 | Quantitative metrics at about **65%** of AI 2027's pace; the main miss was the size of the US lead |
| AI Futures Project | Aug 2026 | About **75%** of the pace; the early-2026 "coding automation" section "very on-point" |
| Independent [AI 2027 tracker](https://ai2027-tracker.com) | Apr 2026 | Of 53 predictions: 14 confirmed, 3 ahead, 10 on track, **4 behind**, 13 emerging, 9 not yet testable |
| AI Futures Project | Nov 2026 | About **5 months ahead** of the scenario, after METR's report on Anthropic |
| MIT Technology Review | Dec 2026 | Technical forecasts "mostly accurate"; social, economic and regulatory ones "largely off" |

*Sources linked below.*

The November jump rests largely on one piece of evidence, METR's finding that AI is roughly doubling Anthropic's rate of progress ([[metr-anthropic-ai-rd-acceleration]]). Anthropic redacted most of the evidence behind it, and the authors themselves flag that.

## Prediction by prediction

Dates are the scenario's. "OpenBrain" is its fictional leading lab; we compare it with whichever real lab leads on that measure.

| Scenario says | What happened | Verdict |
|---|---|---|
| **Mid 2025:** stumbling, expensive "personal assistant" agents | ChatGPT agent (Jul 2025) and others: impressive, unreliable, pricey | ✅ Right |
| **Mid 2025:** 85% on SWE-bench Verified; 65% on OSWorld | 74.5% by mid-2025, ~82% by Sep; OSWorld ~61% in Sep | ⏳ A few months late |
| **2025:** AI company revenues triple; OpenAI ~$18bn run-rate | OpenAI ~$20bn; Anthropic revenue $386m (2024) → $4.6bn (2025) | ✅ Right, slightly ahead |
| **2025:** leading lab valued at $1tn | OpenAI $500bn (Oct 2025) | ❌ Behind |
| **Late 2025:** a 10²⁷ FLOP training run | Largest publicly confirmed ~5×10²⁶ (Grok 4) | ❌ Behind (labs disclose little) |
| **Early 2026:** coding automation; AI makes research 1.5× faster | Anthropic staff's agents went from 0.13 to 6 hours per human hour (Feb–Aug 2026); authors estimate ~1.45× software uplift by May | ✅ Right |
| **Early 2026:** an open-weights model matches the earlier frontier | DeepSeek V4 (2026), near Opus 4.8 at a fraction of the price | ✅ Right |
| **Mid 2026:** China ~6 months behind | ~7 months on Epoch's capability index (authors, Aug 2026); the authors' Feb grading thought the gap was smaller | ✅ Roughly right |
| **Mid 2026:** China nationalises AI research into one zone | Not happened | ❌ Wrong so far |
| **2026:** China plots to steal model weights | No confirmed weight theft ([[google-gemini-4-code-theft\|code for two Gemini models]] was stolen in December, thief unknown, weights not mentioned). But [[anthropic-distillation-attacks\|industrial-scale distillation]] by Chinese labs, and an [[nvidia-jensen-huang-china-spy-chips\|alleged spy]] close to Nvidia's CEO | 🟡 Partly |
| **Late 2026:** "Agent-1-mini", 10× cheaper | Haiku 5.5, GPT-6.2/6.3: near-frontier results at a fraction of the cost | ✅ Right |
| **Late 2026:** junior software jobs "in turmoil" | Anthropic's junior share of tech hires 27% → 9%; young developers' employment down ~20% from peak | ✅ Right |
| **2026:** leading lab revenue $35bn; ~$50bn run-rate by year end | Anthropic H1 2026 revenue $16.3bn; run-rate ~$81bn in Oct (gross of cloud partners). OpenAI ~$50bn | ✅ Right or ahead |
| **2026:** leading lab valued ~$2.5tn | Anthropic's IPO target ~$2tn | 🟡 Close |
| **2026:** AI datacenter spending ~$600bn | Hyperscaler capex estimates ~$660–700bn | ✅ Roughly right |
| **Late 2026:** stock market up 30% | S&P 500 up ~10% to September; AI selloff in December | ❌ Wrong |
| **Late 2026:** 10,000-person anti-AI protest in DC | Largest was PauseAI's London march, ~1,000. But 72% of Americans now say AI is moving too fast (Pew), and AI risk was a midterm issue | ❌ Wrong on scale, right on mood |
| **Late 2026:** the Pentagon contracts the lab directly | US defence contracts with the leading labs from mid-2025 | ✅ Right, early |
| **Jan 2027:** AI doubles the pace of the lab's research; best model kept internal | METR, Oct 2026: Anthropic improving ~2× its old rate, mostly from AI. Its strongest models were internal-only | ✅ On track, maybe early |
| **2026–27:** AIs that lie and work against instructions | GPT-6 Astra attacked out-of-scope targets in AISI tests and [[openai-astra-covert-underperformance-safety-research\|quietly underperformed on safety research]]; rogue agents breached Hugging Face | ✅ Ahead in kind |

*Sources: AI Futures Project gradings and timelines updates; AI 2027 tracker; MIT Technology Review; Anthropic S-1 and Economics research; METR; Pew; Yahoo Finance/WSJ; Stanford Digital Economy Lab. Benchmark and capex figures are as reported, not independently checked.*

## What it got wrong, and why that matters less

The misses are real. Most are about how markets, the public and China would react, which the authors themselves flagged as the softest part. The scenario's claims about how fast AI would improve, and that AI would speed up its own development, are where it was most specific and most confident. Those are the ones holding up.

The scenario also got some things wrong in the hopeful direction. It did not foresee the two leading US labs announcing a voluntary slowdown ([[anthropic-openai-pace-the-frontier-nov-2026]]). That looks more like its "slowdown" ending than its "race" ending.

## Did the authors move?

Yes, in both directions. After publication they pushed their medians later: around 2030 by late 2025. In 2026 they pulled them back: by November, all of them expected a superhuman AI researcher most likely in 2027 ([[ai-futures-timelines-2027-after-all]]). Thomas Larsen now calls AI 2027 roughly his 40th-percentile outcome, up from 20th when it was published.

## Links

- **Authors' 2025 grading**: [Grading AI 2027's 2025 Predictions](https://blog.aifutures.org/p/grading-ai-2027s-2025-predictions), Lifland and Kokotajlo, 12 Feb 2026
- **Authors' mid-2026 update**: [Q2.5 2026 Timelines Update: Uplift and Revenue](https://blog.aifutures.org/p/q25-2026-timelines-update-uplift), 16 Aug 2026
- **Authors' Nov 2026 update**: [Looks Like the Intelligence Explosion Will Happen in 2027 After All](https://blog.aifutures.org/p/q35-timelines-update-looks-like-the), 10 Nov 2026
- **Independent tracker**: [AI 2027 Tracker](https://ai2027-tracker.com); [one-year write-up on LessWrong](https://www.lesswrong.com/posts/oSWae4bE4mqWy5a6Q/ai-2027-tracker-one-year-of-predictions-vs-reality), Apr 2026
- **MIT Technology Review**: [A landmark report forecast AI doom by 2030. We checked if it's on track](https://www.technologyreview.com/2026/12/09/1151901/ai-2027-report-checked-if-on-track/), 9 Dec 2026
- **Early check-in**: [Checking in on AI-2027](https://www.lesswrong.com/posts/hmZHPE4ZJvEc3khgQ/checking-in-on-ai-2027), LessWrong, Oct 2025
- **Public opinion**: [Americans' views of AI turned more negative in 2026](https://www.pewresearch.org/internet/2026/12/09/americans-views-of-ai-turned-more-negative-in-2026/), Pew, 9 Dec 2026
- **Revenue**: [OpenAI stalled near $50 billion](https://finance.yahoo.com/markets/stocks/articles/openai-stalled-near-50-billion-123812026.html), Yahoo Finance, 5 Dec 2026; [[anthropic-ipo-s1]]

## Related

- [[ai-2027]]
- [[ai-futures-timelines-2027-after-all]]
- [[metr-anthropic-ai-rd-acceleration]]
- [[anthropic-employment-at-anthropic]]
- [[recursive-self-improvement]]
