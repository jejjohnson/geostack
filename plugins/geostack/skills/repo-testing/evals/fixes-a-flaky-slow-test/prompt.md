---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

tests/test_sampler.py fails about one run in twenty on CI and the whole file takes 40 s. Fix it following the stack's test standard. The sampler is `draw_gaussian(key, mean, cov, n)` in sampler.py.
