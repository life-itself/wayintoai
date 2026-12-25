---
title: "Codebook: AI politics and alignment on LessWrong and the EA Forum, 2010–2020"
publish: false
created: 2026-12-25
---

# Codebook

Written on 25 December 2026, before any counting. Later changes are listed at the end with the reason.

## Corpus

- All public posts and comments on LessWrong and the EA Forum dated 1 January 2010 to 31 December 2020 (UTC), as each forum's API returns them. Drafts, deleted and rejected items are excluded.
- The unit is one post or one comment. Comments carry the title of the post they reply to.
- Today's LessWrong includes older material imported from elsewhere (for example Alignment Forum posts and some blogs). It is kept, since readers of the forum see it there.

## The definition that matters

**Political action** means collective action to control, slow or stop AI: movements, campaigns, protests, lobbying for limits, bans, moratoria, treaties, and binding regulation meant to slow, restrict or halt AI.

It does **not** mean think tanks, experts advising politicians, policy research, or careers in government. Those are **policy advice**, coded separately and never added to political action.

## Stage 1: keyword matching (by script)

- **AI terms:** AI, AIs, AGI, AGIs, artificial intelligence, artificial general intelligence, superintelligence, superintelligent, machine intelligence, FAI, UFAI, uFAI, seed AI, intelligence explosion, singularity.
- **Technical alignment terms (T):** friendly AI, friendliness, FAI, AI/value/intent/inner/outer alignment, alignment problem, alignment research, aligned AI/AGI, value learning, value loading, control problem, AI control, corrigible/corrigibility, coherent extrapolated volition, CEV, AI boxing, boxed AI, oracle AI, mesa-optimiser, agent foundations, technical AI safety, AI safety research, provably safe/friendly.
- **Political candidates (P):** an AI term within 200 characters of a control term. Control terms: ban, bans, banned, banning; moratorium/moratoria; prohibit; outlaw; make illegal; relinquish; treaty/treaties; regulate/regulation/regulator/regulatory; arms control; non-proliferation; lobby/lobbying; protest; activism/activist; political action/movement/pressure/campaign; public/mass/social movement; and slow, slowing, delay, halt, stop, pause, restrict followed within 60 characters by an AI term, or by research, development, progress, or technology.
- **Policy advice terms (A):** AI policy, AI governance, AI strategy, governance of AI, policymaker(s), policy research, advise/advising government(s), GovAI, CSET, Center for Security and Emerging Technology, with an AI term in the same item.

A keyword match is only a candidate. No political-action count is reported from keywords alone without its error rate.

## Stage 2: reading and coding P candidates

Each candidate gets one **topic** code:

| Code | Meaning |
|---|---|
| POL | Discusses political action (as defined above) to slow, stop, restrict or bind AI in general, or AI that could be dangerous |
| POL-NARROW | Political action on a narrow AI use only (for example autonomous weapons, self-driving cars, facial recognition, privacy law) |
| SLOW-NONPOL | Slowing or stopping AI by other means: secrecy, researchers choosing not to publish or work, persuading individual researchers, funding choices, sabotage or violence |
| ADVICE | Policy research, advice, governance strategy or government careers, with no call for or assessment of political action |
| NONE | False match: no AI control topic |

If an item fits POL and another code, POL wins.

POL items get one **stance**:

| Code | Meaning |
|---|---|
| FOR | Argues that political action should be tried, supported or taken seriously |
| AGAINST | Argues that it would fail, backfire or be the wrong priority |
| MIXED | Gives real weight to both sides, or supports it only under conditions that don't yet hold |
| MENTION | Mentions, asks or describes without taking a side |

and any number of **reasons**:

- Against: IMPOSSIBLE (coordination or enforcement can't work), DEFECTOR (one holdout or rival country wins), BACKFIRE (slows the careful, drives work underground, provokes a race), TOO-EARLY, REPUTATION (politicises the issue, makes the field look cranky, alienates researchers), INCOMPETENT (governments would do it badly), BENEFITS (delay costs lives or leaves other risks), PRIORITY (technical work or something else is a better use of effort), UNPERSUADABLE (the public or leaders won't listen), LIBERTY (needs tyranny or surveillance).
- For: BUYS-TIME, PRECEDENT (nuclear, biological, CFCs, cloning and so on), PUBLIC-REACHABLE, NECESSARY (technical work alone won't do), DANGER (the risk is bad enough to justify it), OTHER.

The stance is what the author says in that item. Quoting or summarising someone else is not the author's stance.

## Checks

1. Error rate of matching: a random sample of P, T and A matches is read, and the share of false matches reported by group.
2. Missed cases: a random sample of AI items that do **not** match P is read for political action that the search missed.
3. Coding reliability: a random sample is coded twice, independently, and agreement reported.

"Read" and "coded" here mean done by an AI model working to this codebook, not by a person. The findings note says so.

## Hope for alignment, and AI's benefits (question 4)

Not counted by keyword as a measure of belief. Candidates are found by search (probability estimates near alignment or risk terms; cure, disease, ageing, poverty, utopia near AI terms), then read. Published surveys of the community are preferred to single quotes. Examples are chosen to show the range, not the extremes.

## Funding (question 5)

Each Open Philanthropy grant on AI to the end of 2020 gets one code: TECHNICAL (alignment and safety research, including fellowships), POLICY (policy research, advice, governance, security studies), POLITICAL (campaigns, movements, lobbying for limits on AI), FIELD/OTHER (general support across types, community building, forecasting, media). The year is the year of award given in the source.

## Changes after counting began

- 25 December 2026, before coding: text inside quote blocks is dropped before matching, so an item is matched on its own words only. Page fetching for both forums was corrected twice; no terms changed.
- Styling code that comes with formulas on LessWrong is now removed before matching. A reader checking the sample spotted it. Removing it changed no counts.
- LessWrong posts, LessWrong comments and EA Forum items were coded in separate batches, and checked separately.
- The funding table has one extra code, LAB, for the 2017 grant to OpenAI. It is a grant to a company building AI, and none of the original codes fits it.
- LessWrong comments were coded in five date batches as they downloaded, by different readers, using the same rules. After the download finished, a separate reader who had not seen those codes coded a random 60 again.
- `political-items.csv` has a `close_call` column: "yes" where the reader marked the coding as a close call.
- One grant that the funding script had wrongly dropped (general support for the Future of Life Institute, October 2019) was added after a critic spotted it.
- One check was added: a reader judged how many of the 200 random LessWrong comments without a political match were about technical alignment, so that the two topics could be compared by reading as well as by keyword.
