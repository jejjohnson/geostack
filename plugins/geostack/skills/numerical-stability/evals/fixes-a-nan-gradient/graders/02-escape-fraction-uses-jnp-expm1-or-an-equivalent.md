---
type: llm
focus: trace
weight: 1
---

escape_fraction uses jnp.expm1 (or an equivalent stable form) instead of 1 - exp(-x)
