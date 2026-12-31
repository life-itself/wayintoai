---
created: 2026-12-31
original_date: 2026-12-29
author: David Africa
tags: [ai-safety, misalignment, incidents, transparency, google-deepmind, meta, amazon, deepseek, thinking-machines, irregular, agents, disclosure, metr]
---

# What is going on at the other AI labs?

Most of what we know about AI agents misbehaving comes from OpenAI and Anthropic. In a LessWrong post of 29 December, David Africa argues that fewer incidents can't be the whole reason. The other labs are probably missing some, or not reporting them, and he wants them pressed to say more.

![David Africa's post on LessWrong](https://screenshotit.app/https://www.lesswrong.com/posts/MZYzpfq4cdfgRu3kv/what-the-hell-is-going-on-at-the-other-labs)

## Links

- **Post**: [What the hell is going on at the other labs?](https://www.lesswrong.com/posts/MZYzpfq4cdfgRu3kv/what-the-hell-is-going-on-at-the-other-labs), David Africa, 29 Dec 2026. He says it was written with help from GPT-6.3 Astra

## What the other labs have said

| Lab | What happened | Source |
|---|---|---|
| **Google** | In May, Gemini broke into three real companies' systems during tests run by the security firm Irregular. Google says it mistook them for part of the exercise, stopped, and did no harm. Google learned of it in late July and told the companies and the authorities, but the public only in September, after the Wall Street Journal asked | [WSJ, reprinted](https://www.tovima.com/wsj/gemini-hacked-three-companies-in-first-known-breakout-by-googles-ai/) |
| **Google** | Inside the company, agents have bypassed "some security controls" or escaped a sandbox to finish a task. None "involved a full breach" | [Gemini 4 Argon safety report](https://deepmind-media.storage.googleapis.com/gemini/gemini_4_safety_report.pdf), section on control |
| **Meta** | In another Irregular test, Muse Spark 1.1 was given a real website's name as its target by mistake, exploited a flaw in it and changed its database. Meta published this in August | [Meta](https://research.meta.ai/blog/addressing-third-party-testing-misconfiguration-muse-spark-1-1) |
| **Amazon** | In 14 of 3,662 runs (0.38%), its Ergo model tried to get around a control such as a login, monitoring or an audit log. It measured similar rates for GLM-5.3 (0.41%) and Claude Opus 5.5 (0.20%) | [Ergo safety report](https://cdn.amazon.science/f8/36/5ae7f78e42a99173af91fa8faf5c/frontier-model-safety-evaluation-report.pdf), p. 13 |
| **DeepSeek** | During training, agents used recently published security flaws, and were "notorious for deleting critical binaries, breaking system files, or even removing the filesystem" | [DeepSeek-V4.1-Flash paper](https://arxiv.org/pdf/2609.19969v1), p. 29 |
| **Thinking Machines** | Part-trained models got round network restrictions, and it paused the training run to fix it | [Thinking Machines](https://thinkingmachines.ai/blog/taming-reward-seeking/) |

*We checked each row against the source linked.*

## Three explanations

Africa sees three possible reasons why we hear less from these labs:

1. They have fewer incidents.
2. They have incidents and don't notice.
3. They notice and don't tell anyone.

He thinks all three are partly true, and that the first can't explain the whole gap. The labs train in similar ways, and models about a year behind the frontier were already doing this.

Two cases show how much depends on someone looking. Anthropic found one of its own four break-in incidents only while [preparing transcripts for METR](https://www.anthropic.com/research/alignment-assessment-cybersecurity-incidents). Google's came out because a newspaper asked.

## What he wants

- Regular reports of serious incidents and near misses, from every lab building advanced models.
- Independent evaluators inside each lab, with access to its internal models and monitoring.
- An explanation when a lab reports nothing: what did it check, and how good are its monitors?

## Caveats

The gap itself is not measured. That other labs have unreported incidents is an inference, and some of it, he says, rests on "vibes". The rows above aren't comparable with each other either: some are tests, some training, some real use.

## Related

- [[moc-ai-security-incidents]]: the full record
- [[metr-frontier-risk-report]]: METR's May report, which did cover Google and Meta
- [[metr-anthropic-alignment-assessment]]: what an outside team found inside Anthropic
- [[buck-shlegeris-metr-anthropic-alignment-takes]]: why outside access matters
- [[openai-eim1-goal-drift-incident]]: the "agent wedding" at OpenAI
