---
name: numerical-stability
description: The GeoStack standard for numerically stable JAX code — log-space probabilities (logsumexp, log1p, expm1, softplus), positive parameters, the double-where for 0/0 branches so gradients stay finite, Cholesky with jitter through gaussx instead of hand-rolled retries, solves instead of inverses, conditioning and scaling, and which computations need float64. Use when code in a stack library produces NaN or inf (in values or gradients), loses accuracy in float32, factorises a covariance, or sums many terms.
---

# Numerical stability standard

Draft 1 · 6 Dec 2026 · gathered from the stack's `AGENTS.md` files and skills: the double-where in radtrax and kernellib, `safe_cholesky` and `add_jitter` in gaussx, floors and symmetrising in geonnax.
Every rule here comes with a test in `repo-testing`: check the value and the gradient at the edge the rule protects.

## 1. Work in log space

| Instead of | Write |
| --- | --- |
| `jnp.log(jnp.sum(jnp.exp(a)))` | `jax.scipy.special.logsumexp(a)` |
| `jnp.log(1 + x)` for small x | `jnp.log1p(x)` |
| `jnp.exp(x) - 1` for small x | `jnp.expm1(x)` |
| `jnp.log(jax.nn.sigmoid(x))` | `jax.nn.log_sigmoid(x)` |
| a product of many probabilities | a sum of log-probabilities |
| `jnp.log(jnp.linalg.det(A))` | `jnp.linalg.slogdet(A)`, or `2 ∑ log diag(L)` from a Cholesky factor |

## 2. Positive parameters

A parameter that must be positive (a scale, a variance, a length scale) is stored unconstrained and mapped: `σ = softplus(s) + floor` or `σ = exp(s)`.
State the floor as a named constant (geonnax's `_SIGMA_FLOOR`), not a literal in the formula.
Prefer softplus where the gradient must stay bounded; `exp` overflows for large `s`.

## 3. The double-where

A branch that is 0/0 at a reachable point (μ = μ₀, a vanishing distance, nadir, a zero norm) needs two `where`s.
A single `jnp.where(cond, safe, unsafe(x))` still evaluates `unsafe(x)`, and its NaN gradient flows back through the branch not taken.

```python
# x_safe: an argument that keeps the unused branch finite
x_safe = jnp.where(at_edge, 1.0, x)
# f(x) = g(x) away from the edge, its limit at the edge
value = jnp.where(at_edge, limit, g(x_safe))
```

Run `jax.grad` at the edge and check it is finite, and state in the docstring what the gradient is there (a limit, or a symmetric subgradient at a kink).
`jnp.sqrt` at 0 has an infinite gradient: use the double-where, or `jnp.sqrt(x + ε)` only when the bias of ε is acceptable and stated.

## 4. Linear algebra

- **Solve, never invert.** `A⁻¹ b` is a solve: `lineax.linear_solve`, or a Cholesky solve for a positive definite `A`.
- **Cholesky of a covariance.** Symmetrise first, `(A + Aᵀ) / 2`, then factorise with gaussx (`safe_cholesky`, `add_jitter`) instead of a hand-written retry loop around `jnp.linalg.cholesky`.
- **Jitter.** Scale it to the matrix (a multiple of the mean diagonal), make it a stated, overridable setting, and report it; never hide a fixed `1e-6`.
- **Keep structure.** A Kronecker, diagonal or low-rank operator stays one; densifying it loses both speed and accuracy.
- **Conditioning.** Check `κ(A)` on the test problems; an iterative solve's tolerance means nothing beyond `κ ε`.

## 5. Precision

| Computation | Needs float64 when |
| --- | --- |
| a Cholesky or solve | κ(A) is above about 1e6 |
| a long sum or a time integral | it has more than about 1e5 terms; otherwise use pairwise summation or a compensated sum |
| a variance as `𝔼[x²] − 𝔼[x]²` | always; use Welford or centred data instead |
| finite differences | the step is chosen for float32 (`h ≈ ε^{1/3}` for central differences) |
| optical depth, transmittance `exp(−τ)` | τ is large; work with τ, not `exp(−τ)` |

float32 is fine for network weights, most forward models and anything whose answer is checked against data with larger errors.
State in the docstring which dtype a function was validated in.

## 6. Scaling

- Non-dimensionalise inputs whose units differ by orders of magnitude (pressure in Pa beside a mixing ratio in mol/mol) before an optimiser or a solver sees them.
- Standardise features for a learned model, with the statistics from the training split only.
- Clip only with a stated reason, and never silently: a clip hides the bug that produced the value.

## 7. When you see NaN

1. `jax.config.update("jax_debug_nans", True)` to stop at the first NaN, outside any jit you can remove.
2. Check the value first, then `jax.grad`: a NaN only in the gradient is almost always §3.
3. Look for a 0/0, a `log` or `sqrt` of 0, an `exp` overflow, or a Cholesky of a matrix that is not positive definite.
4. Add the failing case as a test before fixing it.

## Review checklist

- [ ] Probabilities and products are in log space.
- [ ] Positive parameters are mapped from unconstrained ones, with a named floor.
- [ ] Every reachable 0/0 uses the double-where, with a finite gradient tested.
- [ ] No inverse; Cholesky through gaussx with stated jitter.
- [ ] The dtype each function was validated in is stated.
