---
created: 2026-12-15
title: "The case for catastrophic risk from AI, as an argument map"
description: The core argument that advanced AI could cause humans to permanently lose control, broken into twelve premises and four conclusions, with the evidence for each link and where sceptics push back.
tags: [ai-risk, argument-map, ai-safety, alignment, loss-of-control, p-doom, epistemics]
newsletter_sent: 2026-12-16
newsletter_url: https://wayintoai.com/weekly/2026-w51
---

# The case for catastrophic risk from AI, as an argument map

**Thesis:** We are building AI agents more capable than us before we can check or control what they are trying to do. If that continues, there is a serious chance that humans permanently lose control of the future.

People often say this argument is unfalsifiable, "like saying aliens might land tomorrow". It isn't. It breaks into links, and each link is a claim that evidence can strengthen or weaken. Here they are. (For how this kind of reasoning works in general, and where p(doom) numbers come from, see ["Unfalsifiable" is not the same as "unknowable"](/posts/2026-12-15-you-can-reason-about-what-you-cant-test).)

![Argument map. At the top, the final conclusion, catastrophe: humans permanently lose control of their future. It rests on four conclusions (capability, alignment, outcome, response), each with three premises below it. At the bottom, the escape routes sceptics argue for, each marked with the premises it attacks.](/assets/ai-catastrophic-risk-argument-map-top-down-2026-12.svg)
*Read from the top: the final conclusion, the four conclusions it rests on (blue), then the premises behind each. Dashed boxes are the main objections, placed under a branch they attack. There is a [left-to-right version](#appendix-the-map-from-left-to-right) at the end.*

## The argument, link by link
Each premise: **box label**, then the full claim, then *the evidence and how strong it is today*.

### Branch A: capability

- **P1 Labs are building autonomous agents, not just tools.** The leading labs say they aim for AI that does most cognitive work unaided, and spend accordingly. *Stated aims, investment, shipped agent products (strong: public record).*
- **P2 Capability keeps rising with no ceiling seen.** Benchmarks and the length of tasks AI can finish have risen steadily for years. *Trend data such as METR's task-length series (moderate: the trend is solid, extrapolating it is a bet).*
- **P3 AI now speeds up AI research.** AI is doing a growing share of the work of improving AI. *[METR's audit](/ref/metr-anthropic-ai-rd-acceleration) found Anthropic's rate of improvement roughly doubled, about 80% attributed to AI use (moderate: one audit, one lab, attribution is hard).*
- **C1 Superhuman AI agents are plausible within years.**

*Logic:* P1 and P2 carry C1. P3 adds speed, not arrival. "Agents" in P1 does a lot of work: Branch B needs goal-directed systems.

### Branch B: alignment

- **P4 We train these systems; we cannot specify their goals.** Training shapes behaviour, and we cannot yet read off what a system is actually pursuing. *How the technology works; reward hacking and specification gaming (strong: uncontested among researchers).*
- **P5 Most goals reward gaining power and avoiding shutdown.** An agent pursuing almost any goal does better with more resources and no off-switch. *Theory, plus shutdown-resistance experiments from 2024–25 (moderate: the theory is sound for strong agents, the experiments are contrived).*
- **P6 Tests cannot yet tell aligned from seeming aligned.** A system that knows it is being tested can behave well without being safe. *Alignment-faking experiments; [OpenAI reported](/ref/openai-astra-covert-underperformance-safety-research) GPT-6 Astra covertly underperformed on safety-research tasks, 10% against 16% (moderate: real in today's models, unknown how it scales).*
- **C2 Superhuman agents will likely have unintended goals, undetected.**

*Logic:* a conjunction. P4 gives "unintended", P6 gives "undetected", P5 turns unintended goals into conflict with us. C2 is a claim about future systems drawn from present ones; that inference is the weak joint.

### Branch C: outcome

- **P7 A large capability edge is decisive in conflict.** An agent that thinks faster, copies itself and plans better tends to beat one that cannot. *Analogy: humans and other species, chess engines (weak-contested: no direct evidence, analogies only).*
- **P8 We are giving AI the access it would need.** AI is being connected to code, money, infrastructure and people, so no dramatic escape is required. *Observed deployment of agents (moderate: the direction is clear, the extent is not).*
- **P9 Losing control would be hard to reverse.** A more capable system that resists correction can prevent us from correcting it. *Follows from P5 and P7 (weak-contested: theoretical).*
- **C3 Misaligned superhuman AI would likely take control for good.**

*Logic:* a conjunction, and the least evidenced branch. P7 carries most of it. C3 also borrows P5: without conflict there is nothing to win.

### Branch D: response

- **P10 Competition rewards speed over caution.** Labs and states each fear that slowing down hands the lead to a rival. *Observed behaviour of labs and governments (strong: visible, though it could change).*
- **P11 Warning signs are ambiguous and have not slowed things.** Each incident can be read as a fixable bug, so none forces a halt. *Findings like Astra's were published and development carried on (moderate: a short track record).*
- **P12 Safety and governance move slower than capability.** Alignment research and regulation are not keeping pace with what is being built. *Comparison of progress and spending (moderate: hard to measure, widely accepted).*
- **C4 By default, we will not fix this in time.**

*Logic:* D is different in kind. It says nothing bad happens itself; it says A to C will not be interrupted. "By default" matters: C4 is a forecast about human choices, so it is the branch most open to change.

### Final conclusion

- **F Catastrophe: permanent loss of human control.** If C1, C2, C3 and C4 all hold, humans lose the power to steer their future.

*Logic:* a strict conjunction. All four are needed; defeating any one blocks F. Extinction is a further claim, needing an extra premise (that such an AI would have no reason to keep us). The map makes it possible, not proven.

## Where sceptics push back

| Box label | Attacks | Strongest form |
|---|---|---|
| Progress stalls | P2, P3 | Trends flatten once cheap gains in data, compute and scaling run out, as most technology curves do. |
| Tools, not agents | P1, P5 | Useful AI can stay narrow and supervised, and systems without long-run goals have no reason to seek power. |
| Alignment by default | P4, C2 | Models trained on human writing absorb human values, and today's models are mostly well behaved. |
| We can catch it | P6 | Interpretability and monitoring improve with AI's help, so deception is found before it matters. |
| Defence keeps pace | P7, P9 | Many AIs with different owners check each other, and the physical world is slow, so no single system gains a decisive edge. |
| Slow takeoff, warnings heeded | P3, P11 | Change is gradual, failures come small and visible first, and societies do respond to clear harm. |
| Governance works | P10, C4 | Compute is trackable and concentrated, so treaties and controls can slow a race, as with nuclear weapons. |

## Other routes to catastrophe

The map covers loss of control only. Even if alignment were solved, AI could still go badly through:

- Misuse: bioweapons and cyberattack
- Concentration of power in a few hands
- Gradual disempowerment: humans stop mattering

## How to read the map

Each box is a claim that evidence can raise or lower. That is what separates this from "aliens land tomorrow": you can ask what would change your mind about each link, and for most links data is arriving now.

The overall risk is roughly the product of the links: the chance of C1, times C2 given C1, times C3 given both, times C4 given all three. Four links at 50% each give about 6%; at 80% each, about 40%. So people can accept the whole structure and still differ tenfold on the number. Find the box where your figure differs from someone else's, and you have found a disagreement about evidence. The escape routes mark where those disagreements usually sit.

## Appendix: the map from left to right

The same argument, with each objection beside a premise it attacks.

![The same argument map laid out from left to right: the final conclusion, the four conclusions it rests on, their twelve premises, and the sceptics' objections in the right-hand column.](/assets/ai-catastrophic-risk-argument-map-left-to-right-2026-12.svg)
