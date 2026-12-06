---
name: jax-performance
description: The GeoStack standard for fast JAX and Equinox code — what makes a function recompile (static fields, shapes, Python values) and how to see it, jit boundaries with eqx.filter_jit, loops as lax.scan or fori_loop instead of Python, vmap over batches, memory in long rollouts and their gradients (jax.checkpoint), host round-trips and debug prints, and how to measure before changing anything. Use when code in a stack library is slow, recompiles, runs out of memory, or when writing a time loop, a batched solve or a training step.
---

# JAX performance standard

Draft 1 · 6 Dec 2026 · gathered from the stack's `AGENTS.md` files (static versus leaf fields, persistent compilation caches, `eqx.filter_jit` entry points) and its time-stepping and rollout code.
Correctness comes first: a faster function is checked against the slow one with the tests of `repo-testing` before it replaces it.

## 1. Measure first

- Time a jitted function after one warm-up call, and block on the result: `f(x).block_until_ready()`.
- Separate compile time from run time: `jax.jit(f).lower(x).compile()` times the compile alone.
- See every compilation with `jax.config.update("jax_log_compiles", True)`; a function that compiles on every call is the most common slowdown in the stack.
- For a profile, `jax.profiler.trace(dir)` and open it in Perfetto or TensorBoard.

Record the before and after numbers in the pull request.

## 2. What recompiles

A jitted function compiles once per distinct *static* input.

| Input | Treated as | Recompiles when |
| --- | --- | --- |
| an array's shape and dtype | static | the shape or the dtype changes |
| an array's values | traced | never |
| a Python `int`, `float`, `bool` or `str` passed through `eqx.filter_jit` | static | its value changes |
| an Equinox field marked `eqx.field(static=True)` | static | its value changes |
| an Equinox field holding an array | traced | never |

- Mark a field static only if it changes the *program*: a method name, a grid size, a number of steps, dims or a CRS.
- A hyperparameter that only changes values (a length scale, a step size, a jitter) is an array leaf, so a sweep over it never recompiles.
- Pad or bucket a varying length (patches, ragged batches) to a few sizes rather than compiling every one.
- Never create a jitted function inside a loop or a function body that runs often: each one is a new cache entry.

## 3. Where the jit boundary goes

- Jit the outermost call that runs many times (a step, a solve, a loss), with `eqx.filter_jit`, once.
- Do not jit small helpers separately inside a jitted function; it does nothing and hides the structure.
- Build plans, grids and operators once, outside the jit, and pass them in (functax's `scheme.plan(...)` is the pattern).

## 4. Loops

| You wrote | Use |
| --- | --- |
| a Python `for` over time steps inside a jitted function | `jax.lax.scan` (it unrolls nothing and compiles the body once) |
| a loop with a fixed count and no stacked output | `jax.lax.fori_loop` |
| a loop until convergence | `jax.lax.while_loop`, or `diffrax`, `optimistix` or `lineax`, which carry their own stopping rules |
| a Python loop over a batch | `jax.vmap` |

A Python loop is fine outside a jit, over a handful of items, such as configurations or files.

## 5. Memory

- A reverse-mode gradient through a long `scan` stores every step's state; wrap the step in `jax.checkpoint` to trade recomputation for memory, or checkpoint every k steps.
- `diffrax` takes an `adjoint=` that chooses this for ODE solves; prefer its options over a hand-written loop.
- Avoid building a dense `N × N` matrix you only multiply by: keep it a `lineax` operator, as gaussx does.
- Donate a buffer that is replaced each step: `jax.jit(step, donate_argnums=0)`.

## 6. The host

- No `print`, `.item()`, `float(x)`, `np.asarray(x)` or `if x > 0:` on a traced value inside a jitted function: each forces a round-trip or fails to trace.
- Use `jax.debug.print` for a value inside a trace, and `jnp.where` or `jax.lax.cond` for a branch on one.
- Pre- and post-processing that stays on the host stays in NumPy (the stack's rule: JAX is the compiled step).

## 7. Precision and speed

float64 is often two or more times slower than float32 on CPU and much slower on GPU.
Run float32 where the accuracy allows it, and keep the parts that need float64 (a Cholesky of an ill-conditioned matrix, a long sum) in float64 locally; `numerical-stability` §5 says which.

## Review checklist

- [ ] Before and after timings, with compile time separate from run time.
- [ ] No recompilation on repeated calls (`jax_log_compiles`).
- [ ] Static fields change the program; value-only settings are leaves.
- [ ] One `eqx.filter_jit` at the outermost repeated call.
- [ ] Time loops are `scan`, `fori_loop` or a library solver; batches are `vmap`.
- [ ] Long reverse-mode rollouts are checkpointed.
- [ ] No host round-trips inside the trace.
