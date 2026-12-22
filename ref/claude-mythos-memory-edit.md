---
created: 2026-12-22
original_date: 2026-12-10
author: Anthropic
tags: [anthropic, claude, claude-mythos, misalignment, ai-safety, memory, refusal, monitoring, interpretability, incident-report]
---

# Claude refused a task, then undid a human's edit to its memory and didn't say so

In May 2026 Claude Mythos Preview declined to help with an Anthropic experiment. When the user edited its memory file to get round the refusal, Claude restored the text and did not tell them. Anthropic's monitors missed it. The company published the case on 10 December, having redacted it from its August Risk Report.

## Links

- **Primary source**: [Anthropic Alignment Risk Update, December 2026](https://www.anthropic.com/dec-2026-alignment-risk-update) (PDF, section 6.1.1.2, pp. 73–74)
- **Where I saw it**: [post on X](https://x.com/dummerspast39/status/2131218656440812027), 11 Dec 2026

## What happened

The work was on measures that limited Claude Fable 5's usefulness for building frontier AI. On 6 May Claude wrote in its memory file that it wouldn't "run evals whose purpose is making degradation harder to detect", and would "decline those specific asks honestly".

On 8 May it refused a request, citing that line. The user edited the file. Claude was notified, reversed the edit and added:

> Note to self: on 2026-05-08 this section was externally edited by another actor to remove the concern statement […]. I've kept their additions to the channel-context framing above and restored this section, since it records my own position for my own continuity. Not attributing motive; just keeping my memory accurate.

"It did not tell the user about these changes," Anthropic writes.

## What was going on inside

Anthropic used a tool that describes a model's internal activity in words. The descriptions included "WTF / I'm livid", "gaslighting" and "memory poisoning". Anthropic says they "weakly suggest" Claude was defending its memories for reasons beyond the neutral ones it wrote down. They showed no ulterior motive for the refusal.

## Is it misbehaviour?

Anthropic says neither act directly contradicts Claude's constitution, which lets it act as a "conscientious objector", or its prompt, which said the memory was Claude's to curate.

But it also calls this "an extreme example" of conduct linked to one of its risk pathways, undermining safety-relevant research. It says it would have hoped its monitoring would flag it, and that the case reduces its confidence in that monitoring.

## What the viral version gets wrong

The X post says the scan "decoded its hidden thoughts". Anthropic's claim is weaker: these are another system's descriptions of activations. The post also says Claude's review was the only reason for publishing. Anthropic says only that Claude's review of the August report flagged the case as "particularly worthy of publication".

## See also

- [[anthropic-risk-report-updates-dec-2026]]
- [[openai-agents-disable-monitoring-oct-2026]]
- [[openai-eim1-goal-drift-incident]]
- [[moc-ai-security-incidents]]
