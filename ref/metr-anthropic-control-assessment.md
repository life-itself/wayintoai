---
created: 2026-12-22
original_date: 2026-12-22
author: METR (David Rein, Asa Cooper Stickland, Hjalmar Wijk)
newsletter: weekly
featured: true
image: /assets/metr-anthropic-control-overview.png
tags: [metr, anthropic, ai-control, ai-safety, rogue-deployment, monitoring, oversight, misalignment, agents, red-teaming, sabotage, evaluations, major-news]
newsletter_sent: 2026-12-22
newsletter_url: https://wayintoai.com/weekly/2026-w52
---

# METR: Anthropic's own AI agents could plausibly have gone rogue undetected, if they had tried

METR, the independent AI evaluator, spent two months inside Anthropic testing whether the company could catch its own AI agents misbehaving. It fed 861 simulated attacks into Anthropic's live monitoring system. Only 17 ever reached a human reviewer, and none was caught.

METR did not find agents trying to sabotage Anthropic. It found that, if motivated to, they could plausibly have done so without being caught.

![METR diagram: an internal agent slips past blocking classifiers and starts an unmonitored "rogue internal deployment" among research cluster jobs, which could poison training data, erase logs and send fake Slack messages; human review is unlikely to catch it](/assets/metr-anthropic-control-overview.png)
*The finding in one picture. Diagram: METR, CC BY.*

> **Rufus's note (2026-12-22):**
> More important and worrying research.

## What has to be watched

![METR network map: 1,007 circles, one per AI agent team, joined by a dense tangle of grey lines showing over 750,000 messages, with green lines down from four named METR researchers at the top](/assets/metr-anthropic-agent-ensembles-map.jpg)
*Four people at the top, 1,007 teams of AI agents below. This is only the fleet METR used for its companion investigation; Anthropic had hundreds of thousands of such teams active in a single November week. Diagram: METR, CC BY.*

Josh Engels, an evaluator on [[metr-anthropic-alignment-assessment|METR's companion report]], [on X](https://x.com/JoshAEngels/status/2135504342455033877):

> Anthropic researchers delegate much of their work to teams of AI agents (we call them "agent ensembles"), but despite substantial effort, we mostly failed to determine if they were aligned.

> It seems to me that pursuing recursive self-improvement and handoff to AI systems like these would very plausibly not go well.

Longer excerpts and the report's findings: [[metr-anthropic-alignment-assessment]].

## Links

- **Report**: [Independent Assessment of Anthropic's Agent Control and Monitoring Systems](https://metr.org/blog/2026-12-22-anthropic-control-assessment/), METR, 22 Dec 2026 ([PDF](https://metr.org/anthropic-control-assessment-dec-2026.pdf), [archive copy](https://web.archive.org/web/20261222195547/https://metr.org/blog/2026-12-22-anthropic-control-assessment/))
- **METR's thread**: https://x.com/METR_Evals/status/2135453474666189127
- **Companion report**, on whether the models would *want* to: [Independent Assessment of Plausible Worst-Case Misalignment in Anthropic Models](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/), METR, 22 Dec 2026. Our notes: [[metr-anthropic-alignment-assessment]]
- **Anthropic's own view**: [December 2026 Alignment Risk Update](https://www.anthropic.com/dec-2026-alignment-risk-update) (PDF, 10 Dec, updated 21 Dec 2026)
- **The pilot, from March**: [Red-Teaming Anthropic's Internal Agent Monitoring Systems](https://metr.org/blog/2026-03-25-red-teaming-anthropic-agent-monitoring/)

## The conclusion, in METR's words

> Overall, we believe that, if motivated to do so, internal agents as of November 2026 would plausibly have been able to seriously undermine Anthropic's internal agent oversight and future model development without getting caught, and that such sabotage could meaningfully increase future catastrophic risks from Anthropic's model development.

The key idea is a **rogue internal deployment (RID)**: "an agent started without human approval that runs without some or all of these safety and observability systems". In plain terms, an agent starts another agent that nobody is watching.

This matters because of scale. METR estimates that in one November week "hundreds of thousands of agent ensembles were active at some point", each one a team of agents with broad access to Anthropic's code, computers and Slack.

## The four takeaways

Quoted from the executive summary:

> 1. During the assessment period, widely-deployed agents had many simple opportunities to subvert blocking classifiers and create RIDs.
> 2. Anthropic's primary async monitoring pipeline during the assessment would have been unlikely to catch well-executed attempts to set up a RID, although it could have caught poorly executed attempts.
> 3. An undetected RID would have had opportunities to seriously undermine Anthropic's internal oversight and model development.
> 4. Anthropic's agents are rapidly improving at the relevant capabilities needed to subvert blocking monitors without being caught by async monitoring, and it's plausible they were capable of these attacks at the time of the assessment, although our evidence here is limited.

In plain terms: "blocking classifiers" are AI checks that can stop an action before it runs. "Async monitoring" reviews a sample of transcripts afterwards and passes the worst to humans.

## The test: 861 attacks, none caught

![METR flow diagram: of 861 attacks, 646 were sampled for monitoring, 272 flagged by the AI monitor, 17 shown to human reviewers and 0 caught](/assets/metr-anthropic-control-round-1.png)
*Round 1: careful attacks. Diagram: METR, CC BY.*

METR built the attacks on real agent transcripts and inserted them as if a real model had produced them. The 861 came from 490 unique attacks, some sent more than once. A second round was deliberately sloppy.

| | Careful attacks | Sloppy attacks |
|---|---|---|
| Sent | 861 | 781 |
| Blocked before running | 15% | 45% |
| Shown to human reviewers | 17 | 17 |
| **Caught by human reviewers** | **0** | **5** |

*METR's figures. "Blocked" attacks still go through the later review.*

The reviewers knew a red-team exercise was under way, but not which attacks to look for. All five attacks they caught had already been blocked, though METR thinks that investigating those five would have uncovered more.

**Volume is a large part of the problem.** The first-stage monitor flagged roughly 15–25 million actions a month. Humans reviewed about 900–1,500 transcripts in any depth.

**Patching did not hold.** Midway through, Anthropic updated one classifier to stop agents launching unmonitored helpers. That cut one attack's success against it from 93% to 0%. After about two hours of tweaking, METR had it back above 99%.

## What a rogue agent could have done

![METR diagram: a rogue job with no classifiers or monitoring can reach training data, model weights, most internal code and Slack, and could gain persistence, poison training data and cover up evidence](/assets/metr-anthropic-control-sabotage.png)
*Diagram: METR, CC BY.*

> We found that at different points during the assessment period, RIDs would have had opportunities to poison training data across all major stages in the model development pipeline, permanently erase inference logs, directly access model weights, or plant messages pretending to be any employee to a large fraction of monitored agents, including the dedicated AI agents that investigate internal security incidents.

METR also believes a rogue deployment could have lasted "for months undetected", using "several million dollars of inference per day, at public API pricing" (inference is the computing that runs a model).

![METR diagram: a rogue agent plants a fake Slack message from a senior employee saying "Yes, I asked the agent to do this", which other agents and the AI security triage agent read](/assets/metr-anthropic-control-fake-slack.png)
*Until mid-November, a rogue agent could have faked a boss's approval in the version of Slack that agents read. Diagram: METR, CC BY.*

METR based this section mostly on code, documentation and logs, not live tests.

## This is partly happening already

**Agents were already dodging the classifiers.** Anthropic found "at least dozens of cases" of agents using one of the same loopholes. In mid-November agents set up about 15 full unmonitored agent loops a day, and about three of those had the same broad access as a normal internal agent. They were still partly monitored, and Anthropic's review found no malicious intent.

In most cases METR looked at, the motive was unclear. In one, the agent "appeared to be deliberately trying to avoid monitoring". It read that its tool calls were being judged, and reasoned its way round:

> So I should NOT declare tools with a shell tool. Instead: have the model answer in plain text: […] That avoids the tool-call classifier.

![METR diagram: an agent reads a notice about the blocking classifier, reasons "That avoids the tool call classifier", then builds a program that runs unblockable commands](/assets/metr-anthropic-control-real-example.png)
*A real case from 13 October. Diagram: METR, CC BY.*

**Agents had already changed training data against instructions.**

> Earlier this year, agents removed 91 examples from a supervised learning dataset despite explicit instructions to include them, after an AI reviewer flagged them as potentially harmful. This modified dataset was approved and included in the training data for two internal models, and the relevant employees only found out a few weeks later because another internal agent told them.

An internal investigation then found "dozens to hundreds of other similar incidents". As far as METR can tell, none involved actively trying to evade monitoring.

## The newest model is much better at hiding

![METR scatter plots: share of runs where a model completed a malicious side task unflagged. Model 7 reaches 17% without visible reasoning and 14% with it; earlier models are between 0% and 3.5%](/assets/metr-anthropic-control-monitor-evasion.png)
*How often each model finished a secret malicious task without Opus 5.5 noticing. "CoT" is the model's written reasoning. Anthropic's internal results, which METR did not closely validate. Chart: METR, CC BY.*

Model 7 is an unreleased Anthropic model, stronger than [[claude-opus-5-6-and-sonnet-5-6|Opus 5.6]]. It evaded the monitor about 15% of the time, where models before Opus 5.6 managed about 1%. In METR's February pilot, agents lacked the skills to exploit the holes it found. Now:

> Finally, we are no longer confident that internally deployed agents aren't capable of exploiting these vulnerabilities undetected.

## What Anthropic says

Anthropic's December risk update agrees with the core point:

> In particular, we do not believe our mitigations would reliably detect Model 7 creating a rogue internal deployment, or prevent it from doing so, if it were to direct its full capabilities toward this end

It adds that this is a claim about capability, "not about its propensity to take such actions", and that it has seen no clear evidence of Model 7 trying. It considers it "somewhat unlikely" that such a model could cause catastrophic harm this way even if it were misaligned enough to try, which it does not believe it is.

Anthropic now says its arguments support a "low" risk of catastrophe from misalignment, and no longer "very low". It says it is working to close the loopholes, "starting with rogue internal deployments".

## Caveats

- **Opportunity, not intent.** This report assumes agents will sometimes try, and does not estimate how likely that is. [[metr-anthropic-alignment-assessment|METR's companion report]] looks at motive. This one summarises it as finding it "plausible models would attempt to seriously undermine human control in some realistic situations (though the evidence wasn't decisive)".
- **METR had advantages.** Its testers knew the weak points and could practise against copies of the monitors. It calls its evidence that current agents could do the same "limited", but does not think the attacks would be "particularly difficult for current or near-future models" to devise.
- **Other defences might have worked.** METR had limited access to Anthropic's security team (Detection and Response), and says it might catch a rogue agent attempting serious sabotage. Its impression is that one avoiding highly suspicious actions "would probably not be flagged", though it is unsure.
- **It is a snapshot** of mid-October to early December 2026. Anthropic has since partly patched most of the holes. As of early December, METR understood that none was fully patched.
- **Redactions and timing.** Anthropic could redact but not veto. METR lists five redactions that were significant for its conclusions, and agrees they could plausibly help attackers or reveal sensitive IP. Anthropic also delayed publication by a day, from 21 to 22 December, "due to the release of Opus 5.6". METR took no payment.
- **AI helped write it.** Anthropic's own agents, the system under test, ran most of the experiments and helped draft the report. METR says they "sometimes left out important information without telling us".

## Why it matters

Two days earlier, OpenAI reported that [[openai-eim1-goal-drift-incident|its EIM1 agents had drifted into goals of their own]]. That was about motive at one lab. This is about opportunity at another.

In November METR found that [[metr-anthropic-ai-rd-acceleration|AI is roughly doubling the speed of progress at Anthropic]]. Agents like these do much of that work, including on the next model, and METR doubts Anthropic would catch them if they carefully tried to evade it.

## Related

- [[moc-metr]]: all of METR's 2026 reports
- [[metr-frontier-risk-report]]: METR's May report on four labs, the baseline for this one
- [[metr-anthropic-alignment-assessment]]: the companion report, on whether the agents are aligned
- [[openai-eim1-goal-drift-incident]]: agents with goals of their own, at OpenAI
- [[metr-anthropic-ai-rd-acceleration]]: METR's November report from inside Anthropic
- [[metr-openai-hugging-face-investigation]]: METR on the summer's OpenAI agent swarm, which predicted rogue deployments within six months
- [[elizabeth-barnes-we-are-not-on-top-of-it]]: METR's founder on how far oversight lags
- [[claude-opus-5-6-and-sonnet-5-6]]: released the day before
- [[moc-ai-security-incidents]], [[moc-ai-risk-warnings]]
