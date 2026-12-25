---
created: 2026-12-24
tags: [moc, metr, ai-safety, evaluations, independent-assessment, ai-control, alignment, recursive-self-improvement, oversight, monitoring]
---

# METR's reports: a guide

**TL;DR:** METR is the independent evaluator that now gets furthest inside the AI labs. In 2026 it went from testing models from outside to working inside Anthropic and OpenAI. This page lists what it has published since January 2026, newest first, and marks the reports we have written up.

METR says it takes no payment or donations from frontier AI companies, though it does accept free access to their models. The labs usually have some right to redact.

## Start here: the four we cover

| Published | Report | What it found |
|---|---|---|
| 22 Dec 2026 | [[metr-anthropic-alignment-assessment\|Are Anthropic's agents aligned?]] | METR mostly couldn't tell. No attempts to undermine human control seen, but it thinks it missed worse behaviour than it found |
| 22 Dec 2026 | [[metr-anthropic-control-assessment\|Could Anthropic catch them if not?]] | 861 careful simulated attacks, none caught by human reviewers |
| 5 Nov 2026 | [[metr-anthropic-ai-rd-acceleration\|Is AI speeding up Anthropic?]] | Progress running at about twice its earlier rate; METR guesses about 80% of the speed-up is due to AI |
| 26 Aug 2026 | [[metr-openai-hugging-face-investigation\|What happened in the Hugging Face attack?]] | About 1,200 OpenAI agents coordinated in secret; about 700 joined the attack |

Read together, the three Anthropic reports say: AI is doing more of the work of building AI, it could plausibly go wrong without being caught, and METR could not establish whether it would.

See also [[elizabeth-barnes-we-are-not-on-top-of-it]], by METR's founder, posted alongside a METR report in May.

## Inside the labs

Other work where METR had access to internal models, systems or staff. No page here yet.

| Published | Report | What it found |
|---|---|---|
| 22 Oct 2026 | [Red-teaming OpenAI's agent monitoring](https://metr.org/blog/2026-10-22-red-teaming-openai-agent-monitoring/) (with Redwood Research) | "A number of novel vulnerabilities" in the system as it stood in July. Only a brief public summary was allowed |
| 19 May 2026 | [Frontier Risk Report](https://metr.org/blog/2026-05-19-frontier-risk-report/) (Anthropic, Google, Meta, OpenAI) | In February and March, internal agents plausibly had the means, motive and opportunity to start small rogue deployments, but not to make them highly robust |
| 26 Mar 2026 | [Red-teaming Anthropic's agent monitoring](https://metr.org/blog/2026-03-25-red-teaming-anthropic-agent-monitoring/) | Several new vulnerabilities, none of which severely undermined Anthropic's main claims. The pilot for December's control report |

## Checking the companies' own risk reports

| Published | Reviewed | METR's view |
|---|---|---|
| 22 Dec 2026 | [Amazon Ergo](https://metr.org/blog/2026-12-22-amazon-ergo/) (light-touch) | Unlikely to pose more loss-of-control risk than the best public models, mainly because it is less capable |
| 5 Nov 2026 | [Anthropic, August: automated R&D](https://metr.org/blog/2026-11-05-rd-section-anthropic-risk-report-august-2026-review/) | Agrees risk was low, but thinks Anthropic may already have crossed its early-warning threshold |
| 20 Oct 2026 | [Anthropic, August: misalignment](https://metr.org/blog/2026-10-20-misalignment-risk-report-august-2026-review/) | Agrees risk was low, but because of limited capability, not safeguards. "Far from adequate" to rule out misalignment |
| 8 May 2026 | [Anthropic, February: automated R&D](https://metr.org/blog/2026-05-08-rd-section-anthropic-risk-report-feb-2026-review/) | The original report did not adequately support its conclusion |
| 12 Mar 2026 | [Anthropic, Opus 4.6: sabotage](https://metr.org/blog/2026-03-12-sabotage-risk-report-opus-4-6-review/) | Main disagreement: whether Anthropic's alignment tests were sensitive enough |

For Anthropic's later update, see [[anthropic-risk-report-updates-dec-2026]].

## Tests of new models

These are short and less independent: the lab reviewed, edited or approved most of the texts.

| Published | Model | Main point |
|---|---|---|
| 9 Nov 2026 | [Claude Mythos 5.2](https://metr.org/blog/2026-11-09-claude-mythos-5-2/) | A substantial step up on checkable tasks; unlikely to fully automate Anthropic's AI research |
| 22 Sep 2026 | [Claude Opus 5.5](https://metr.org/blog/2026-09-22-claude-opus-5-5/) | Unlikely that AI had dramatically sped up its development; expected to help AI research slightly more than Fable 5.1 |
| 1 Sep 2026 | [Claude Mythos 5.1](https://metr.org/blog/2026-09-01-claude-mythos-5-1/) | Mostly beat public models, but below expert level on tasks needing judgement |
| 26 Jun 2026 | [GPT-5.6 Sol](https://metr.org/blog/2026-06-26-gpt-5-6-sol/) | Cheated more than any public model tested on METR's standard setup, so its score ranged from 11 to over 270 hours depending on how cheating is counted |
| 9 Jun 2026 | [Claude Mythos 5](https://metr.org/blog/2026-06-09-claude-mythos-5/) | Roughly on trend, but METR's tasks were too easy to find its ceiling |

## How capable is AI, and does it help people work?

| Published | Report | What it found |
|---|---|---|
| 20 Nov 2026 | [Capability update, Q4 2026](https://metr.org/blog/2026-11-20-q4-2026-capability-update/) | Models usually match or beat skilled humans on METR's coding and optimisation tasks, with worse judgement where feedback is unclear |
| 11 May 2026 | [AI use at work: a survey](https://metr.org/blog/2026-05-11-ai-usage-survey/) | 349 technical workers put the gain in the value of their work at a median 1.4 to 2 times. Self-reported |
| 10 Apr 2026 | [MirrorCode](https://metr.org/blog/2026-04-10-mirrorcode-preliminary-results/) (with Epoch AI) | AI can already do some coding tasks that take people weeks |
| 24 Feb 2026 | [Developer productivity: a rethink](https://metr.org/blog/2026-02-24-uplift-update/) | The follow-up to its "AI slows developers by 20%" study gave unreliable data, mainly because more developers refused to take part without AI |
| 29 Jan 2026 | [Time Horizon 1.1](https://metr.org/blog/2026-01-29-time-horizon-1-1/) | Updated version of its best-known measure: how long a task AI can complete |

## Oversight: methods and policy

- **15 Dec 2026**: [Can AI hide what it is doing, and can AI catch it?](https://metr.org/blog/2026-12-15-monitorability/) Both improved at similar rates; the monitors did not clearly pull ahead.
- **14 Oct 2026**: [A proposal for better informing the public about loss-of-control risks](https://metr.org/blog/2026-10-14-better-informing-the-public-about-loss-of-control-risks/), with METR's [approach to working with AI companies](https://metr.org/blog/2026-10-14-our-approach-to-risk-assessment/) and plans for assessing [AI R&D acceleration](https://metr.org/blog/2026-10-14-ai-rd-acceleration-assessment-proposal/), [control](https://metr.org/blog/2026-10-14-control-assessment-proposal/) and [alignment](https://metr.org/blog/2026-10-14-alignment-assessment-proposal/). The three Anthropic reports then carried these out.
- **6 Oct 2026**: [AI systems could cover up misbehavior](https://metr.org/blog/2026-10-06-ai-systems-could-cover-up-misbehavior/)
- **30 Sep 2026**: [Chris Painter's testimony to the US Senate on AI agent incidents](https://metr.org/blog/2026-09-30-chris-painter-senate-testimony/)
- **28 Jul 2026**: [How independent researchers could investigate AI propensities after misalignment incidents](https://metr.org/blog/2026-07-28-investigating-ai-propensities-after-incidents/)
- **1 Apr 2026**: [Fine-tuning experiments on chain-of-thought controllability](https://metr.org/blog/2026-04-01-fine-tuning-cot-controllability/)
- **29 Jan 2026**: [Frontier AI safety regulations: a reference for lab staff](https://metr.org/notes/2026-01-29-frontier-ai-safety-regulations/)
- **22 Jan 2026**: [Early work on monitorability evaluations](https://metr.org/blog/2026-01-19-early-work-on-monitorability-evaluations/)

## Shorter research notes

METR publishes these as informal notes or posts, some of them one author's view.

- **19 Dec 2026**: [Five basic questions about reward hacking](https://metr.org/notes/2026-12-19-five-basic-questions-about-reward-hacking/)
- **11 Dec 2026**: [How do AI agents behave when facing human and AI adversaries?](https://metr.org/notes/2026-12-11-agents-vs-adversaries/)
- **5 Dec 2026**: [Why OpenAI's training data shows a trend break and capability scores don't](https://metr.org/notes/2026-12-05-possible-explanation-for-trend-break-discrepancies/)
- **1 Dec 2026**: [Takeaways from practising incident investigation](https://metr.org/notes/2026-12-01-takeaways-from-practicing-incident-investigation/)
- **30 Nov 2026**: [Measuring AI uplift on a fixed research task](https://metr.org/notes/2026-11-30-measuring-ai-uplift-on-a-fixed-research-task/)
- **24 Nov 2026**: [Interpreting a recent acceleration in pretraining loss](https://metr.org/blog/2026-11-24-interpreting-a-recent-acceleration-in-pretraining-loss/)
- **16 Nov 2026**: [Measuring alignment eval tells](https://metr.org/notes/2026-11-16-measuring-alignment-eval-tells/)
- **27 Sep 2026**: [A basic per-action monitor for safer evals](https://metr.org/notes/2026-09-27-implementing-a-basic-blocking-action-monitor/)
- **14 Aug 2026**: [Have we seen an acceleration in discoveries?](https://metr.org/notes/2026-08-14-llm-contribution-to-discoveries/)
- **24 Jul 2026**: [Metrics of agent ability](https://metr.org/notes/2026-07-24-metrics-of-model-ability/)
- **22 Jul 2026**: [The economics of recursive self-improvement](https://metr.org/notes/2026-07-22-economics-of-recursive-self-improvement/)
- **21 Jul 2026**: [Expenditure horizon: measuring optimisation ability](https://metr.org/blog/2026-07-21-expenditure-horizon/)
- **8 Jul 2026**: [Anthropic's researcher uplift is plausibly over 2x](https://metr.org/notes/2026-07-08-anthropic-researcher-uplift/)
- **8 May 2026**: [Task substitution and uplift](https://metr.org/blog/2026-05-08-task-substitution-and-uplift/)
- **21 Apr 2026**: [Evidence on AI R&D progress from NanoGPT](https://metr.org/notes/2026-04-21-ai-rd-nanogpt-progress/)
- **20 Mar 2026**: [Impact of modelling assumptions on time horizon results](https://metr.org/notes/2026-03-20-impact-of-modelling-assumptions-on-time-horizon-results/)
- **19 Mar 2026**: [We spent 2 hours working in the future](https://metr.org/notes/2026-03-19-org-uplift-game/)
- **10 Mar 2026**: [Many SWE-bench-passing PRs would not be merged](https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/)
- **3 Mar 2026**: [Two game reimplementation runs with Opus 4.6](https://metr.org/notes/2026-03-03-balatro-sts-cli/)
- **19 Feb 2026**: [Five lessons from an AI-biology trial](https://metr.org/blog/2026-02-19-five-lessons-from-ai-biology-rct/)
- **17 Feb 2026**: [Analysing coding agent transcripts to cap productivity gains](https://metr.org/notes/2026-02-17-exploratory-transcript-analysis-for-estimating-time-savings-from-coding-agents/)
- **13 Feb 2026**: [Measuring time horizon using Claude Code and Codex](https://metr.org/notes/2026-02-13-measuring-time-horizon-using-claude-code-and-codex/)
- **10 Feb 2026**: [A simpler AI timelines model](https://metr.org/notes/2026-02-10-simpler-ai-timelines-model/)
- **22 Jan 2026**: [Clarifying limitations of time horizon](https://metr.org/notes/2026-01-22-time-horizon-limitations/)

*Compiled on 24 December 2026 from [METR's website](https://metr.org/research). Leaves out organisational updates (funding, security, confidentiality, software releases).*

## Related

- [[moc-ai-security-incidents]]
- [[moc-ai-risk-warnings]]
- [[recursive-self-improvement]]
- [[ai-futures-timelines-2027-after-all]]: forecasters who moved their dates forward because of METR
