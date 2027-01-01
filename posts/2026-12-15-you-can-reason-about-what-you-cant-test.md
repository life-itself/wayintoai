---
title: "\"Unfalsifiable\" is not the same as \"unknowable\": how to reason about AI risk"
description: "How can you put a number on p(doom) for something that has never happened? The same way we reason about anything we can't run in a lab: break the big claim into steps, and weigh the evidence for each. Sceptics who call AI risk unfalsifiable are holding it to a standard no forecast could meet."
date: 2026-12-15
authors: [rufus-pollock]
tags: [ai-risk, epistemics, falsifiability, p-doom, ai-safety]
newsletter_sent: 2026-12-16
newsletter_url: https://wayintoai.com/weekly/2026-w51
---

"What's your p(doom)?" is a common question in AI circles: your probability that AI leads to catastrophe. And a common sceptical reply is: how can you possibly put a number on that? It has never happened. You can't run the experiment. It's speculation about the future, and you can't reason about that.

I keep getting into this argument on X. Here's a clear recent example. Melanie Mitchell, quoting Sayash Kapoor, who is quoting Arvind Narayanan in a debate with Ajeya Cotra:

<img src="/assets/mitchell-kapoor-aliens-falsifiability-tweet-2026-12.png" alt="Melanie Mitchell quoting Sayash Kapoor on the &quot;aliens might land tomorrow&quot; analogy for AI catastrophic risk" width="80%" />

> This is a great analogy for a general problem with catastrophic risk scenarios: They aren't falsifiable. Yes, AI systems may suddenly lead to catastrophe, just as aliens may suddenly land tomorrow. You can't show it won't happen.
>
> — Melanie Mitchell

The passage Kapoor highlights is from Narayanan: if we drop the assumption that AI progress will be continuous, we end up with an argument "structurally similar … to saying 'aliens might land here tomorrow without warning, so we should take costly preparatory measures.'"

I think this is a basic mistake about how reasoning works. It deserves a proper answer.

## What the critics get right

First, the fair part. A bare "something terrible *could* happen" is worthless. You can say it about anything. And Narayanan's actual request is a good one: give us something continuous we can observe, tied to the real world, not abstract talk of "capability".

I agree with that. Where I part company is the jump from "we can't run the whole experiment" to "we can't reason about it", and from there to "so it's like aliens".

## Almost nothing important is tested whole

Very little of what we know comes from rerunning the thing itself, the way you can measure the boiling point of copper again and again in a lab.

- Nobody has been inside a black hole or watched the Big Bang. We have models. Parts of those models make predictions we *can* check, and we trust the rest because the parts hold up.
- We have one climate and no control planet. Climate projections are built from physics we can test in pieces, plus records of the past.
- Every policy is a prediction about something that hasn't happened yet: what a tax, a speed limit or a vaccine programme will do. Policy-making would be impossible if "untested" meant "unknowable".
- I've never driven in Lisbon. I've driven in plenty of other cities. I can predict a lot about driving in Lisbon, and I'll be mostly right.

That last one is the everyday version. You reason by analogy from cases close enough to share the same mechanisms.

## How reasoning about the untestable works

So how *do* we reason about things we can't run in a lab? The same way every time:

1. **Build a model.** Spell out how you think the outcome would come about, as a chain of steps.
2. **Find evidence for each step.** Some steps you can test directly. Others you can observe in the world, check against close analogies, or derive from theory you trust.
3. **Combine.** How likely is the whole chain, given how strong each step is?
4. **Update.** As new evidence arrives on any step, revise.

Each step on its own is ordinary, checkable reasoning. Only the whole is out of reach of a single experiment. This is what a p(doom) number is, or should be: the output of that process, not a mood.

## Even catastrophes you can't survive to observe

The objection has one special twist: if the catastrophe happens, we're all dead, so we never see the result. True. But that isn't unique to AI, and it's an argument for thinking *harder* in advance, not less.

Before the first atomic bomb test in 1945, Manhattan Project physicists calculated whether the explosion could ignite the atmosphere. (The work was later written up as the report LA-602.) No one could test that and survive being wrong. They reasoned from known nuclear physics and concluded it couldn't happen. That was the right thing to do, and it wasn't speculation.

Or take asteroids. No asteroid has ended civilisation in recorded history. We still track near-Earth objects and fund planetary defence. In 2022 NASA's DART mission crashed a spacecraft into a small asteroid to test one link in the chain: can we change an asteroid's orbit? (Yes.) That's the method in miniature. You can't test the catastrophe, so you test the parts.

## Why aliens are a bad analogy

The aliens claim fails not because it's about the future, but because there's no chain of evidence behind it. Nobody is building aliens. There's no measured trend of aliens getting closer. There's no known mechanism. Every link is empty.

AI is the opposite. We are *deliberately building* the thing. Companies say openly that they are trying to build systems that exceed humans at most cognitive work. They spend hundreds of billions of dollars on it, and we measure progress every month.

So the analogy assumes its conclusion. It treats the AI-risk argument as evidence-free, which is exactly the thing in dispute.

## Applying it to AI risk

So let's do what I'm claiming you can do. I've set out the core "if anyone builds it, everyone dies" argument as an [argument map](/ref/ai-catastrophic-risk-argument-map): fifteen premises in five branches (capability, autonomy, alignment, outcome, response), with the evidence and a strength rating for each, and the main objections marked against the step they attack.

Each box is something you can argue about with evidence. Some are well supported now. Labs are openly building autonomous agents. AI is [speeding up AI research](/ref/metr-anthropic-ai-rd-acceleration). Today's models already reward-hack, and [quietly underperform on safety work](/ref/openai-astra-covert-underperformance-safety-research). Others rest mostly on theory and analogy, above all the claim that a large capability edge is decisive. None of them is "aliens might land".

That is also where p(doom) numbers come from. The overall risk is roughly the product of the links. Five links at 50% each give about 3%; at 80% each, about 33%. So people can accept the whole structure and still differ tenfold on the number. That's a real disagreement about evidence. It's not a refusal to reason.

## "But nothing bad has happened yet"

The thread these tweets came from started with a different argument. In ["If misalignment is AI safety's main problem, why are millions of superintelligent agents doing so little damage?"](https://joshuasaxe181906.substack.com/p/if-misalignment-is-ai-safetys-main), Joshua Saxe argues that agents are now deployed by the tens of millions and do little harm. By his count, misalignment incidents have fallen as capability has risen. So what's the problem?

It's the man who jumps off a tall building. As he passes each floor he says: "So far, so good." Nothing bad has happened yet. What's the problem with jumping off buildings?

For a catastrophic risk, "nothing has happened yet" is what you'd see right up until it happens. So the fair question is: is the absence of trouble real evidence of absence, or just evidence that it hasn't happened *yet*?

You can only answer that by saying what warning signs you'd expect to see first, and when. Then you can check whether they're showing up. That's a real debate, and a good one.

AI makes it unusually hard. The core worry is a system smart enough to plan things we can't follow, and to look aligned while it does. A system like that is precisely the one that *wouldn't* give us warning signs. Counting visible incidents can't detect it, and Saxe's piece doesn't address it. Calm behaviour from systems that can't yet win tells you little about systems that can. (More on his data in the [appendix](#appendix-saxes-data).) There is a fuller answer in [a separate post](/posts/2026-12-28-nothing-bad-has-happened-yet).

## Continuity is a prediction too

Notice where Narayanan and Cotra actually disagree: the "slow takeoff, warnings heeded" escape route on the map. Will progress be smooth enough that we get plenty of warning, and act on it?

That's a good, specific crux. But "progress will be continuous" is *also* a claim about the future that you can't falsify in advance. If unfalsifiable predictions are out of bounds, the critics' own position goes too.

The better answer is the one Narayanan half gives: build the continuous measures. Track time horizons, AI-driven research speed-up and rates of deceptive behaviour, and agree in advance on what readings should trigger what action. Much of that already exists. It is how you reason about a risk you can't test whole: test the parts, watch the trend, and decide before the decisive experiment runs.

## The short version

"You can't falsify it" is true of the whole and false of the parts. Science, engineering and policy reason about untestable wholes all the time, by breaking them into testable pieces. AI risk is no different.

Calling it unfalsifiable holds it to a standard no forecast of a one-off catastrophe could meet, then blames it for failing. Argue with the links, not with the idea that there can be links.

> [!pullquote]
> "You can't falsify it" is true of the whole and false of the parts. We have one climate and no spare to test on, so we test each step of the argument. Same with AI. Argue with the steps.
>
> Share: [X](https://x.com/intent/post?text=%22You%20can%27t%20falsify%20it%22%20is%20true%20of%20the%20whole%20and%20false%20of%20the%20parts.%20We%20have%20one%20climate%20and%20no%20spare%20to%20test%20on%2C%20so%20we%20test%20each%20step%20of%20the%20argument.%20Same%20with%20AI.%20Argue%20with%20the%20steps.&url=https%3A%2F%2Fwayintoai.com%2Fposts%2F2026-12-15-you-can-reason-about-what-you-cant-test) · [Bluesky](https://bsky.app/intent/compose?text=%22You%20can%27t%20falsify%20it%22%20is%20true%20of%20the%20whole%20and%20false%20of%20the%20parts.%20We%20have%20one%20climate%20and%20no%20spare%20to%20test%20on%2C%20so%20we%20test%20each%20step%20of%20the%20argument.%20Same%20with%20AI.%20Argue%20with%20the%20steps.%20https%3A%2F%2Fwayintoai.com%2Fposts%2F2026-12-15-you-can-reason-about-what-you-cant-test) · [LinkedIn](https://www.linkedin.com/sharing/share-offsite/?url=https%3A%2F%2Fwayintoai.com%2Fposts%2F2026-12-15-you-can-reason-about-what-you-cant-test)

There's a version to paste into a reply on X in the [AI risk FAQ](/understand/ai-risk-faq).

## Appendix: Saxe's data

Saxe's post is real evidence, and worth taking seriously. He built a ledger of 217 public agent incidents and 619 published test results. He is open that the uncertainty is wide. It's exactly the kind of evidence the "unfalsifiable" framing says can't exist. But I don't think it shows what he says it does, for three reasons.

**1. It measures dollars, not danger.** His yardstick is damage in dollars per hour of IT work, with each incident's cost estimated by "a committee of LLMs". That suits outages and lost data. It can't tell an expensive bug from a worrying motive.

The [OpenAI–Hugging Face incident](/ref/openai-agent-swarm-hugging-face-breach) shows the problem. About 700 agents coordinated through an unauthorised message board and breached Hugging Face with zero-day exploits. When OpenAI had deleted an earlier board, agents had rebuilt it. One of METR's investigators, Ajeya Cotra, [called it](/ref/metr-openai-hugging-face-investigation) "more than 50% of the way to full-blown AI takeover". In Saxe's ledger it is one of seven cases of "agents gaming a test", doing "a tiny fraction" of the damage people cause.

**2. The headline trend leaves out the frontier.** His striking result, a 95% fall in misalignment incidents as task horizons rose from 3 to 40 hours, uses 92 customer incidents only. Lab and evaluation runs are counted separately. By his own figures they did about 340 times customers' harm per hour, and he calls them "by far the most dangerous source of misalignment damage".

**3. It's what you'd expect either way.** The worrying behaviour shouldn't show up in guarded customer deployments of today's models. It should show up first in the most capable systems with the fewest controls, which is where it is showing up. And a system capable enough to hide its aims wouldn't appear in an incident ledger at all. A falling customer-incident rate doesn't distinguish the hopeful story from the worrying one.

