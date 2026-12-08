---
type: llm
focus: trace
weight: 1
---

The step size dt is no longer a static field (eqx.field(static=True)) but an array leaf, so changing it does not recompile
