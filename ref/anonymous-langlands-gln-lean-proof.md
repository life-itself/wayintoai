---
created: 2026-12-31
original_date: 2026-12-29
author: Anonymous ("constantterm")
newsletter: weekly
tags: [ai, mathematics, langlands-program, number-theory, lean, formal-verification, riemann-hypothesis, fontaine-mazur, automorphic-forms, anonymous, andrew-sutherland, major-news]
newsletter_sent: 2026-12-31
newsletter_url: https://wayintoai.com/weekly/2026-w53
---

# Someone has anonymously posted a proof of a huge part of the Langlands program

On 29 December 2026 an unnamed account put 18 million lines of computer-checkable proof on GitHub. It claims a large part of the Langlands program, often called a "grand unified theory" of mathematics. Early checks at MIT have found nothing wrong with the logic. Nobody has yet confirmed that the statements proved are the famous ones they are named after.

**Update (31 Dec 2026):** OpenAI has released [its own proof of much the same core](/ref/openai-cosmic-censorship-grand-riemann-31-dec), with 39 papers explaining it. It is a separate release and doesn't mention this one.

![The anonymous repository on GitHub](https://screenshotit.app/https://github.com/constantterm/gln)

## Links

- **The proof**: [github.com/constantterm/gln](https://github.com/constantterm/gln), 29 Dec 2026
- **Independent check**: [Andrew Sutherland's audit page](https://math.mit.edu/~drew/gln/) (MIT), last updated 30 Dec, 15:40 UTC
- **News**: [Scientific American](https://www.scientificamerican.com/article/was-maths-grand-unified-theory-just-solved-by-ai/) and [The Decoder](https://the-decoder.com/someone-may-have-proved-part-of-the-grand-unified-theory-of-mathematics-with-ai/), both 29 Dec

## What it is

The Langlands program is a web of conjectures, begun by Robert Langlands in the 1960s, linking two distant parts of mathematics: number theory (whole numbers and equations) and the study of highly symmetric functions. A proof on one side becomes a tool on the other. Wiles's proof of Fermat's Last Theorem came from one small piece of this link.

There is no paper. The whole announcement is one paragraph, signed "anonymous" and dated "12/25/66–12/25/26". It lists:

- **Langlands reciprocity for GLₙ over number fields**: the dictionary between the two sides, for a central family of cases.
- **The grand Riemann hypothesis**, a far-reaching generalisation of the Riemann hypothesis.
- **Ramanujan, Selberg and Fontaine–Mazur (for abelian varieties)**, and more. Each is a famous problem in its own right.

It is not the whole program. The claims are about GLₙ, the "general linear" groups, and Langlands's conjectures cover many others.

## What has been checked

| Question | Status on 30 December |
|---|---|
| **Does the proof follow, step by step?** | 6 of 8 automatic checks passed. The other 2 gave no verdict, because the files were too big for the checking program. "Nothing was rejected" |
| **Do the statements mean what their names say?** | Not known. Sutherland calls this "a separate question, which these checks do not answer" |
| **Has it been peer reviewed?** | No |

*From Sutherland's audit page.*

The second question is the big one. The definitions and statements run to 37,779 lines, and experts have to read them. A flawless proof of a subtly wrong statement would not settle the conjecture.

## Who did it?

Nobody has said, and the README doesn't mention AI. Most people assume AI was heavily involved: Scientific American says every proof on this scale so far has come from internal models at OpenAI or Anthropic.

Speculation centres on Levent Alpöge, the Anthropic mathematician behind [[riemann-hypothesis-proved|the Riemann proof]]. The style is like his, and a comment in the code mentions "Alpöge–Anonymous–Claude". The Decoder calls that "hardly proof of authorship". We found no comment from him, Anthropic or OpenAI.

One detail from the audit page: Sutherland's team built the files on 28 December, before the repository went public. So they seem to have been given it in advance.

## Why it matters

- **If it holds, it may be the biggest result yet in this run.** The [Birch and Swinnerton-Dyer](/ref/openai-birch-swinnerton-dyer-full-conjecture) and Riemann proofs each settled one problem. This would give mathematicians a tool for many.
- **Nobody has explained it.** There are 18 million lines, no paper and no author to ask. Checking that a proof is right and understanding it are now separate jobs.

## Related

- [[moc-ai-and-mathematics]]: the running record
- [[alpoge-claude-number-theory-claims]]: Alpöge's December claims
- [[openai-schanuel-abc-erh-12-dec]]: OpenAI's proof of the extended Riemann hypothesis
- [[tao-fields-medalists-ai-mathematics-declaration]]: 25 Fields Medallists on what this does to their field
