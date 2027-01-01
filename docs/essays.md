# Essays

Short rules for posts in `posts/`. Voice is in [brand.md](brand.md); paragraphs, tables and charts are in [numbers-and-charts.md](numbers-and-charts.md).

- **Keep it short.** Cut anything the argument survives without. One good example beats three.
- **Pull quotes:** one or two sentences that stand alone, the sharpest in the piece. One per essay, two or three in a long one, well spread out. A pull quote can repeat a line from the text: keep the line where it is and put the quote right below it.
- **No "For X" label in an essay.** The paste-ready reply (280 characters or fewer) goes on the [FAQ page](../understand/ai-risk-faq.md) only. Don't point to it from the essay either (no "there's a version to paste into a reply" line).
- **Use the callout,** not a plain blockquote, which is for other people's words:

```markdown
> [!pullquote]
> The quote.
```

Then run `python3 scripts/share_links.py`. It adds the share links, and refreshes them if the words change. A quote can be at most 255 characters, so that it fits on X with the link. The styling is in `custom.css`, under "Pull quote".
