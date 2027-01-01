---
created: 2027-01-01
tags: [moc, ai-discovery, physics, theoretical-physics, general-relativity, quantum-field-theory, materials, ai-for-science, timeline]
---

# MOC: AI and physics

AI went from helping with a formula in February 2026 to claiming, on New Year's Eve, to have disproved a famous conjecture about Einstein's equations. This page tracks what AI has found in physics, how big each result is and how far to trust it. For maths, see [[moc-ai-and-mathematics]].

![First page of OpenAI's paper "Failure of weak and strong cosmic censorship in vacuum", dated 30 December 2026](/assets/openai-cosmic-censorship-paper.png)

*The latest: [OpenAI's claim](/ref/openai-cosmic-censorship-grand-riemann-31-dec) that gravity can make a singularity, a place where the theory breaks down, with no black hole around it.*

## The biggest results

| Result | What it says | How sure is it? |
|---|---|---|
| **Cosmic censorship fails** (OpenAI, Dec) | Empty space can collapse into a singularity with no black hole hiding it, and the future after it isn't fixed | In Lean, a proof checker, says OpenAI. No outside check found yet |
| **Yang–Mills theory exists** (OpenAI, Oct; Alpöge and Sussman with Claude, Nov) | The theory behind the force that holds protons together can be built rigorously, after 40 years of trying | An expert committee led by David Gross accepts OpenAI's proof that a theory exists. It isn't shown to be unique over long distances. The "mass gap" (its lightest particle must have some mass), the heart of the prize problem, is untouched |
| **The sigma model has a mass gap** (OpenAI, Oct) | A simpler, two-dimensional cousin of Yang–Mills, now built in full | In Lean, says OpenAI. Experts are still working through it. Many rate it above the Yang–Mills result, [Quanta reports](https://www.quantamagazine.org/ai-comes-for-quantum-field-theory-partially-solving-yang-mills-millennium-problem-20261209) |
| **Six bodies can explode** (OpenAI, Dec) | Under Newton's gravity, six or more point masses have a real chance, not just a freak one, of flying off to infinity in finite time | In Lean, says OpenAI. No outside check found yet |
| **Two black hole problems** (Claude, Nov) | In simplified model universes: black holes form abruptly even where space has no clear shape, and an exact limit on how heavy the lightest one can be | A physicist reached the first answer separately, also using Claude |
| **Four new superconductors** (Renmin University and Alibaba, Apr) | An AI agent screened 2.4 million crystals; the team made four of its picks | Made and measured in a lab, but they only work within 7 degrees of absolute zero |

*The choice is ours.*

## Timeline

| Date (2026) | Field | What happened |
|---|---|---|
| **13 Feb** | Particle physics | GPT-5.2 [finds a formula](https://openai.com/index/new-result-theoretical-physics/) for a gluon interaction that textbook arguments had set to zero, in a special idealised set-up. An OpenAI model proves it, and physicists including Andrew Strominger check it |
| **23 Mar** | Particle physics | Harvard's Matthew Schwartz [supervises Claude Opus 4.5](https://www.anthropic.com/research/vibe-physics) through a full paper in two weeks instead of a year. He found it fast but sloppy, and needed his own expertise to catch its errors |
| **26 Apr** | Materials | [ElementsClaw](https://arxiv.org/abs/2604.23758), an AI agent, leads to four new superconductors, made and tested |
| **26 Jun** | Waves | Claude Opus 4.6 finds the general formula in [a paper on water waves](https://arxiv.org/abs/2606.28280) by Nima Arkani-Hamed and colleagues, under their guidance |
| **6 Oct** | Many | [OpenAI's bulk release](/ref/openai-math-results-release) includes the sigma model, Bose–Einstein condensation in a gas of hard spheres, and strong cosmic censorship (the idea that the present always fixes the future) *holding* near spinning black holes |
| **26 Oct** | Quantum fields | OpenAI says [Yang–Mills theory exists](/ref/openai-eth-kakeya-yang-mills), and hands the proof to senior physicists |
| **26 Oct** | Quantum fields | [[herzog-stergiou-ai-physics-cft\|ChatGPT and Claude pick the question]], do the work and write the paper. Two physicists spend two weeks checking it |
| **9–10 Nov** | Quantum fields | Levent Alpöge and Ethan Sussman post a 1,400-page Yang–Mills proof made with Claude. A day later the committee releases and backs OpenAI's |
| **17 Nov** | Black holes | Anthropic says Claude Fable 5.2 [solved two open problems](https://www.anthropic.com/research/claude-black-hole-physics), one of them set up in 2003. Claude had drawn up the list of questions itself |
| **8 Dec** | Astronomy | A PhD student who had never looked for one [finds a dwarf planet candidate](https://www.anthropic.com/research/new-dwarf-planet-hidden-in-public-data) in public telescope images with Claude. An MIT team found it in parallel |
| **21 Dec** | Cosmology, particles | [GPT-Ada helps physicists](https://openai.com/index/gpt-ada-physics/) build a simpler model of an accelerating universe in M-theory, and a way to simulate the whole Standard Model over time |
| **31 Dec** | Gravity | [[openai-cosmic-censorship-grand-riemann-31-dec\|Cosmic censorship fails]], and explosions of six or more Newtonian bodies aren't freak cases |

*Mostly from the labs and authors themselves. Not a complete list.*

## "The greatest graduate student known to humankind"

Brian Greene, a physicist at Columbia, says he gave ChatGPT a problem from a paper he and Janna Levin hadn't published yet. With a few prompts, and without being told the answer, it got there in half an hour. It had taken the two of them months.

<video controls preload="metadata" poster="/assets/brian-greene-chatgpt-graduate-student.jpg" src="/assets/brian-greene-chatgpt-graduate-student.mp4"></video>

*From [StarTalk with Neil deGrasse Tyson](https://startalkmedia.com/show/exploring-hidden-dimensions-with-brian-greene/), 31 March 2026, so this is the ChatGPT of last spring. Clip [via X](https://x.com/RimonR23/status/2138656354072240613).*

It's as if you have "the greatest graduate student known to humankind, even an army of them, at your disposal", he says. "So what is it going to be like in five years?"

## Two claims about Einstein that seem to clash

In October OpenAI said strong cosmic censorship holds near spinning black holes. In December it said the conjecture fails. Both can be true, because they are about different starting points. October's claim covers almost all starting conditions close to those of a spinning black hole. December's covers a different set of starting conditions, where no black hole forms at all.

So the lesson is not that Einstein's theory never fixes the future. It is that it doesn't always, even for starting points that aren't freak cases. The October papers have no Lean proof ([family 264 in OpenAI's list](https://github.com/openai/math/blob/main/CONTENTS.md)).

## What is different from maths

1. **A proof is not a discovery about nature.** The boldest results here are theorems about physicists' equations. They say what the equations allow, not what the universe does.
2. **Lean only reaches part of it.** It can check a theorem. It can't check whether the right approximation was chosen, or whether a model describes the world.
3. **Experiment is still slow.** Screening 2.4 million crystals took 28 hours of GPU time. Making and measuring four took a lab.
4. **AI is starting to pick the questions.** In the February, March and June papers physicists chose the problem. In October's [Herzog paper](/ref/herzog-stergiou-ai-physics-cft) the AI chose it. In November's black hole work Claude listed 22 open problems, and other copies of it solved two.

## The argument over Yang–Mills

OpenAI first gave its Yang–Mills proof only to a committee of physicists. Many mathematicians were angry, and the full write-up came out on 25 November.

Columbia's Peter Woit called it a ["publicity stunt"](https://www.math.columbia.edu/~woit/wordpress/?p=15986) for another reason. He says OpenAI oversold the result, because the official prize rules exclude this weaker kind of existence proof on its own.

## What to watch for

- An outside check of the cosmic censorship proof, and a ruling on [Hawking's bet](/ref/openai-cosmic-censorship-grand-riemann-31-dec).
- The Yang–Mills mass gap, which would finish the Millennium Prize problem.
- An AI prediction about nature that an experiment then confirms.

## Related

- [[moc-ai-and-mathematics]]: the wider maths record, including [Navier–Stokes](/ref/openai-navier-stokes-millennium-proof), the equations of fluid flow
- [[moc-openai-mathematics]]: OpenAI's releases in order
- [[moc-ai-and-humanities]]: the same pattern in history and literature
- [John Baez on what is left of Yang–Mills](https://johncarlosbaez.wordpress.com/2026/12/28/post-millennium-problem-4/)
