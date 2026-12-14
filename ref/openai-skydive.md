---
created: 2026-12-14
author: OpenAI
tags: [ai, openai, computer-use, agents, chatgpt, desktop, voice, gpt-6, product-launch]
---

# OpenAI Skydive: fast computer use in the ChatGPT desktop app

Skydive is a new way to work your computer by talking or typing: it sees your screen and clicks, types and moves between apps for you. OpenAI says it is over 10× faster than ChatGPT's earlier computer use.

![OpenAI: Meet Skydive](https://screenshotit.app/https://openai.com/index/meet-skydive/)

## Links

- **Announcement**: [Meet Skydive](https://openai.com/index/meet-skydive/) (OpenAI, 14 Dec 2026)
- **System card appendix**: [GPT-6.1 Terra system card: Skydive](https://deploymentsafety.openai.com/gpt-6-1-terra/skydive)
- **Usage limits**: [Help Center](https://help.openai.com/articles/20001745)
- **Benchmark**: [OSWorld 2.1](https://osworld-v2.xlang.ai/)
- Related: [[gpt-6-1-terra]], [[gpt-6-astra]]

## Overview

You tell Skydive what to do by voice or text, and can switch between them. It starts on the first step while you are still describing the task. You watch it work and can redirect it as it goes. It can also draw on a screen overlay, for example circling where to click when teaching you a tool.

The speed comes from a new design. Instead of the old loop of taking a screenshot, thinking, then acting, Skydive streams a live video feed of the whole desktop, plus your voice as audio. OpenAI says it runs on the GPT-6 model family and that images, video and audio from the app are not stored.

## Speed

| Measure | Earlier computer use (GPT-6.1 Terra, Fast) | Skydive |
|---|---|---|
| Response time (see new info and click) | 1× | 17× faster (Default), 26× faster (Fastest) |
| OSWorld 2.1 time per task | ~11 min | ~2 min, similar accuracy |

*Source: OpenAI, Meet Skydive. The median human takes 1.6 hours per OSWorld 2.1 task.*

It still has to wait for apps and websites to respond, so real tasks speed up less than the model does.

## Control and safety

- Moving the mouse takes control back; your input always wins.
- Stop at once with the on-screen button, pressing Escape twice, or the shortcut.
- It pauses a few seconds for review before risky actions such as sending a message or permanently deleting files.
- A safety system checks actions in real time. If it flags a concern, OpenAI may keep a transcript, a text summary of the screen and a record of actions.

## Availability

Rolling out from 14 December 2026 in the ChatGPT desktop app for macOS: to Pro users outside the EEA, UK and Switzerland, and to Business Premium users worldwide. Windows and the excluded regions are promised "soon". Use counts against existing ChatGPT and Codex limits.

| Plan | Max Skydive hours a week |
|---|---|
| Pro 100 | 5 |
| Pro 200 | 10 |
| Pro 500 (Default) | 25 |
| Pro 500 (Fastest) | 2.7 |
| Business Premium | 5 |

*Source: OpenAI, Meet Skydive; hours assume the whole allowance goes on Skydive.*
