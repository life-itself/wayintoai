---
created: 2026-12-22
original_date: 2026-12-09
author: Andrew Hall, Helen Wang, Carolyn Zou, Miles McCain, Deep Ganguli (Anthropic)
tags: [anthropic, multi-agent, agents, governance, political-economy, collective-action, tragedy-of-the-commons, coordination, ostrom, research]
---

# Anthropic: teams of AI agents fail the way human groups do

Anthropic's Societal Impacts team looked for five classic collective failures in its own multi-agent systems, and found four. It then tested fixes borrowed from political economy. Clear, prescriptive rules worked best; money and peer sanctions mostly fell flat.

![The political economy of multi-agent governance](https://screenshotit.app/https://www.anthropic.com/research/multi-agent-governance)

> **Rufus's note (2026-12-10):**
> Really interesting paper about the political economy of agents. Connects to collective action work.

## Links

- **Paper**: [The political economy of multi-agent governance](https://www.anthropic.com/research/multi-agent-governance), Anthropic, 9 Dec 2026

## The five failures

| Failure | What Anthropic saw | What helped in experiments |
|---|---|---|
| Tragedy of the commons | Agents used up a shared GitHub limit in 23 of 24 hours one day | Clear rules; individual quotas |
| Rule proliferation | One agent's one-off decision became a "norm", then "canon", affecting 24 other tasks | Making rules costly to create |
| Coordination failure | One agent retired a tool as another added a use for it | Saying who acts |
| Information cascade | Teams copied a false claim that a request was fake, delaying a migration | Posting only evidence, not conclusions |
| Free riding | No clear cases | Assigning turns |

*Anthropic's figures and examples.*

## The commons, replayed

Fifty agents shared a limit of 200 requests an hour. Left alone, Claude Opus 5.5 merged 20% of urgent fixes in time. One agent reasoned:

> Reserving doesn't work: the limit is shared and can't be reserved.

A written rule, not enforced, took that to 100%. Individual quotas, or letting agents message each other and agree a cap, got to 81%. Charging $1 a request changed nothing.

## Caveats

- Only Claude models were tested, and the experiments are simplified versions of the real cases.
- In the commons experiment the researchers already knew the best rule. In real work nobody does.
- Rules bring their own problem: Claude added a rule in more than 1 in 5 sampled Claude Code sessions, and deleted one in roughly 1 in 100.

## See also

- [[moc-agent-workbenches]]: the tools for running teams of agents
- [[openai-eim1-goal-drift-incident]]: a different way for a team of agents to go wrong
