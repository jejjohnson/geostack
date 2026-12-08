---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

In optics.py, `jax.grad(escape_fraction)(0.0)` is NaN, and `gaussian_logpdf` returns inf for a 300-dimensional covariance of 0.05 I. Fix both.
