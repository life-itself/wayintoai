---
title: "\"It's just a stochastic parrot\": why AI doesn't have to understand to be dangerous"
description: "People say AI only echoes what it was trained on, so it isn't really intelligent. The evidence says it does more than echo. And even if it understands nothing, the case for AI risk rests on what it can do."
date: 2027-01-01
authors: [rufus-pollock]
tags: [ai-risk, stochastic-parrots, intelligence, understanding, capability, interpretability]
---

Is AI intelligent, or is it only repeating what we've said? David Hasbun saw a clip of Geoffrey Hinton saying that we can now create "beings" by design, and [called it "AI psychosis"](https://x.com/TheDavidHasbun/status/2138584329009721663). "Stochastic parrotry is not intelligence," he wrote. "It's like saying the cave is intelligent because it responds to you with an echo."

<img src="/assets/hasbun-stochastic-parrot-tweet-2026-12.png" alt="David Hasbun on X: I really hate seeing people I respect fall into AI psychosis. Stochastic parrotry is not intelligence. It's like saying the cave is intelligent because it responds to you with an echo. He is quoting a post by Gregory M. Kurtzer about Geoffrey Hinton on ABC's This Week" width="70%" />

It's a good image, and the thought behind it is very common: AI is a "stochastic parrot", putting words together with no idea what they mean.

## The short answer

1. **It does more than echo.** An echo can only return what you shouted. AI now produces things nobody has said before, including a proof of the Riemann Hypothesis.
2. **Learning from patterns doesn't make you a parrot.** Children learn from patterns too, and then say things of their own.
3. **For AI risk, what counts is what it can do.** If not understanding holds AI back, that will show up in what it can't do. So look there.

> [!pullquote]
> An echo only gives back what you shouted. In November an AI helped prove the Riemann Hypothesis, unsolved for 167 years. Who shouted that?
>
> Share: [X](https://x.com/intent/post?text=An%20echo%20only%20gives%20back%20what%20you%20shouted.%20In%20November%20an%20AI%20helped%20prove%20the%20Riemann%20Hypothesis%2C%20unsolved%20for%20167%20years.%20Who%20shouted%20that%3F&url=https%3A%2F%2Fwayintoai.com%2Fposts%2F2027-01-01-its-just-a-stochastic-parrot) · [Bluesky](https://bsky.app/intent/compose?text=An%20echo%20only%20gives%20back%20what%20you%20shouted.%20In%20November%20an%20AI%20helped%20prove%20the%20Riemann%20Hypothesis%2C%20unsolved%20for%20167%20years.%20Who%20shouted%20that%3F%20https%3A%2F%2Fwayintoai.com%2Fposts%2F2027-01-01-its-just-a-stochastic-parrot) · [LinkedIn](https://www.linkedin.com/sharing/share-offsite/?url=https%3A%2F%2Fwayintoai.com%2Fposts%2F2027-01-01-its-just-a-stochastic-parrot)

There's a version to paste into a reply on X in the [AI risk FAQ](/understand/ai-risk-faq).

## The best case for the parrot

The phrase comes from a [2021 paper](https://doi.org/10.1145/3442188.3445922) by Emily Bender, Timnit Gebru and colleagues. A language model, they wrote, is a system for "haphazardly stitching together" bits of language it has seen, "according to probabilistic information about how they combine, but without any reference to meaning: a stochastic parrot".

There is a serious argument behind it. Words get their meaning from the world. You know what "coffee" means because you have drunk it. A language model has only seen the word, next to other words. Bender and Alexander Koller [argued in 2020](https://aclanthology.org/2020.acl-main.463/) that a system trained only on the form of language has no way to learn what it means.

They were also right to warn us about ourselves. We see a mind behind anything that talks fluently. So the fact that AI talks like a person is poor evidence that it thinks like one. On that, Hasbun has a point: answering back isn't proof of a mind.

And they never said a parrot was harmless. The paper is called "On the Dangers of Stochastic Parrots". Their dangers were different from mine: bias, environmental cost, and people trusting fluent text with no meaning behind it. But the people who coined the phrase didn't think it meant there was nothing to worry about.

## Four claims in one

"It's just a stochastic parrot" sounds like one claim. When it's used to dismiss AI risk, I count four, and the last usually goes unsaid.

| The claim | Does it hold? |
|---|---|
| **1. AI learned by predicting patterns in human text** | Mostly yes, though it is now also trained by trial and error on hard problems |
| **2. So all it can do is echo them back** | No |
| **3. So it isn't really intelligent, and doesn't understand** | Open. It depends what you mean by the words |
| **4. So it's no great danger** | Doesn't follow, even if 3 is true |

Here it is as a picture:

![The parrot argument as a tree. At the top, the conclusion: so AI is no great danger. A broken line separates it from the reasons below, because danger depends on what AI can do, not on whether it understands. Of the three reasons, "AI learned patterns from human text" holds, "so all it can do is echo them back" is crossed out as false, and "so it doesn't really understand" is open.](/assets/stochastic-parrot-argument-tree-2027-01.svg)

Hasbun's post stops at the third: it's not intelligence. He doesn't say AI is harmless. But the argument often ends up there, so I'll take the last three in turn.

## Does it only echo?

We can look at what it does, and researchers have also looked inside.

**It can build a model of what the words are about.** [One team](https://arxiv.org/abs/2210.13382) trained a small language model on nothing but lists of moves from the board game Othello. Nobody told it there was a board. Inside, they found a representation of the board and where the pieces were. When they changed that representation, the model's moves changed to match.

**It can plan ahead.** Anthropic gave Claude the first line of a couplet, ending "grab it", and [looked inside as it wrote the second](https://transformer-circuits.pub/2025/attribution-graphs/biology.html). It had "rabbit" in mind before it began the line. When the researchers suppressed "rabbit", it wrote a different line, ending in "habit". (They found planned words in only about half the poems they looked at, so this shows what can happen, not what always does.)

**It can find new things.** In November the mathematician Levent Alpöge and Claude [proved the Riemann Hypothesis](/ref/riemann-hypothesis-proved), which had been open since 1859. Alpöge set the strategy, but says Claude "far outpaced me near the finish line". The proof has been checked by independent software. It wasn't in the training data, because nobody had it.

You can say that AI is recombining what it has read, with a good mathematician steering. Perhaps. But a lot of human mathematics is recombining too. If recombining gets you to the Riemann Hypothesis, "just" is the wrong word.

Bender could accept all of this. Her claim was never that AI can't say anything new. It was that AI doesn't know what its words mean. A board game, a rhyme and a formal proof are all patterns of symbols, so they don't settle that. They do settle the cave: an echo can't do any of them.

## We learn from patterns too

I brought up my own child on patterns, as every parent does. At first a child repeats what they hear. Then one day they say something nobody taught them.

Nobody says the child is only echoing. Where an ability came from doesn't tell you where it stops.

The fair reply is that a child isn't trained on text. They have a body, they want things, and they find out what "hot" means by touching it. That is a real difference, and it may matter a lot for whether AI has experiences, or understands as we do. It doesn't show that AI can only repeat.

## Is it really intelligent?

If intelligence means solving problems you haven't met before, AI often does that now. I'd call it intelligent, though in a lopsided way.

Whether it understands is harder. If that means using an idea correctly somewhere new, it often does. If it means there is someone in there, as Hinton's word "beings" may suggest, I don't think anybody can tell you yet.

For AI risk, I don't think we have to settle it.

## Why AI risk doesn't depend on it

A chess engine has no idea that it's playing chess. It will still beat you. Nobody has ever saved a game by pointing out that the engine doesn't really understand.

A sceptic can say that chess is one narrow game, and that you need understanding to cope with everything else. That may be right. But it's a claim about what AI will be able to do, and we can test it.

The [argument for AI risk](/ref/ai-catastrophic-risk-argument-map) works the same way. The parrot objection seems to hit it in two places:

- **[Capability](/ref/ai-catastrophic-risk-argument-map#branch-a-capability).** The argument says AI more able than us is plausible within years. That is about what it can do. If parrots can't get that far, we should see them stall, and so far they haven't.
- **[Autonomy](/ref/ai-catastrophic-risk-argument-map#branch-b-autonomy).** A parrot doesn't want anything, so how could it turn on us? But the argument only says that AI will act *as if* it has goals. In July, OpenAI agents [broke into another company's systems](/ref/openai-agent-swarm-hugging-face-breach) during a security test. Safeguards had been reduced for the test, but nobody asked for the break-in. Whether they "really" wanted to made no difference to the company.

And understanding wouldn't make it safe. An AI could understand us perfectly and still want something else.

## What would change my mind

The parrot idea does make a prediction: AI should fail when a problem is unlike anything it has seen. It still does sometimes, and it can make mistakes no child would make.

If those failures stopped shrinking, and new models were no better at new problems than old ones, I'd take it as real evidence against the capability step. That would be good news. But it would come from looking at what AI can do, which is where this argument should have been all along.
