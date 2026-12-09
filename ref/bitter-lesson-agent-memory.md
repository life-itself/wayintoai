---
created: 2026-12-06
author: Arjun Kumar
tags: [agent-memory, ai-agents, harness, search, benchmarks, bitter-lesson]
newsletter_sent: 2026-12-09
newsletter_url: https://wayintoai.com/weekly/2026-w50
---

# The bitter lesson for agent memory

**Summary:** Don't build a clever memory system. Keep a raw, append-only log of everything the agent has seen and let the agent search it at question time, with full-text search and SQL. On the main memory benchmarks this matches or beats specialised systems (Mem0, Supermemory, Letta, compaction), costs far less, and gets better as models get stronger. It is [[bitter-lesson]] applied to memory: general search beats hand-built structure.

![The bitter lesson for agent memory](https://screenshotit.app/https://hatchery.build/blog/the-bitter-lesson-for-agent-memory)

## Links

- **Essay:** [The bitter lesson for agent memory](https://hatchery.build/blog/the-bitter-lesson-for-agent-memory) (Hatchery blog, 2 Dec 2026)
- **Original:** Rich Sutton, [[bitter-lesson|The Bitter Lesson]] ([essay](http://www.incompleteideas.net/IncIdeas/BitterLesson.html))
- **Code:** [clavia-labs/agent-memory-benchmarks](https://github.com/clavia-labs/agent-memory-benchmarks), built on the [Tardigrade](https://tardigrade.sh/docs/libraries/log) agent framework ([repo](https://github.com/clavia-labs/tardigrade))

## The argument

Most memory systems compress experience when it arrives: they extract "facts", write summaries, build graphs or wikis. But at that point the system doesn't know what question will be asked later, so it throws away detail that may turn out to matter. Kumar's alternative is to compress nothing, keep everything verbatim, and do the work at query time, when the agent knows what it is looking for. The agent searches in a loop ("closed-loop") until it has enough.

> "Memory systems should focus on reducing the cost of search over an immutable event log."

## Key results

- **DolphinBench:** raw log 85.7% at $4.73, against Supermemory 83.0% ($71.18) and Mem0 70.7% ($96.21). So similar or better scores at a fraction of the cost.
- **Scales with model strength:** on DolphinBench, from 87.2% to 93.8% as the model goes from GPT-6 Luna to GPT-6.1 Sol. "Stronger models are better at writing SQL queries and this translates directly into recall scores."
- **Not a clean sweep:** on LongMemEval V2 the raw log (79.8%) trails a grep-over-transcripts system (81.2%), which is the same idea with a cruder tool.
- **Wikis help weak models only:** overnight ("sleep-time") wiki consolidation adds +0.134 on Haiku 5.5 and nothing (−0.011) on Opus 5.5. "Wikis act as a scaffold for weaker models."

Future work they sketch: a hot cache and an index of pointers on top of the raw log, which stays the lossless source of truth.

## What is the "event log"?

In practice, yes: mostly the conversation transcript, stored verbatim. The essay's diagram says "every turn, verbatim", but it never gives a schema, so the detail comes from the benchmark code.

- **Where it lives:** Tardigrade is event-sourced. Every agent thread has a durable journal of typed events in SQLite. The `log` library gives the agent three tools over that journal: `log_describe` (which event types and fields exist), `log_search` (SQLite FTS5 keyword search, porter stemming, no embeddings) and `log_query` (read-only SQL).
- **One log per thread:** messages carry no thread ID. Each thread gets its own SQLite file, so a message belongs to whichever thread's file it was written to. In the single-log setup, all of a user's history goes into one "main" thread and the agent searches only that one. The multi-session variant keeps one file per session plus a shared index (`sessions` and `turns` tables keyed by `session_id`), so the agent can search across sessions.
- **What goes in, per benchmark:** past messages are written into the journal as plain events, with no LLM processing. DolphinBench stores each user message as a `MessageLog` event (`{ seq, date, content }`). BEAM stores each turn as a `TurnLog` (`{ seq, role, content, … }`). LongMemEval stores each past session as a `SessionLog`.
- **Is it more than chat?** In principle. The journal also records the agent's own runtime events (tool calls and results, effects, retries), and the CL-Bench example finds schema details at "event positions 67-68", which looks like earlier tool output. But for the recall benchmarks, what the agent searches is essentially the earlier conversation, stored as rows in SQLite.
- **"SQLite log" vs database:** a SQLite log is an ordinary SQLite database file used append-only. A normal database holds current state: rows get updated and deleted, so the past is overwritten (`user.city` goes from London to Paris and London is gone). A log adds a new numbered row for each thing that happens and never edits one, so the history stays ("lives in London" at row 12, "moved to Paris" at row 340). "Log" is how the file is used; SQLite is the storage, which gives you SQL and full-text search over that history. Tardigrade's table is roughly `events(seq, event as JSON)`, plus a full-text (FTS5) index over the same rows.
- **No new retrieval technology:** this is old-school search over a transcript (keyword search plus SQL), driven by a strong model. The point is how far that gets you without the usual memory machinery. Compare [[artem-grep-is-dead]], which went the other way (a search index on top of notes).

### Example: several chats archived this way

A hypothetical sketch. This is not how Claude or ChatGPT actually store chats.

```
 Claude / ChatGPT sidebar             One SQLite file per chat (thread)
 ────────────────────────             ─────────────────────────────────────────

 Chat A "Plan Lisbon trip" ─────────► chat-A.sqlite
                                      ┌─────┬──────────────────────────────────┐
                                      │ seq │ event (JSON, verbatim)           │
                                      ├─────┼──────────────────────────────────┤
                                      │  1  │ {user: "Plan 4 days in Lisbon"}  │
                                      │  2  │ {assistant: "Day 1: Alfama..."}  │
                                      │  3  │ {tool_call: search("trams")}     │
                                      │  4  │ {tool_result: "Tram 28 runs..."} │
                                      │  5  │ {user: "I'm vegetarian btw"}     │
                                      │  …  │ append only, never edited        │
                                      └─────┴──────────────────────────────────┘
                                        + full-text index over the same rows

 Chat B "Fix my Python bug" ────────► chat-B.sqlite   (same shape)
 Chat C "Draft cover letter" ───────► chat-C.sqlite   (same shape)

 Optional, for cross-chat memory:
                                      index.sqlite
                                      ┌──────────────────────────────────────┐
                                      │ sessions(session_id, date, preview)  │
                                      │ turns(session_id, seq, role, content)│
                                      └──────────────────────────────────────┘
                                        copied in from every chat file
                                        (one file to search all chats at once)


 Later, new chat D: "Book me a dinner in Lisbon"
 ──────────────────────────────────────────────
   agent ──search("vegetarian OR Lisbon")──► index.sqlite ──► hit: chat A, seq 5
         ──read(chat A, seq 1..6)─────────► chat-A.sqlite ──► "I'm vegetarian btw"
         ──► answers with veggie restaurants. No summary or "memory" was ever written.
```

Contrast with ChatGPT's memory feature, which pulls out a fact such as "User is vegetarian" while you chat and saves it. That is the compress-early approach the essay argues against: store nothing extra, and search the raw history only when a question needs it.
