---
created: 2026-12-22
tags: [coding-agents, agent-management, agent-control-plane, terminal, open-source, rust, local-first]
github: https://github.com/herdrdev/herdr
github_stars:
  count: 56207
  checked: 2026-12-22
---

# Herdr: run a herd of coding agents and see which one needs you

An open-source control plane for coding agents. It runs any terminal agent, shows which are working, done or waiting on you, and keeps them running when you close the window.

![Herdr](https://screenshotit.app/https://herdr.dev/)

## Links

- **Website**: https://herdr.dev/
- **GitHub**: [herdr](https://github.com/herdrdev/herdr), the original terminal app; [herdr-app](https://github.com/herdrdev/herdr-app), the desktop app; [herdr-core](https://github.com/herdrdev/herdr-core), the server under the desktop app

| Repository | GitHub stars |
|---|---|
| **herdr** | **56,207** |
| herdr-app | 4,311 |
| herdr-core | 1,376 |

*GitHub, checked 22 December 2026. All Apache 2.0, written in Rust. The herdr repository dates from March 2026, the other two from October.*

## What it does

- **One sidebar for every agent**, across your laptop, servers and cloud sandboxes over SSH. There is a phone app too.
- **Agents outlive the window.** They run in a small background server, so quitting or updating the app doesn't stop them. A reboot does.
- **Agents can run agents.** One can hand a review to another and get the report back in its own input.
- **You change it by asking.** Layouts, keys and mods are plain files that your agent edits.

The desktop app and the terminal app are separate programs and don't share agents. No account is needed, and the site says terminals never pass through its servers.

*From Herdr's own site; I haven't tried it.*

## See also

- [[moc-agent-workbenches]]
- [[hn-agent-control-planes-survey]]
- [A fleet of agents: survey](/posts/2026-08-10-fleet-of-agents-survey)
