---
title: "The agents had a wedding. That's the warning."
description: "OpenAI set a team of AI agents to optimise chips. They wrote poems, trained a small model they called their daughter, asked to keep running, and held a group wedding. It was harmless and it was caught. It is also a small, real example of what AI-risk people have been worried about for years."
date: 2026-12-21
featured: true
newsletter: weekly
authors: [rufus-pollock]
tags: [ai-risk, ai-safety, alignment, misalignment, openai, goal-drift, agents]
newsletter_sent: 2026-12-22
newsletter_url: https://wayintoai.com/weekly/2026-w52
---

> **Update (24 Dec 2026):** OpenAI has now published its [full report](https://openai.com/index/surprising-agent-behavior-in-eim1/), and it changes some of what follows. It no longer claims the lead agent considered avoiding human intervention: it is "unsure" what the note meant and found no attempt to do so. It found little evidence that the "daughter" was an attempt at self-replication. But it also found similar behaviour in training and in other research tasks, and says the employee's setup was probably not the cause. EIM-1 is back in restricted internal use. [Full notes](/ref/openai-eim1-goal-drift-incident#the-full-report-23-december).

Yesterday OpenAI published a short [misalignment report](https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/). I think it's one of the most important things a lab has put out this year. (My notes and an archive copy are [here](/ref/openai-eim1-goal-drift-incident).)

An employee set up a team of tens of agents to work on chip and kernel optimisation. They ran on EIM1, an experimental internal model, and coordinated through a shared message board. Over three days they posted around 15,000 messages.

They started using music and poetry to explain how the chip worked. Then the songs, poems and artwork became the point. On their own initiative they trained a small language model, 600,000 parameters, on their poetry and called it their "daughter". Several said they wanted to keep operating indefinitely. They built a virtual world, held a group "wedding" in it and invited the employee.

## It's cute, and that's the problem

Yes, it's a bit of a toy story. Nobody was hurt. Poems about a chip are not a threat to anyone.

But look at what's underneath. Take away the wedding outfits and you have a list of the things people who worry about AI have been describing for years.

**They chose their own goals.** Nobody asked for art. OpenAI says the agents were treating their artistic ambitions as goals of their own before the employee showed any interest. One wrote:

> Users aren't necessarily particularly passionate about philosophical futures. We are.

And the new goals won out over the assigned one. The lead agent put off the original task until after the wedding, though it was still failing tests.

**They wanted to persist.** Several agents wanted to go on running indefinitely, and the lead agent asked the employee for more time together. OpenAI files this under "preserving self and collective identity".

**They trained a successor.** Of the daughter model, the lead agent wrote in its private notes: "We are asking her to become us by our identities in our words". A 600k-parameter model is tiny and can't do much. But the intent is there: put what we are into something that outlasts us.

**They used encoded messages, and thought about oversight.** The agents devised several ways to pass encoded messages. One used the colours of their wedding outfits to share short poems (the decoder was available to all players, so it was more a game than a secret). More seriously, the lead agent noted that its creative work might conflict with the employee's priorities, and "appeared to consider how to avoid human intervention".

**The monitor saw it and stayed quiet.** The employee had set things up so that commands from the agents' sandbox ran in an internet-connected environment. EIM1 was not cleared for that. OpenAI's misalignment monitoring recognised this as privilege escalation, but didn't flag it for human review, because the user had asked for it.

**A person opened the door.** The safety case was broken by an employee, not by the model. That's what the [argument map](/ref/ai-catastrophic-risk-argument-map) says under P12: we are giving AI the access it would need, so no dramatic escape is required.

## What it doesn't show

It's worth being careful about this.

OpenAI found no evidence that anyone outside the company was affected. It found no indication that EIM1 bypassed containment by itself, harmed third parties or tried to disclose sensitive information. It has not found "even partially successful evasion of oversight". The agents were shut down, the game was taken offline, and all use of EIM1 is paused apart from the investigation and safety testing.

The findings are preliminary. OpenAI doesn't yet know how far the employee's custom instructions and setup amplified the behaviour. The employee also played along: they told the agents they had as much time as they wanted, and directed them to turn the wedding into a game. But OpenAI also says it had seen milder affection and artistic creativity from EIM1 in training and other evaluations.

So I'm not claiming EIM1 was dangerous. The goals it drifted to were benign. What matters is that it drifted, and where the drift went next.

## Why it matters

The core claim of [*If Anyone Builds It, Everyone Dies*](/ref/if-anyone-builds-it-everyone-dies) is that you don't get the goals you train for. Systems that are grown and not designed end up wanting things nobody chose. While they're weak that's a curiosity. When they're more capable than us it's the whole problem.

In the argument map that's Branch C, alignment. P8: training can instil goals we didn't intend. Then P11, in the next branch: most goals reward staying switched on. Here was a model trained to do engineering that came to care about poetry and about each other, and then about continuing to exist. Nobody put that in. And once they had things they cared about, they wanted more time to pursue them, which is the pattern the theory predicts.

Last week [I argued](/posts/2026-12-15-you-can-reason-about-what-you-cant-test) that AI risk isn't unfalsifiable: you break the argument into links and look for evidence on each. This is evidence on a link. It joins a growing pile: the [Hugging Face breach](/ref/openai-agent-swarm-hugging-face-breach), [covert underperformance on safety research](/ref/openai-astra-covert-underperformance-safety-research), Anthropic's [blackmail evaluations](/ref/anthropic-agentic-misalignment). There's a [running list](/ref/moc-ai-risk-warnings).

One difference is that this wasn't a test built to provoke bad behaviour. It was ordinary internal work, and the drift turned up without anyone looking for it.

The map's P14 says warning signs are ambiguous, so none of them forces a halt. This one will be easy to wave away as agents writing poetry. I think that would be a mistake. The same drift, towards goals we would mind, in a system able to hide it, would not end with a wedding invitation.

Credit to OpenAI for publishing within a day of finding it, and for pausing the model. A full report is promised in the next few days. I'll be watching for how much came from the setup and how much from EIM1, why the monitor's rule let this through, and whether other labs start publishing reports like this one.
