---
type: llm
focus: trace
weight: 1
---

The Python for loop over time steps inside the jitted code is replaced by jax.lax.scan (or fori_loop)
