---
title: "\"Unfalsifiable\" is not the same as \"unknowable\": how to reason about AI risk"
description: A popular argument says AI catastrophe can't be falsified, so it's like worrying that aliens will land tomorrow. That misreads how science and policy reason about things they can't run as an experiment. You break the big claim into links, and most of the links have evidence.
date: 2026-12-15
authors: [rufus-pollock]
tags: [ai-risk, epistemics, falsifiability, p-doom, ai-safety]
publish: false
---

I keep getting into the same argument on X. It goes like this: you can't falsify a prediction of AI catastrophe, so it isn't a serious claim. It's speculation about the future, and you can't reason about that.

Here's a clear recent example. Melanie Mitchell, quoting Sayash Kapoor, who is quoting Arvind Narayanan in a debate with Ajeya Cotra:

![Melanie Mitchell quoting Sayash Kapoor on the "aliens might land tomorrow" analogy for AI catastrophic risk](/assets/mitchell-kapoor-aliens-falsifiability-tweet-2026-12.png)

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

## Even catastrophes you can't survive to observe

The objection has one special twist: if the catastrophe happens, we're all dead, so we never see the result. True. But that isn't unique to AI, and it's an argument for thinking *harder* in advance, not less.

Before the first atomic bomb test in 1945, Manhattan Project physicists calculated whether the explosion could ignite the atmosphere. (The work was later written up as the report LA-602.) No one could test that and survive being wrong. They reasoned from known nuclear physics and concluded it couldn't happen. That was the right thing to do, and it wasn't speculation.

Or take asteroids. No asteroid has ended civilisation in recorded history. We still track near-Earth objects and fund planetary defence. In 2022 NASA's DART mission crashed a spacecraft into a small asteroid to test one link in the chain: can we change an asteroid's orbit? (Yes.) That's the method in miniature. You can't test the catastrophe, so you test the parts.

## Why aliens are a bad analogy

The aliens claim fails not because it's about the future, but because there's no chain of evidence behind it. Nobody is building aliens. There's no measured trend of aliens getting closer. There's no known mechanism. Every link is empty.

AI is the opposite. We are *deliberately building* the thing. Companies say openly that they are trying to build systems that exceed humans at most cognitive work. They spend hundreds of billions of dollars on it, and we measure progress every month.

So the analogy assumes its conclusion. It treats the AI-risk argument as evidence-free, which is exactly the thing in dispute.

## The argument, link by link

So let's do what I'm claiming you can do. Here's the core "if anyone builds it, everyone dies" argument as a chain, with a rough rating of the evidence for each link today.

| # | Link in the argument | Kind of evidence | Strength today |
|---|---|---|---|
| 1 | Labs are trying to build AI that beats humans at most cognitive work | Their stated goals, investment, hiring | Strong |
| 2 | Capabilities are rising fast and steadily | Benchmarks, task-length measurements, revenue, usage | Strong |
| 3 | AI is starting to speed up AI research itself | Lab data, independent audits such as [METR's at Anthropic](/ref/metr-anthropic-ai-rd-acceleration) | Moderate, growing |
| 4 | We can't reliably give these systems the goals we intend, or check what goals they have | Reward hacking, deception and sandbagging in today's models, e.g. [OpenAI's Astra underperforming on safety work](/ref/openai-astra-covert-underperformance-safety-research) | Strong for current systems; extrapolation uncertain |
| 5 | A capable agent pursuing almost any goal tends to gather resources and resist being switched off | Theory, plus early lab experiments where models resist shutdown or manipulate operators | Moderate |
| 6 | A much more capable agent with goals at odds with ours would win | Analogy: humans and other species, chess engines, cyber offence | Analogical, but strong in narrow domains |
| 7 | We won't get, or won't act on, enough warning | Race dynamics between labs and states; history of arms races | Contested |

*Source: author's assessment. The ratings are a starting point for argument, not a settled score.*

Each row is something you can argue about with evidence. You can look at reward-hacking rates, shutdown experiments, METR's time-horizon trend, and the behaviour of labs under competition. Some links are well supported now. Others rest on analogy and theory. None of them is "aliens might land".

The overall risk is roughly the product of the links. Reasonable people end up in very different places, from 1% to 50% or more, because they weigh the links differently. That's a real disagreement about evidence. It's not a refusal to reason.

## Continuity is a prediction too

Notice where Narayanan and Cotra actually disagree: link 7. Will progress be smooth enough that we get plenty of warning?

That's a good, specific crux. But "progress will be continuous" is *also* a claim about the future that you can't falsify in advance. If unfalsifiable predictions are out of bounds, the critics' own position goes too.

The better answer is the one Narayanan half gives: build the continuous measures. Track time horizons, AI-driven research speed-up and rates of deceptive behaviour, and agree in advance on what readings should trigger what action. Much of that already exists. It is how you reason about a risk you can't test whole: test the parts, watch the trend, and decide before the decisive experiment runs.

## The short version

"You can't falsify it" is true of the whole and false of the parts. Science, engineering and policy reason about untestable wholes all the time, by breaking them into testable pieces. AI risk is no different. Argue with the links, not with the idea that there can be links.
