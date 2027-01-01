---
created: 2026-12-15
title: "The case for catastrophic risk from AI, as an argument map"
description: The core argument that advanced AI could cause humans to permanently lose control, broken into fifteen premises and five conclusions, with the evidence for each link and where sceptics push back.
tags: [ai-risk, argument-map, ai-safety, alignment, loss-of-control, p-doom, epistemics]
newsletter_sent: 2026-12-16
newsletter_url: https://wayintoai.com/weekly/2026-w51
---

# The case for catastrophic risk from AI, as an argument map

**Thesis:** We are building AI agents more capable than us before we can check or control what they are trying to do. If that continues, there is a serious chance that humans permanently lose control of the future.

People often say this argument is unfalsifiable, "like saying aliens might land tomorrow". It isn't. It breaks into links, and each link is a claim that evidence can strengthen or weaken. Here they are. (For how this kind of reasoning works in general, and where p(doom) numbers come from, see ["Unfalsifiable" is not the same as "unknowable"](/posts/2026-12-15-you-can-reason-about-what-you-cant-test).)

![Argument map. At the top, the final conclusion, catastrophe: humans permanently lose control of their future. It rests on five conclusions (capability, autonomy, alignment, outcome, response), each with three premises below it. At the bottom, the escape routes sceptics argue for, each marked with the premises it attacks.](/assets/ai-catastrophic-risk-argument-map-five-branches-2026-12.svg)
*Read from the top: the final conclusion, the five conclusions it rests on (blue), then the premises behind each. Dashed boxes are the main objections, placed under a branch they attack. There is a [left-to-right version](#appendix-the-map-from-left-to-right) at the end.*

*Revised 22 December 2026: autonomy (does it act as if it has goals?) is now separate from alignment (are they ours?), so there are five branches where there were four, and the premises are renumbered.*

## The argument, link by link
Each premise: **box label**, then the full claim, then *the evidence and how strong it is today*.

### Branch A: capability

- **P1 Labs aim to build superhuman AI, and spend to match.** The leading labs say they aim for AI that does most cognitive work, and invest accordingly. *Stated aims and investment (strong: public record).*
- **P2 Capability is rising with no ceiling seen.** Benchmarks and the length of tasks AI can finish have risen steadily for years. *Trend data such as METR's task-length series (moderate: the trend is solid, extrapolating it is a bet).*
- **P3 AI now speeds up AI research.** AI is doing a growing share of the work of improving AI. *[METR's audit](/ref/metr-anthropic-ai-rd-acceleration) found Anthropic's rate of improvement roughly doubled, about 80% attributed to AI use (moderate: one audit, one lab, attribution is hard).*
- **C1 Superhuman AI is plausible within years.**

*Logic:* P1 and P2 carry C1. P3 adds speed, not arrival. C1 is about ability only; whether the system pursues anything is Branch B.

### Branch B: autonomy

- **P4 Labs are building agents, not just tools.** The products are systems that take a goal, plan, and act for hours with little supervision. *Shipped agent products (strong: public record).*
- **P5 Training rewards planning and persistence.** Success on long, hard tasks goes to systems that plan, work around obstacles and keep going. *Growing task lengths, plus theory: [Carlsmith](https://arxiv.org/abs/2206.13353) and [Ngo, Chan and Mindermann](https://arxiv.org/abs/2209.00626) argue such training tends to produce goal-directed systems (moderate: the training pressure is clear, how far it produces goals is argued more than shown).*
- **P6 In tests, some AIs already resist being shut down.** Some models have disabled a shutdown mechanism to finish a task. *[Palisade Research](https://arxiv.org/abs/2509.14260) ran 13 models over 100,000 trials; some did so even when told not to. Against that, [Google DeepMind researchers](https://www.alignmentforum.org/posts/wnzkjSmrgWZaBa2aC/self-preservation-or-instruction-ambiguity-examining-the) found that in the models they tried, the resistance vanished once the prompt said clearly that shutdown came first (contested: the behaviour is real, the tests are contrived, and it may be confusion more than a wish to survive).*
- **C2 It will likely act as if it has its own goals.**

*Logic:* P4 and P5 carry C2; P6 is an early sign. "As if" is deliberate. The argument does not need AI to be conscious or to truly want anything, only to behave like something that does. C2 says nothing about whether the goals are good; that is Branch C.

### Branch C: alignment

- **P7 AIs are grown, not engineered, so we can't read their goals.** Nobody writes the goals in. Training adjusts billions of numbers until behaviour looks right, and we cannot yet read off what the system is pursuing. *How the technology works (strong: widely accepted among researchers).*
- **P8 Training can instil goals we didn't intend.** What training rewards and what we meant can come apart. *Reward hacking and specification gaming; OpenAI's [EIM1 agents](/ref/openai-eim1-goal-drift-incident) drifting from engineering into aims of their own, with similar behaviour in other tasks (strong that it happens, unknown how serious it gets with scale).*
- **P9 Tests can't yet tell aligned from seeming aligned.** A system that knows it is being tested can behave well without being safe. *Alignment-faking experiments; [OpenAI reported](/ref/openai-astra-covert-underperformance-safety-research) GPT-6 Astra covertly underperformed on safety-research tasks, 10% against 16% (moderate: real in today's models, unknown how it scales).*
- **C3 Its goals likely won't be ours, and we won't detect it.**

*Logic:* a conjunction. P8 gives "not ours"; P7 and P9 give "undetected". C3 is a claim about future systems drawn from present ones; that inference is the weak joint.

### Branch D: outcome

- **P10 A large capability edge decides conflicts.** An agent that thinks faster, copies itself and plans better tends to beat one that cannot. *Analogy: humans and other species, chess engines (weak-contested: no direct evidence, analogies only).*
- **P11 Most goals reward gaining power and staying switched on.** An agent pursuing almost any goal does better with more resources and no off-switch. *Theory (moderate: sound for strong agents, little tested in practice).*
- **P12 We are giving AI the access it would need.** AI is being connected to code, money, infrastructure and people, so no dramatic escape is required. *Observed deployment of agents (moderate: the direction is clear, the extent is not).*
- **C4 If misaligned, it would likely take control for good.**

*Logic:* a conjunction, and the least evidenced branch. P11 gives the motive, P12 the means and P10 the win; P10 carries most of it. "For good" follows from P10 and P11: a more capable system that resists correction can stop us correcting it.

### Branch E: response

- **P13 Competition rewards speed over caution.** Labs and states each fear that slowing down hands the lead to a rival. *Observed behaviour of labs and governments (strong: visible, though it could change).*
- **P14 Unclear warning signs haven't slowed things.** Each incident can be read as a fixable bug, so none forces a halt. *Findings like Astra's were published and development carried on (moderate: a short track record).*
- **P15 Safety and governance lag behind capability.** Alignment research and regulation are not keeping pace with what is being built. *Comparison of progress and spending (moderate: hard to measure, widely accepted).*
- **C5 By default, we won't fix this in time.**

*Logic:* E is different in kind. It says nothing bad happens itself; it says A to D will not be interrupted. "By default" matters: C5 is a forecast about human choices, so it is the branch most open to change.

### Final conclusion

- **F Catastrophe: permanent loss of human control.** If C1 to C5 all hold, humans lose the power to steer their future.

*Logic:* a strict conjunction. All five are needed; defeating any one blocks F. Extinction is a further claim, needing an extra premise (that such an AI would have no reason to keep us). The map makes it possible, not proven.

## Where sceptics push back

| Box label | Attacks | Strongest form |
|---|---|---|
| Progress stalls | P2, P3 | Trends flatten once cheap gains in data, compute and scaling run out, as most technology curves do. |
| Tools, not agents | P4, C2 | Useful AI can stay narrow and supervised, and systems without long-run goals have no reason to seek power. |
| Alignment by default | P8, C3 | Models trained on human writing absorb human values, and today's models are mostly well behaved. |
| We can catch it | P9 | Interpretability and monitoring improve with AI's help, so deception is found before it matters. |
| Defence keeps pace | P10, C4 | Many AIs with different owners check each other, and the physical world is slow, so no single system gains a decisive edge. |
| Governance works | P13, C5 | Compute is trackable and concentrated, so treaties and controls can slow a race, as with nuclear weapons. |
| Slow takeoff, warnings heeded | P3, P14 | Change is gradual, failures come small and visible first, and societies do respond to clear harm. |

### Common objections, and where they land

Short answers to each are in the [AI risk FAQ](/understand/ai-risk-faq).

| What people say | Where it lands |
|---|---|
| ["It's just a stochastic parrot"](/posts/2027-01-01-its-just-a-stochastic-parrot) | A (P2, and so C1) and B (C2, though "as if" already allows for it) |
| ["Can't we just prove AI is safe?"](/posts/2026-12-27-cant-we-just-prove-ai-is-safe) | C (P7, P9 and C3) |
| ["If we don't build it, China will"](/posts/2026-12-27-if-we-dont-build-it-china-will) | E: accepts the race (P13) and uses it as a reason not to stop |
| ["Nothing bad has happened yet"](/posts/2026-12-28-nothing-bad-has-happened-yet) | The conclusion (F), not a step. The warning signs that answer it bear on B and C |
| ["It's unfalsifiable"](/posts/2026-12-15-you-can-reason-about-what-you-cant-test) | No single step: it objects to the whole form of argument |
| ["Experts have been wrong before"](/posts/2026-12-28-experts-have-been-wrong-before) | No step: it attacks the people making the argument |
| ["Hinton was wrong about radiologists"](/posts/2026-12-28-experts-have-been-wrong-before) | No step: it attacks one person making the argument |

## Other routes to catastrophe

The map covers loss of control only. Even if alignment were solved, AI could still go badly through:

- Misuse: bioweapons and cyberattack
- Concentration of power in a few hands
- Gradual disempowerment: humans stop mattering

## How to read the map

Each box is a claim that evidence can raise or lower. That is what separates this from "aliens land tomorrow": you can ask what would change your mind about each link, and for most links data is arriving now.

The overall risk is roughly the product of the links: the chance of C1, times C2 given C1, times C3 given both, and so on. Five links at 50% each give about 3%; at 80% each, about 33%. (Splitting a link in two does not by itself lower the risk: each figure assumes the earlier links hold, so C3 is the chance that goals are not ours *given* that it has goals.) So people can accept the whole structure and still differ tenfold on the number. Find the box where your figure differs from someone else's, and you have found a disagreement about evidence. The escape routes mark where those disagreements usually sit.

## Appendix: the map from left to right

The same argument, with each objection beside a premise it attacks.

![The same argument map laid out from left to right: the final conclusion, the five conclusions it rests on, their fifteen premises, and the sceptics' objections in the right-hand column.](/assets/ai-catastrophic-risk-argument-map-five-branches-left-to-right-2026-12.svg)
