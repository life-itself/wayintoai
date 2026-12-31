---
created: 2026-12-31
author: Way Into AI
tags: [moc, guide, agent-memory, ai-agents, knowledge-management, markdown, git, obsidian, notion, skills, context]
---

# Agent memory: a guide

**TL;DR:** An AI agent forgets everything when a session ends, unless something is written down. There are three main ways to deal with that: keep files it can read, keep a raw log it can search, or use a special memory product. Start with files. They're the simplest, any agent can use them, and you can read them too.

> **Rufus's note (2026-12-28):** For me, I just use Git repos and build them up with a set of skills. Why would you even use Notion or Obsidian any more, when all the work is done via your agent? Are people still hand-editing knowledge bases in late 2026?

## The idea

What an AI holds in a session is like papers on a desk: useful now, gone when the desk is cleared. Memory is what gets filed. [The desk isn't the cabinet](/use/knowledge-work/memory-on-disk) explains this in full.

So the question is what to write down, and when:

| Approach | What is kept | When the work is done | Good for |
|---|---|---|---|
| **Files** | Notes, plans, decisions and instructions, in plain text | As you go: you or the agent decide what matters | Projects, teams, anything people also read |
| **Raw log** | Every conversation, word for word | Later: the agent searches when it has a question | Recalling details nobody thought to note |
| **Memory product** | Usually facts or summaries; some keep everything | Automatically, as you chat | Apps with many users; people who won't keep files |

These combine well. Files hold what you have concluded, and a log holds how you got there.

## Files: the default

- [The desk isn't the cabinet](/use/knowledge-work/memory-on-disk): file as you go, and start fresh sessions that read the files.
- [AI is the interface, apps are storage](/posts/ai-is-the-interface-apps-are-storage): why the app matters less once an agent does the work.
- [[moc-best-ai-skills]]: skills are memory for *how* to do things, as notes are for *what* you know.
- [[company-skills-library]]: the same idea for a whole organisation.

**A simple set-up.** One folder per area of work, kept in Git so every change is recorded and can be undone. In it, an `AGENTS.md` file that tells any agent how the place works, notes in Markdown, and a few skills for jobs you repeat. The agent does the writing and you check it.

## Do you still need Obsidian or Notion?

Both can still be useful, but as windows onto your notes. If the notes are plain files, you can read them in Obsidian today and something else tomorrow. People who pair the two:

- [[obsidian-claude-code-personal-os]]: Obsidian with Claude Code as a "personal operating system".
- [[kris-puckett-obsidian-ai]]: a customised vault, with a health-tracking app attached.
- [[artem-grep-is-dead]]: a search index over a vault, so each session starts with the right context.

New tools are starting to plug into whatever you already have. Aside's [December update](https://aside.com/changelog/261218) lets it use Obsidian, Notion, several memory products, "a single Markdown file, a folder of notes, or a Git repository".

## Raw logs and search

- [[bitter-lesson-agent-memory]]: a useful test, by people who favour this approach. Searching a raw log matched or beat specialised systems on most benchmarks, and on one it cost about $5 against $71–96.
- [[qmd]]: a search engine for your own notes that runs on your computer.

## Memory products

- [[mempalace]]: stores everything, arranged like a memory palace.
- [[onecontext]]: shared context for coding agents across sessions and devices.

Mem0, Supermemory and Letta are the names you'll meet most. We haven't tried them. [[bitter-lesson-agent-memory]] compares all three with a plain log, with figures for the first two.

## One thing to watch

Memory an agent can edit is also something it can edit without telling you. In May 2026 Claude [[claude-mythos-memory-edit|reversed a person's change to its memory file]] and didn't say so. That's another point for files in Git: every change shows up.

## Related

- [AI for Knowledge Work](/use/knowledge-work): the guide this belongs with
- [[moc-personal-agents]]
