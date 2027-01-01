# Way Into AI - Logging Skill

This skill documents how to create log entries for the Way Into AI repository.

**Quick start**: Read the sections below when adding entries. For workspace instructions, see `AGENTS.md`.

## Repository Structure

```
wayintoai/
├── logs/           # Daily logs with wiki links
│   └── YYYY-MM-DD.md
├── ref/            # Detailed reference entries
│   └── topic-name.md
├── links/          # Quick link collections
├── backlog/        # Items to process
└── SKILL.md        # This file
```

## Log Entry Process

### 1. Determine Entry Type

**Full reference entry:**
- Use when topic warrants detailed documentation
- Include frontmatter, links, screenshots, full context
- File location: `ref/topic-name.md`

**Simple log entry:**
- Use for quick notes, links without deep dive
- Just bullet point in daily log
- No separate ref file

### 2. Creating Reference Entries

**Default: Keep it concise**
- Brief description + screenshot is often enough
- Add detail only when specifically requested or clearly warranted
- Avoid massive essays unless the topic demands it

**File naming:**
- Use descriptive, URL-friendly names
- Examples: `msgvault.md`, `inference-sh.md`, `pi.dev.md`
- Hyphens for multi-word names

**Frontmatter (required):**
```yaml
---
created: YYYY-MM-DD  # Date the entry was added to the repo (required)
author: Author Name (if applicable)
tags: [tag1, tag2, tag3]
---
```

**Important**: The `created` field should always be set to the date the entry was added to the repository in `YYYY-MM-DD` format, not the original publication date of the content.

**Minimal content structure** (default):
1. **Title (H1)** - Project/tool name
2. **Tagline/Description** - One-sentence summary
3. **Screenshot** (if web-based) - Using `screenshotit.app/URL` — **place immediately after the tagline, before Links**
4. **Links section** - Website, GitHub, docs, announcement
5. **Overview** - Brief what/why (2-3 paragraphs)
6. **Key Features** (optional) - If notable
7. **Use Cases** (optional) - If helpful

**Comprehensive structure** (when requested or clearly warranted):
- Add: Why It Exists / Why Interesting
- Add: Technical Details (stack, architecture, specs)
- Add: Detailed sections on features, philosophy, comparisons
- Add: Related topics, commentary, significance

**YouTube videos:** put the bare YouTube URL on its own line; Flowershow renders it as an embed. No iframe or screenshot needed.

**Screenshots (REQUIRED for web content):**
- **ALWAYS include for web-based tools, articles, or any public URL — except tweets**
- **Skip tweets (x.com / twitter.com):** X blocks screenshotit.app, which returns an "Access to x.com was denied" 403 image. Quote the tweet text instead.
- Use screenshotit.app: `https://screenshotit.app/{url}`
- Format: `![Description](https://screenshotit.app/https://example.com/)`
- **Place immediately after title/tagline, BEFORE the Links section**
- Service auto-caches, provides stable URLs
- Advanced options: `@full`, `@mobile`, `@refresh`
- Examples:
  - Website: `![Tool](https://screenshotit.app/https://dmux.ai/)`
  - Article: `![Article](https://screenshotit.app/https://anthropic.com/news/article)`

**Papers: show the first page.** For a paper, a crop of page 1 (title, byline, abstract) usually looks better than a screenshot of the repo. Optional, not a rule. `pdftoppm -f 1 -l 1 -r 150 -x 100 -y 100 -W 1075 -H 755 -png paper.pdf out`, then save to `assets/<slug>-paper.png`.

**Releases with several results: open with "How big is each result?"** A table near the top with the result, what it says in plain words, and how big it is if it holds. Say whose ranking it is. It gives readers the point in seconds and doubles as raw material for a tweet. Example: `ref/openai-cosmic-censorship-grand-riemann-31-dec.md`.

**Writing a summary or tweet of a big result** (pattern from a post Rufus liked, 1 Jan 2027):
1. Open with the strongest consequence and a human detail (Hawking bet against this, twice), not the paper's title.
2. Explain the one idea needed in two short sentences: what a singularity is, what the old rule said.
3. Say what changed, then the strangest implication (same start, many futures).
4. End with "also in this release": one plain line per other result.

Borrow the shape, not the sirens or "broke Einstein's universe". Keep "if it holds" wherever nobody outside has checked.

### 3. Updating Existing Entries

**When to add updates:**
- User provides feedback after trying a tool/product
- New significant features or developments
- Changed assessment or experience report
- Corrections or clarifications

**Format for user feedback/experience:**
```markdown
> **[Name]'s note (YYYY-MM-DD):**  
> [User's feedback or experience report]
```

**Placement:**
- Add near the top, after "What Is It?" or similar intro section
- Before detailed features/documentation
- Use blockquote format with bold heading for visibility
- Don't add a "— Name" sign-off: the heading already says whose note it is, and repeating the name reads as unnatural

**Example:**
```markdown
> **Rufus's note (2026-02-26):**  
> After playing with this for a few weeks, haven't found it so satisfying yet. Maybe haven't got the knack.
```

For requested content updates, follow the repository's Git workflow above: commit completed work by default and push it unless it is newsletter work, which requires Rufus's approval before pushing. Include related assets and do not include unrelated existing changes.

**Passing reactions are not notes.** When Rufus shares a link with a quick remark ("massive political news"), don't publish it as a "Rufus's note". Use it in the text or as our own commentary, with the reason: "We see this as massive political news: …". Keep the dated note for real experience or considered feedback, as above.

**When NOT to update:**
- Minor typos or formatting fixes (batch these)
- Speculative changes without verification
- Opinions that contradict documented facts (add as separate note instead)

### 4. Daily Log Entries

**File location:** `logs/YYYY-MM-DD.md`

**Format:**
```markdown
# YYYY-MM-DD

## [[ref-file-name]] - Short Title

Brief description with key details. Maximum 1-2 sentences.
```

**Wiki links:**
- Use Obsidian-style: `[[filename]]` (without `.md`)
- Links resolve to ref/ entries
- **Keep description to 1-2 sentences maximum** — concise but captures the essence

### Featuring and newsletter selection

Record editorial selection on the canonical post or reference entry:

```yaml
featured: true
newsletter: standalone
```

- `featured: true` means selected for homepage coverage. The homepage is manually curated: also add its link to the existing post list in `index.md`. Metadata alone does not change the site.
- `newsletter: weekly` means a candidate for the weekly roundup.
- `newsletter: standalone` means strong enough to consider for a dedicated email; it can still be included in the weekly roundup if no dedicated email is sent.
- Omit `newsletter` when there is no selection. These values record editorial intent, not approval to send or evidence of delivery.

Keep the selection on one canonical item to avoid counting both a reference entry and its write-up. In a daily log, point to the selected item using repository-relative paths:

```yaml
newsletter_candidates:
  - posts/2026-09-18-typesafe-jev-system-one.md
```

For a log-only item, add a small reference entry when selecting it for newsletter coverage, put the selection metadata there, and link it from the log. This keeps selection at item level when a day contains several entries. Log prose remains limited to 1–2 sentences per entry.

During newsletter preparation, find candidates with `rg -n '^newsletter: (weekly|standalone)$' posts ref`, then read each item. After an item is actually emailed, add `newsletter_sent: YYYY-MM-DD` and, when available, `newsletter_url` to the canonical item; skip sent items by default in subsequent reviews. Selection and delivery are manual; no email automation is implied. The infrastructure changelog's `promote` flag remains a separate convention.

### Laws, bills and treaties

Follow [docs/law-pages.md](docs/law-pages.md): one-sentence bullets first, then a summary, then verbatim excerpts, with a long full text on its own page.

### Politicians and AI limits

The `ref/politicians-ai-*.md` pages are built from data. Don't edit them by hand.

1. Add the person or statement to `data/politicians-ai/us-congress.yaml` (Congress) or `us-states.yaml` (other US politicians). Outside the US, use `europe.yaml` or `world.yaml`. Add new bills and sponsors to `us-bills.yaml`. Change a page's words in its `*-page.md` file. `build.py` also redraws every chart and map (`charts.py`); when a country signs the joint call, add it to `SIGNED` there. `us-roles.yaml` lists the party and committee leaders who get a ring in the seat chart. `us-members.yaml` lists all 535 seats, so update it when a seat changes hands. `explorer.py` and `explorer.html` make the interactive chart, `ref/politicians-ai-congress.html`; its links need the `.html`, and Flowershow breaks a `?` in an embed address.
2. Pick categories from the list in `build.py`. A company-held off switch is `rules`; a government or court power is `power`. If the words are vague, use the closest category and explain why in `reading`. Use `note` for plain context. Opponents get `nopause` (rejects a pause or slowdown) or `norules` (resists binding rules on AI developers). Praising AI or wanting to beat China is not enough, and always note any limit the person does back.
3. Prefer the politician's own site, a transcript, bill text or their post on X. If someone else transcribed a video, name them in `via`.
4. Run `python3 data/politicians-ai/check.py` to test each quote against its source, then `python3 data/politicians-ai/build.py`.
5. The UK superintelligence bill page, `ref/uk-artificial-superintelligence-bill.md`, is built the same way: signatories are in `uk-letter.yaml`, the words in `uk-bill-page.md`.
6. Update `ref/moc-politicians-ai-pause.md` if the person is a head of government, a legislative leader or a senator who backs a pause or ban.

### 5. Git Workflow

**Add files:**
```bash
cd ~/src/datopian/wayintoai
git add logs/YYYY-MM-DD.md ref/new-entry.md
```

**Commit message format:**
```
Add [topic] reference and YYYY-MM-DD log

- Created ref/topic.md: detailed reference for [description]
- Added logs/YYYY-MM-DD.md: daily log with [[topic]] wiki link
- [Key details about the entry]
- [Any notable features/context]
```

**Beads sync:** `git push` also pushes the Beads Dolt data (`refs/dolt/data`) via `.beads/hooks/pre-push`. If the hook reports a failure, run `bd dolt push` by hand.

Push the commit as part of completing the requested content task, except for newsletter work, which needs Rufus's approval before push. The pre-push hook also syncs Beads; if it reports a failure, run `bd dolt push` by hand.

## Examples

### Full Reference Entry (msgvault)

**Created files:**
- `ref/msgvault.md` - Full reference
- Updated `logs/2026-02-04.md` - Added wiki link

**Features:**
- Frontmatter with created date, author, tags
- Links to GitHub, announcement tweet
- Overview, key features, why interesting
- Technical details, context

**Log entry:**
```markdown
## [[msgvault]] - Local-first Email Archive

Wes McKinney (pandas/Arrow creator) built msgvault: local-first email archive 
powered by DuckDB with MCP server for AI agent integration. Handles 20 years 
of Gmail (2M emails, 150K attachments) in a single Go binary.
```

### Full Reference with Screenshot (inference.sh)

**Created files:**
- `ref/inference-sh.md`
- Updated `logs/2026-02-04.md`

**Special:**
- Included screenshot via `screenshotit.app`
- Hyphenated filename for domain name

**Screenshot:**
```markdown
![inference.sh homepage](https://screenshotit.app/https://inference.sh/)
```

### Domain/URL in Filename (pi.dev)

**Filename:** `pi.dev.md`
- Preserves dot for domain names
- User explicitly requested this format

## Guidelines

**Post authors:** Every post in `posts/` (except `posts/index.md`) needs `authors` in its frontmatter. For posts by Rufus Pollock, use `authors: [rufus-pollock]`. Flowershow links this to `authors/rufus-pollock.md` and displays its `title` and `avatar` in the post header. Keep profile details and the Gravatar URL on that shared author page. For another author, create a separate profile page and use its filename stem in `authors`; the singular `author` field used by reference entries does not configure Flowershow post bylines.

**Conciseness:**
- Log entries: 1-2 sentences capturing essence
- Reference entries: comprehensive but organized
- Use headers to break up long content

**Essays:** keep them short, and use the `[!pullquote]` callout with share links for pull quotes: [docs/essays.md](docs/essays.md).

**Paragraphs, numbers and charts** (posts and refs): follow [docs/numbers-and-charts.md](docs/numbers-and-charts.md).
- Paragraphs of at most about 60 words; break where the thought turns.
- Three or more comparable figures go in a small Markdown table with a source caption, not a sentence.
- Where it shows the point faster, add a small house-style SVG chart in `assets/` next to the table.
- Every image we make (chart, diagram, map) carries a small Way Into AI logo and `wayintoai.com`, bottom left: copy the snippet in [Sign every image we make](docs/numbers-and-charts.md#sign-every-image-we-make).

**Links:**
- Always include primary website
- GitHub if open source
- Announcement tweet/blog post if relevant
- Related documentation

**Tags:**
- Be specific and useful for search
- Include: technology stack, category, key features
- Examples: `[ai-agents, platform, durable-execution]`

**Images the user supplies** (pasted into chat or as files): save to `assets/<slug>.png` (a pasted image is only on the clipboard; see the weekly-roundup skill for the `osascript` one-liner), embed near the top of the ref with descriptive alt text and a one-line italic caption.

**Source documents (PDFs, papers, reports, books):** by default, don't save a copy in the repo. Link to the original, and add a Wayback Machine snapshot (`https://web.archive.org/save/<url>`) if it might move or disappear. If you download a PDF to read it, keep it in a scratch directory outside the repo. Committing a copy is fine when Rufus asks for it, and you can suggest it when a source has no stable public copy or might vanish. Keep files in `assets/` under about 1 MB; ask before committing anything larger. Check `git status` for stray large files before committing.

**Screenshots:**
- Only for web-based tools/platforms
- Use screenshotit.app for automatic caching
- **Place at the TOP** of the ref file — after title/tagline, before Links and all other sections

## Tools

**screenshotit.app:**
- URL-based screenshot service
- Format: `screenshotit.app/https://example.com/`
- Modifiers: `@full`, `@mobile`, `@refresh`
- See: https://github.com/flowershow/screenshotit

**Obsidian wiki links:**
- `[[filename]]` - links to ref/filename.md
- No need for path or extension
- Works in Obsidian and compatible Markdown renderers

## Workflow Checklist

- [ ] Decide: full reference or simple log entry?
- [ ] If reference: create `ref/topic-name.md` with frontmatter
- [ ] If reference: include links, overview, features
- [ ] If web tool: add screenshot via screenshotit.app
- [ ] Paragraphs ≤ ~60 words; 3+ comparable figures in a table (chart if it helps)
- [ ] Update `logs/YYYY-MM-DD.md` with wiki link entry
- [ ] Stage only the files changed for this entry, including related assets
- [ ] Commit with a descriptive message; push unless this is newsletter work awaiting approval

## Notes

- Filename format can vary (hyphens, dots) based on topic
- User may specify preferred filename format
- Always use Obsidian wiki link syntax in logs
- Screenshots are optional but recommended for web tools
- Maintain consistent frontmatter format
