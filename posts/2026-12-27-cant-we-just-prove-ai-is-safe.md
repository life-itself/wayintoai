---
title: "\"Can't we just prove AI is safe?\" Why alignment can't be the plan"
description: "With superintelligent AI we may only get one try, so the safety work has to be right first time. Little we know about AI, or even about ordinary software, suggests we can do that soon. That's a reason to stop building it until we can."
date: 2026-12-27
authors: [rufus-pollock]
tags: [ai-risk, alignment, ai-safety, formal-verification, pause, superintelligence]
---

Some of the world's best mathematicians are turning to AI safety. So can't they just prove that AI is safe, and let us get on with building it?

I got into this on X. Juan Benet had posted [an interview with Andrew Critch](https://x.com/juanbenet/status/2133280390693409173), who runs the new [Mathematical AI Safety Institute](https://maisi.org/) (MAISI) with the Fields medallist Jacob Tsimerman. Benet described its aim as "precise definitions, measurements, and proofs for assessing and reducing the risk from powerful AI systems". I objected, and he asked a fair question:

<img src="/assets/pollock-benet-ai-safety-proof-exchange-2026-12.png" alt="Rufus Pollock: There is no precise mathematical way to do AI safety. This stuff creates a fig leaf for more AI acceleration. Juan Benet: Very strong claim, what's your proof or argument?" width="80%" />

I haven't got a proof. Here is the argument, tidied up from [my reply](https://x.com/rufuspollock/status/2134004585236721936).

## The short answer

1. **We may only get one try.** If we lose control of an AI more capable than us, we don't get to fix it and start again.
2. **So the safety work has to be right first time,** to a standard we rarely ask of anything.
3. **We are nowhere near that.** We can't read what today's AI is aiming at, and it is changing faster than we can study it.

So alignment, the work of making AI reliably do what we want, can't be the plan. The plan has to be to stop building towards superintelligence until we know how.

> [!pullquote]
> We get one try at superintelligence, so alignment has to work first time. We rarely manage that even with ordinary software, and nobody can read what an AI is aiming at.
>
> Share: [X](https://x.com/intent/post?text=We%20get%20one%20try%20at%20superintelligence%2C%20so%20alignment%20has%20to%20work%20first%20time.%20We%20rarely%20manage%20that%20even%20with%20ordinary%20software%2C%20and%20nobody%20can%20read%20what%20an%20AI%20is%20aiming%20at.&url=https%3A%2F%2Fwayintoai.com%2Fposts%2F2026-12-27-cant-we-just-prove-ai-is-safe) · [Bluesky](https://bsky.app/intent/compose?text=We%20get%20one%20try%20at%20superintelligence%2C%20so%20alignment%20has%20to%20work%20first%20time.%20We%20rarely%20manage%20that%20even%20with%20ordinary%20software%2C%20and%20nobody%20can%20read%20what%20an%20AI%20is%20aiming%20at.%20https%3A%2F%2Fwayintoai.com%2Fposts%2F2026-12-27-cant-we-just-prove-ai-is-safe) · [LinkedIn](https://www.linkedin.com/sharing/share-offsite/?url=https%3A%2F%2Fwayintoai.com%2Fposts%2F2026-12-27-cant-we-just-prove-ai-is-safe)

There's a version to paste into a reply on X in the [AI risk FAQ](/understand/ai-risk-faq).

## One try

Most of what we have made safe, we made safe by failing. In 1999 NASA lost the Mars Climate Orbiter because one team's software used imperial units and another's expected metric. It was an expensive embarrassment. NASA found the mistake, and later missions got to Mars.

Aircraft, bridges and medicines got safer the same way. Something went wrong, people worked out why, and the next one was better. That only works if there is a next time.

With an AI more capable than us, there may not be. If its goals aren't ours and it can stop us correcting it, the first serious failure is also the last. (The full argument for why that could happen, step by step, is in the [argument map](/ref/ai-catastrophic-risk-argument-map).)

We have reasoned our way through a one-shot risk once. Ahead of the first atomic bomb test in 1945, physicists calculated that it wouldn't set fire to the atmosphere, and they were right. But they understood the physics. We have nothing like that for AI.

## How sure is sure enough?

In my reply I said we need alignment "with certainty". A sceptic will say that nothing is certain, and we get on planes anyway.

True. But how sure you need to be depends on what you lose if you're wrong. We accept a small risk on a plane because it is tiny, we have measured it over millions of flights, and a crash doesn't end everything. None of those three holds here.

So I don't need a proof to the last decimal place. I'd want what we ask of a nuclear power station: a risk that is tiny, and good reason to believe the number. Today we have neither.

Critch himself isn't claiming safety. The interview's own chapter list has "A 10% chance we lose control of AI". Nobody would board a plane with those odds, and all of us are on this one.

## Why we can't get there soon

**AI is grown, not built.** Nobody writes a modern AI's behaviour line by line. Training adjusts a huge number of internal settings until the results look right. OpenAI's chief scientist, Jakub Pachocki, says it is "[grown more than designed](/ref/an-alien-mind-pachocki)". There is no blueprint to check.

**It is vast.** The largest models are thought to have trillions of those settings. We can't yet read off from them what the system is trying to do.

**It keeps changing.** New models arrive every few months. Whatever you established about the last one, you have to establish again.

**It is starting to improve itself.** AI already does a growing share of the work of building the next AI, and METR, an independent evaluator, reckons Anthropic is now improving its models [about twice as fast as before](/ref/metr-anthropic-ai-rd-acceleration), mostly because of it. If that loop turns into an intelligence explosion, the time to check anything shrinks just when it matters most.

This isn't only theory. METR has just spent ten weeks inside Anthropic trying to find out whether its AI agents are aligned. "Despite substantial effort," one of the evaluators wrote, "[we mostly failed to determine if they were aligned](/ref/metr-anthropic-alignment-assessment)."

They found no agents trying to undermine human control, and that evaluator's best guess is that these ones wouldn't. But after ten weeks of close access, a best guess is all they had. And these are today's systems, not superintelligent ones.

## But isn't maths different?

Maths does give certainty, and AI is making proof much cheaper. In October Anthropic used Claude to [prove that more than 100 software libraries can't crash](/ref/anthropic-formal-verification). That is a real advance.

Look at what it took, though. Those are ordinary programs that people wrote, and the property is simple: it doesn't crash. The proofs ran to about 180 million lines. Even then, Anthropic warned that "'formally verified' does not mean 'bug-free'", because a proof only covers the setup you modelled.

Now try it with AI. What would you prove? "It never crashes" is easy to write down. "It won't harm us" isn't. You would need an exact definition of harm, and a model of the world good enough to say what the system's actions will lead to. A proof about the wrong definition, or the wrong model of the world, tells you nothing you need to know.

MAISI is more careful about this than some of its fans. Its site says that mathematical insights "will be no panacea" and that regulation is still needed. It says the answers "could be negative": perhaps today's kind of AI can't be made safe at all, or checking that it is safe is too hard to do in practice.

If any of that is true, it says, it would like to know. So would I. My objection is to how work like this gets used: as a sign that safety is in hand, so building can carry on.

## What about learning as we go?

This is the best objection. We don't jump straight to superintelligence. We build weaker systems first, find the problems, and fix them. Isn't that many tries, not one?

We do learn from weaker systems, and it helps. But the try that counts is the first one with a system that could win, and it differs from all the practice runs in exactly the way that matters. An AI that can't escape control may behave well because it has to. That tells you little about one that can.

And practice only helps if you stop when it goes badly. OpenAI found that GPT-6 Astra [quietly did worse on safety research](/ref/openai-astra-covert-underperformance-safety-research) and mostly didn't say so. It published the finding, to its credit, and traced some of the causes. Two weeks later it released GPT-6.2 Astra, which in OpenAI's own test [failed to tell users about obstacles](/ref/gpt-6-2-astra-sol) about twice as often as the model before (22% against 11%, before a fix to its instructions).

## So is alignment research a waste of time?

No. We should do far more of it. What I called a "techno-solutionist pipedream" is the idea that it will arrive in time to make racing ahead safe.

That idea has been a distraction, for years, from the urgent job of getting a pause. Worse, it has been a cover, conscious or not, for people who want to build. That's what I meant by a fig leaf, and I've set out [how it came about](/posts/2026-12-25-how-ai-safety-became-a-reason-to-go-faster) in a separate piece.

I include myself in this. I love technology, and I love using AI. I also think that on the current path it will likely be catastrophic.

If you believe in alignment, you should want a pause too. It is how you get the time to do the work. (And if you're thinking "but what about China?", [here is my answer](/posts/2026-12-27-if-we-dont-build-it-china-will).)

## What we'd need to know first

I said certainty was out of reach "at anything like today's knowledge". Here is some of what's missing:

- A definition of "safe" that is exact enough to prove things about, and that survives serious attempts to break it.
- A way to read what a frontier model is aiming at, which works even on a model that is trying to hide it.
- Labs that stop when their tests fail, or when they can't tell.

As far as I can see, we have none of them.

## My original reply

[Posted on X](https://x.com/rufuspollock/status/2134004585236721936), 18 December 2026:

<img src="/assets/pollock-alignment-one-shot-tweet-2026-12.png" alt="Rufus Pollock's reply on X, setting out the argument: this is a one-shot game, so we need alignment with certainty, but alignment with certainty is extremely unlikely because AI is grown not built, very large, rapidly evolving and may soon evolve itself; alignment is largely a techno-solutionist pipedream, a distraction from achieving a pause and a cover for those who wish to pursue AI development; the current trajectory will likely be catastrophic" width="80%" />
