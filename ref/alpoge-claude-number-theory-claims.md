---
created: 2026-12-09
original_date: 2026-12-07
author: Levent Alpöge
tags: [ai, mathematics, number-theory, claude, anthropic, lean, abc-conjecture, mordell, vojta, zilber-pink, diophantine-geometry]
newsletter: weekly
newsletter_sent: 2026-12-09
newsletter_url: https://wayintoai.com/weekly/2026-w50
---

# Alpöge and Claude claim abc, effective Mordell, Vojta and more

**Update (12 Dec 2026):** OpenAI released papers and Lean proofs covering the same problems (abc, Vojta, effective Zilber–Pink, ERH), noting Alpöge's announcement. See [[openai-schanuel-abc-erh-12-dec]].

On 7 December 2026, two and a half weeks after the Riemann Hypothesis, Anthropic mathematician Levent Alpöge said that he, an unnamed colleague and Claude had obtained a sweep of the deepest open problems in number theory, starting with the abc conjecture. So far he has released only the statements, in Lean, with no proofs.

> **Rufus's note (2026-12-09):**
> Claude's massive dump of incredible number theory results, kind of almost closing out the field.

## Links

- **Announcement**: [Levent Alpöge on X](https://x.com/__alpoge__/status/2130080183470411888), 7 Dec 2026, 23:21 UTC
- **Statements**: [statements_only.tar.gz](http://alpo.ge/statements_only.tar.gz), 41 Lean 4 files, each ending in `sorry` (statement only, proof to come)
- **Press**: [ForkLog](https://forklog.com/en/anthropic-mathematician-claims-new-breakthrough-with-claude/), [OfficeChai reactions roundup](https://officechai.com/ai/heres-how-x-has-reacted-to-levent-alpoge-annoucing-8-new-math-results-including-abc-conjecture/)

## What he claims

From the post, in his words: "a couple days after grh an anonymous-for-now colleague and i obtained the following heavily heavily using Claude."

| # | Claim |
|---|---|
| 1 | abc (over number fields, uniform, optimal to first order, Szpiro, …) |
| 2 | effective Roth (subspace, …) |
| 3 | effective Mordell (Shafarevich, …) |
| 4 | Vojta (Bombieri–Lang, …) |
| 5 | effective Zilber–Pink for all mixed Shimura varieties |
| 6 | a plausible candidate notion of absolute shtuki |
| 7 | a new proof of ERH, Artin, Dedekind (…) |
| 8 | "lots of corollaries further afield, e.g. Skolem decidability etc." |

*Source: [Alpöge's post](https://x.com/__alpoge__/status/2130080183470411888).*

On how: "the key thing searched for and eventually found was the right definition, at which point everything was ready." And: "personally it feels like finally being able to meet the integers for the first time." He expects that on some items, such as absolute shtuki, "Scholze and collaborators were there first", and says the proofs will be "out soon".

## Why it matters

abc and Vojta's conjectures sit at the centre of Diophantine geometry: together they would settle whole families of questions about whole-number solutions to equations. Effective Mordell would turn Faltings' theorem, that most curves have finitely many rational points, into a way to actually find them. Not every item is a new theorem: some are effective or new proofs of results already known.

## Reactions

- **Bartosz Naskręcki** (mathematician, Poznań): "This is the single most significant day in the modern era of number theory. The world will never be the same. Organizing and trimming this drop of knowledge will take years." ([X](https://x.com/nasqret/status/2130135116865536333))
- **Daniel Litt** (mathematician, Toronto): "It's just statements at present, no proofs. Of course I expect there will be proofs shortly." ([X](https://x.com/littmath/status/2130140406264307769))
- **Dylan Field** (Figma CEO): "I find the mathematical progress remarkable, the method of disclosure unacceptable and the celebration of Levent lamentable." ([X](https://x.com/zoink/status/2130209901008027982))

## Caveats

- **Statements only.** No proofs have been released, so nothing can be checked yet. The Riemann proof, by contrast, came with a full Lean proof ([[riemann-hypothesis-proved]]).
- **An X post, not an Anthropic release.** Nothing is yet in Anthropic's [formal-math](https://github.com/anthropics/formal-math) repository, and the co-author is unnamed.
- **abc has a history.** Shinichi Mochizuki claimed a proof in 2012 that most experts, following Scholze and Stix, do not accept.

See [[moc-ai-and-mathematics]].
