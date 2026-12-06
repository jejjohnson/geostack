---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

`rollout` in rollout.py recompiles every time we change `dt` in a sweep and is slow for long horizons. Make it fast without changing its results.
