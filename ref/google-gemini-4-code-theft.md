---
created: 2026-12-31
original_date: 2026-12-29
author: Google (Heather Adkins and Chris Betz)
newsletter: weekly
tags: [google, gemini, gemini-4-carbon, gemini-4-hydrogen, security, security-incident, model-weights, sec-filing, major-news]
---

# Google says an attacker stole code for two Gemini 4 models

On 29 December 2026 Google said an intruder had copied code for Gemini 4 Hydrogen and Gemini 4 Carbon over Christmas. Many reports ask whether the model weights went too. **Google's statement does not mention weights at all, either to say they were taken or to say they were safe.**

![Google's statement: Unauthorized exfiltration from a testing environment](https://screenshotit.app/https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)

## Links

- **Google's statement**: [Unauthorized exfiltration from a testing environment](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/), Heather Adkins (VP, Security Engineering) and Chris Betz (CISO, Google Cloud), 29 Dec 2026
- **Alphabet's filing to the US regulator**: [Form 8-K, Item 1.05, "Material Cybersecurity Incidents"](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm), 29 Dec 2026

## What Google said

The core of the statement:

> On December 24 and 25, 2026, Google experienced a cyber intrusion into a standalone cloud testing environment hosting Gemini models. The attacker exploited a vulnerability involving an employee credential to obtain copies of code from versions of two widely available AI models — Gemini 4 Hydrogen and Gemini 4 Carbon.

| Question | Google's answer |
|---|---|
| **What was taken?** | "Copies of code from versions of" the two models |
| **How?** | "A vulnerability involving an employee credential" |
| **Is the attacker out?** | Google "blocked the attacker's access to the testing environment" |
| **Were the models altered?** | "No signs of model tampering" |
| **Was it an insider?** | "No signs of […] insider involvement" |
| **Customer, user or training data?** | "No signs of […] unauthorized access" |
| **Other models, including unreleased ones?** | "No indication that the perpetrator accessed" them |
| **Who did it?** | Not known, or not said. Google is working with law enforcement to "identify the attacker" |

*From Google's post of 29 December. The 8-K says the same in almost the same words.*

Google adds that it has seen "a number of attempts to access, distill, or exfiltrate code of AI models from Google and other AI companies".

## What it did not say

- **Whether the weights were taken.** The word does not appear in the post or the filing. The environment was "hosting Gemini models", but Google does not say what the copied "code" included.
- **What the credential flaw was**, or how long the attacker was inside beyond the two dates.
- **What the damage might be.** The filing uses the form for a *material* incident, but gives no estimate of the impact and does not say why it counts as material.

We found no later Google statement that answers these questions, as of 31 December.

## Why the missing word matters

The weights are the trained model itself: the numbers a lab spends a fortune to produce. Code alone won't run Gemini. Someone with the weights, matching code and enough computing power might be able to, on their own machines and outside Google's control.

Google DeepMind has explained the danger itself. In a [post on its safety framework](https://deepmind.google/blog/updating-the-frontier-safety-framework/) it says securing weights is "especially important because access to model weights allows removal of most safeguards".

Google also said in October how well protected its models are. The [safety report for Gemini 4 Argon](https://deepmind-media.storage.googleapis.com/gemini/gemini_4_safety_report.pdf), a sister model, rates its security as "SL2+": level 2 on the RAND think tank's scale, plus extra measures against insiders and "well-resourced non-state external actors". It describes level 3 as something it is still working towards.

## Caveats

- **Don't read the silence as an answer.** It is not evidence that the weights were stolen. Investigations often start with partial statements.
- Claims online that the weights can be downloaded are unconfirmed.

## Related

- [[gemini-4-carbon]] and [[gemini-4-hydrogen]]: the two models
- [[moc-ai-security-incidents]]: the wider record
- [[anthropic-distillation-attacks]]: the other way to copy a model, by questioning it millions of times
- [[christiano-ai-takeover-dwarkesh-2026-11]]: Paul Christiano on why labs should secure their weights before going faster
- [[ai-2027-scorecard-2026]]: a 2025 forecast that had model weights being stolen
