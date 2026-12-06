---
title: "Notes: don't make me wait, and other harness lessons from a demo call"
publish: false
---

Rough notes from Rufus, 2026-12-06, pulled from a Reason Commons call with David Joseph (transcript in the private reasoncommons/product repo, `collab/sources/2026-12-06-david-rufus-meeting-transcript.md`). Raw material for comments on an essay or a how-to-use-AI piece. Quotes are lightly trimmed from an automatic transcript.

## 1. The delay problem: answer now, do the bookkeeping in the background

The biggest friction in agent use is waiting. An agent that "sits there and goes off to think for five minutes" breaks flow, and for someone with ADHD it ends the session. Rufus's fix is to tell the agent to split the work: give the useful answer immediately and finish the slow, structured write-up in the background.

> "Hey, right now you can go off and finish building the LTP YAML updates in the background and give me the CRT right now… give me immediately the undesirable effects analysis while you finalise writing out the goal tree."

The general rule: the human needs the insight now; the files can catch up. Harnesses should make "reply first, persist later" the default rather than something you have to ask for.

## 2. Newcomers don't know why they're waiting

David saw the same thing from the other side in a live demo: explain a bit, then wait while the model regenerates the tree. "The person who has never encountered it is not sure why they're waiting." A wait the user understands (and chose) is fine; an unexplained wait reads as broken. Harnesses designed by heavy users underweight this.

## 3. Parallel sub-sessions should tile, not hide

> "It does do sub sessions, but to have those automatically tiled into windows in a way that I can navigate… at the moment that is possible in the Claude interface, but it's painful."

Parallel work exists; seeing and steering it doesn't yet. See also [[control-plane-essay-notes]].

## 4. Turn-based versus background: two interaction models

David's framing: most agent use is turn-based (I enter something, it shows something back). Another model is fully in the background: a full-duplex agent (something like GPT Live) that listens to a meeting, builds structure as people talk and shows it every so often. Rufus: "That would be Granola plus." The distribution question follows: do meeting tools (Granola, Wispr Flow) have plugin ecosystems, or is a Discord bot the route (Midjourney launched on Discord and billed from day one, since one payer in a channel makes it visible to everyone)?

## 5. Automation doesn't remove the human gate

AI can automate outreach (a colleague's AI-run LinkedIn outreach produced real sales calls), "but you still need to follow up when you get a contact. You still need to do the demo." The bottleneck moves from writing messages to the human time for conversations.

## 6. Build for understanding, not just for output (David)

David is trying a way of building with agents that optimises "the coupling between the human's understanding and the system that's produced", not the quality of the product alone: "I don't like to build something and then somebody asks me a question about it and I'm not able to answer because that's all outsourced." A counterweight to "build me the best thing possible".
