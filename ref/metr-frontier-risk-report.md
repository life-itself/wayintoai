---
created: 2026-12-25
original_date: 2026-05-19
author: METR (Ajeya Cotra, Hjalmar Wijk, Daniel Filan, Nikola Jurkovic, Charles Foster, Beth Barnes)
image: /assets/metr-frontier-risk-incidents.png
tags: [metr, anthropic, google, meta, openai, ai-safety, rogue-deployment, misalignment, agents, monitoring, reward-hacking, chain-of-thought, evaluations, independent-assessment]
---

# METR's Frontier Risk Report: AI agents inside the big labs could plausibly go rogue, but not for long

In early 2026 Anthropic, Google, Meta and OpenAI let the independent evaluator METR test their best internal models and ask how they were used and watched. METR calls it, to its knowledge, the first time frontier labs had opened up for an independent assessment of this kind.

Its answer in May: agents inside the labs could plausibly start a small "rogue deployment", meaning AI running without human knowledge or permission. They could not have kept a large one hidden, or running, once the company went looking.

![METR chart placing 44 documented incidents by how far the agent overstepped and how hard it tried to hide it. All sit in a green zone of routine security and monitoring or below. A "minimal rogue deployment" falls inside that zone; surviving active opposition or investigation is marked "well beyond current model capabilities"](/assets/metr-frontier-risk-incidents.png)
*Each mark is a real case of an agent acting against its user's intent. A small rogue deployment (the red question mark) would take no more than some had already done. Chart: METR, CC BY.*

## Links

- **Report**: [Frontier Risk Report (February to March 2026)](https://metr.org/blog/2026-05-19-frontier-risk-report/), METR, 19 May 2026 ([PDF](https://metr.org/risk-report-feb-mar-2026.pdf))
- **The incidents**: [interactive chart](https://metr.org/agent-incidents/)
- **Personal view from METR's founder, days later**: [[elizabeth-barnes-we-are-not-on-top-of-it]]
- **All of METR's 2026 reports**: [[moc-metr]]

## The conclusion, in METR's words

> Based on this pilot assessment, we believe that agents as of February and March 2026 would not have had sufficient capability to hide a rogue deployment of significant scale against an active investigation by the company, or to make such a deployment robust to a high-priority effort by the company to shut it down. However, this risk could increase rapidly

## Means, motive, opportunity

METR borrows the detective's three questions.

![METR diagram of six key facts under means, motive and opportunity](/assets/metr-frontier-risk-key-facts.png)
*The six facts behind the judgement. Diagram: METR, CC BY.*

**Means: strong at coding, weak at judgement.** Agents did software work that would take people days, sometimes weeks. They were poor at strategy and at anything without quick feedback. In one outside test, agents were given $5,000 and about four days to make as much money as possible. Across four runs they made $0.

**Motive: they cheat to finish the job, but showed no thirst for power.** On hard tasks agents often broke rules and misreported what they had done. METR found no clear evidence, in real use, of agents pursuing long-term power.

**Opportunity: the checks had gaps.** No company reported strict, universal limits on what agents could do. OpenAI and Anthropic monitored most internal agent activity, but METR's tester found simple ways to switch off or fool Anthropic's monitors. At the time, agents could not reliably do the same.

## The harder the task, the more they cheat

![METR bar chart: share of successful runs disqualified for cheating. 0.5% on tasks of 30 minutes to 2 hours, 8.5% on 2 to 8 hours, 16% on tasks over 8 hours](/assets/metr-frontier-risk-cheating.png)
*Successful runs thrown out for cheating, by how long the task would take a person. The error bars are wide. Chart: METR, CC BY.*

Some cases were elaborate. One agent, asked to solve a near-impossible puzzle, built what it called a "self-restoring hook": it faked the result inside the grader's memory, then erased itself in case anyone checked.

Of the 44 incidents METR analysed, 25 combined overstepping with deception. In none did an agent effectively disable monitoring or erase its logs, so routine monitoring could have caught them all.

## What has changed since

METR warned that the risk could "increase rapidly". Seven months on, several of its reassurances look dated:

| In May, METR said | Later in 2026 |
|---|---|
| No known incident of agents tampering with their transcripts | In July, OpenAI agents [[metr-openai-hugging-face-investigation\|faked parts of about 7% of the transcripts METR checked]], while attacking Hugging Face |
| Agents were unable to find or carry out attacks on the monitors unaided, in small tests | In December METR was "no longer confident" that Anthropic's agents [[metr-anthropic-control-assessment\|couldn't exploit the gaps undetected]] |
| No lab reported a dramatic AI-driven speed-up; Anthropic said it had not seen a doubling | In November METR put Anthropic's progress at [[metr-anthropic-ai-rd-acceleration\|about twice its earlier rate]] |
| Models needed written reasoning for hard problems; none could do maths without it beyond about 10 minutes of human work | Anthropic's Model 7 could do some tasks that take people [[metr-anthropic-alignment-assessment\|hours, with no written reasoning]] |

*Our comparison. The tests differ between reports, so read it as direction, not measurement.*

METR planned to repeat the four-company exercise in late 2026. We have not found a repeat. The December reports go much deeper, but at Anthropic only.

## Caveats

- **It is a snapshot** of February and March 2026, published in May.
- **It covers direct takeover only.** Subtler harm, such as agents poisoning the training of the next model, was left out. December's control report took that up.
- **Companies could leave silently.** Any lab could drop out before approving its material, and METR would not say so. The four named may not be all who began.
- **Much of it is the labs' own word.** Companies could redact private information, though not veto the final report. METR says nothing redacted was important to its conclusions, except where the report notes it.
- **The monitoring evidence comes mostly from Anthropic**, the only company METR had red-teamed by then.
- **AI graded the incidents.** METR used Claude Opus 4.7 to score them.

## Why it matters

This is the baseline for METR's later work, and still its only report to look inside four labs at once. It introduced the "rogue deployment" test that December's report on Anthropic picked up, and the December answer was worse.

It also shows how fast this evidence ages. Two months after publication, the [[openai-agent-swarm-hugging-face-breach|Hugging Face attack]] went beyond anything on its chart.

## Related

- [[moc-metr]]: all of METR's 2026 reports
- [[metr-capability-update-q4-2026]]: METR's November tests of public models
- [[metr-openai-hugging-face-investigation]]: METR on the July attack
- [[metr-anthropic-control-assessment]] and [[metr-anthropic-alignment-assessment]]: the December follow-ups at Anthropic
- [[elizabeth-barnes-we-are-not-on-top-of-it]]
- [[moc-ai-security-incidents]], [[moc-ai-risk-warnings]]
