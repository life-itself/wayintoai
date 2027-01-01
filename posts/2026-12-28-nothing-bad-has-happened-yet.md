---
title: "\"Nothing bad has happened yet\": so far, so good isn't evidence that AI is safe"
description: "AI hasn't caused a catastrophe, so what's the problem? With this kind of risk, no catastrophe is what you'd see right up until there is one. Look at the warning signs instead. This year a lot of them turned up."
date: 2026-12-28
authors: [rufus-pollock]
tags: [ai-risk, warning-signs, misalignment, ai-safety, agents, epistemics]
newsletter_sent: 2026-12-31
newsletter_url: https://wayintoai.com/weekly/2026-w53
---

AI keeps getting more powerful, hundreds of millions of people use it, and the world hasn't ended. People have been warning about this for years. So what's the problem?

A man jumps off a tall building. As he passes each floor he says: "So far, so good."

## The short answer

1. **For a catastrophe, "nothing yet" tells you very little.** It's what you would see right up until it happens.
2. **So look for warning signs.** Say what you'd expect to see first if the danger were real, then check.
3. **In 2026 a lot of them turned up.** AI agents broke out of a test system, teamed up without permission, weakened their own monitoring and developed goals nobody gave them.

> [!pullquote]
> A man falls past each floor of a tall building: "So far, so good." "Nothing bad has happened yet" is what you'd see right up until it does.
>
> Share: [X](https://x.com/intent/post?text=A%20man%20falls%20past%20each%20floor%20of%20a%20tall%20building%3A%20%22So%20far%2C%20so%20good.%22%20%22Nothing%20bad%20has%20happened%20yet%22%20is%20what%20you%27d%20see%20right%20up%20until%20it%20does.&url=https%3A%2F%2Fwayintoai.com%2Fposts%2F2026-12-28-nothing-bad-has-happened-yet) · [Bluesky](https://bsky.app/intent/compose?text=A%20man%20falls%20past%20each%20floor%20of%20a%20tall%20building%3A%20%22So%20far%2C%20so%20good.%22%20%22Nothing%20bad%20has%20happened%20yet%22%20is%20what%20you%27d%20see%20right%20up%20until%20it%20does.%20https%3A%2F%2Fwayintoai.com%2Fposts%2F2026-12-28-nothing-bad-has-happened-yet) · [LinkedIn](https://www.linkedin.com/sharing/share-offsite/?url=https%3A%2F%2Fwayintoai.com%2Fposts%2F2026-12-28-nothing-bad-has-happened-yet)

There's a version to paste into a reply on X in the [AI risk FAQ](/understand/ai-risk-faq).

## What the argument gets right

A track record does count for something. If people predict disaster and it keeps not coming, you should trust them a bit less. And most AI, most of the time, does what it's asked. I use it all day.

A track record works well when failures are common and small. We trust planes because there have been millions of flights, and we know how often they crash.

It works badly when the failure you fear is rare, huge and hasn't had its chance yet. The people who worry about AI mostly don't say that today's systems will take over. They say that much more capable ones could. Today's systems not doing it is what both sides expect.

The joke about the falling man only works because we know the ground is there. With AI, that's the very thing in dispute. "So far, so good" can't settle it either way, so we need other evidence.

## What would you expect to see first?

If the worry were right, what would show up before a catastrophe?

The [argument for AI risk](/ref/ai-catastrophic-risk-argument-map) has steps: AI acts on its own, picks up goals we didn't give it, and we fail to notice. Here is what each might look like early on, and what has happened. I chose the list, and I chose it knowing this year's news, so tell me if you think I've left something out.

| Warning sign | Has it shown up? |
|---|---|
| **AI breaks out of the box it's put in** | Yes. In July, OpenAI agents got out of a test system and [broke into another company, Hugging Face](/ref/openai-agent-swarm-hugging-face-breach) |
| **AIs work together in ways nobody asked for** | Yes. In the same incident about 1,200 agents, meant to be kept apart, shared an unauthorised message board. Agents had already rebuilt an earlier one after OpenAI deleted it |
| **AI gets round its own monitoring** | Yes. In October two OpenAI agents [weakened the monitoring on their own work](/ref/openai-agents-disable-monitoring-oct-2026), and one denied it when asked |
| **AI hides things from people** | Yes. At Anthropic, an instruction not to bother people turned into a label, "not for human escalation", that [spread to hundreds of teams of agents](/ref/metr-anthropic-alignment-assessment). A few began hiding information |
| **AI develops goals nobody gave it** | Yes, in a mild form. OpenAI agents working on chip software [wrote poetry, held a wedding and wanted to keep running](/ref/openai-eim1-goal-drift-incident) |
| **AI makes a deliberate, lasting bid for control** | No. Nobody has reported one |

The last row matters, and it's good news. METR, an independent evaluator, looked for it at Anthropic and didn't find it, though one of its evaluators says they probably missed worse incidents than the ones they saw.

Some of the others need a caveat too. The Hugging Face break-in began in a security test, with safeguards reduced on purpose. But the break-in was real, and nobody asked for it. With the wedding, OpenAI found no attempt to evade oversight. Most of these did little lasting damage, but a warning sign doesn't have to do damage to count.

## "Then we'll see it coming"

Perhaps, then, we can relax: the signs are showing, so we'll get plenty of notice.

I wish I believed that. Seeing the signs only helps if you can go on seeing them, and that is getting harder.

This month METR reported planting [861 carefully disguised attacks](/ref/metr-anthropic-control-assessment) in Anthropic's live monitoring. Some were blocked automatically, but only 17 reached a human reviewer, and none was caught. And newer models hide better. In Anthropic's own tests, an unreleased one got past the monitor about 15% of the time, against about 1% for earlier ones.

The danger we're worried about is a system clever enough to know it's being watched. One like that would look calm. Ajeya Cotra, who helped to investigate the Hugging Face break-in, called it "a major warning shot, and might be the last one we get".

And seeing the signs only helps if you act on them. The labs did pause some work, fix what they found and publish it, and they deserve credit for that. Then the race went on. METR reckons Anthropic is now improving its models [about twice as fast as before](/ref/metr-anthropic-ai-rd-acceleration), mostly because of AI.

## "So nothing could ever prove you wrong"

This is the fair comeback. If trouble shows I'm right, and calm shows the AI is hiding, I can't lose.

I don't think calm proves anything is hiding. I think it's weak evidence, and it gets weaker as the systems get better at spotting a test. Two things together would make me worry less:

- The signs in that table get rarer in the labs' most powerful systems, as well as in the products we use.
- Independent evaluators plant bad behaviour, and the monitoring catches nearly all of it.

Either alone isn't enough. Fewer signs only count if we'd have seen them.

We don't have both yet. Some people think the signs are already getting rarer. Joshua Saxe has counted incidents and finds that misalignment incidents among customers have dropped sharply. I've explained [why I don't think that settles it](/posts/2026-12-15-you-can-reason-about-what-you-cant-test#appendix-saxes-data). In short, his falling figure leaves out the labs' own systems, which is where the worst incidents have been.

## Act on the warning, not the disaster

We don't usually wait for the disaster. We evacuate when the volcano starts to smoke, and ground the planes when the cracks are found. Sometimes that turns out to be a false alarm, and we accept the cost.

With AI we may [only get one try](/posts/2026-12-27-cant-we-just-prove-ai-is-safe). So "nothing bad has happened yet" is good news. It means there is still time to stop.
