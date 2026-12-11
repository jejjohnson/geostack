# conjugate_gradient

Taught in: algorithms (chapter 19), numerical methods (chapter 23).

Lives: in memory.

Verb: `solve`, a kind of `inversion`.
Rung: algorithm.
Layer: general.

Solve a linear system with a symmetric positive matrix using only products with that matrix, improving the answer at every step.

## What the name hides

That the matrix is symmetric and positive definite; without that it can fail quietly.
That the number of steps grows with the square root of the condition number, so the preconditioner is usually the real method.
And the rule for stopping.

## In maths

```text
A x = b;  x_{k+1} = x_k + α_k p_k, with the p_k conjugate with respect to A
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `right_side` | ({unknown}) | `{signal}` |
| output | `solution` | ({unknown}) | `{value}` |

Settings: `rtol` = `1e-06`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `residual_below_tolerance` | none |
| `point_value` | `solves_a_positive_definite_system` | `symmetric_positive_definite` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `30*K*n` | illustrative |
| memory | `5*n` | derived: the solution, the right side, the residual, the search direction and the operator's product, n numbers each |
| accuracy | `0.000001` | illustrative |

## Where it is used

A step of [`implicit_differentiation`](implicit_differentiation.md).

- `recover_rates_from_pixels`, clause `recover_source_rates`: wrong answer (asked for stable_least_squares; it gives residual_below_tolerance, solves_a_positive_definite_system).
- `streamfunction_from_vorticity`, clause `invert_laplacian_for_streamfunction`: admitted. It is in the plan selection chose.
- `whiten_matched_filter_target`, clause `whiten_target_against_background`: admitted. A feasible plan uses it, but a faster one was chosen.

## In GeoStack

**jejjohnson/gaussx** (Core), read.
- [`PreconditionedCGSolver`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-linalg/src/gaussx_linalg/_strategies/_precond_cg.py#L33) in `packages/gaussx-linalg/src/gaussx_linalg/_strategies/_precond_cg.py`

How the code differs from this entry:
It comes with a preconditioner, a pivoted partial Cholesky, which the entry names as the real method and does not include.

## Other notations

```tex
\mat{A} \vect{x} = \vect{b}
\vect{x}_{k+1} = \vect{x}_k + \alpha_k \vect{p}_k
```

```lineax
lx.linear_solve(operator, b, solver=lx.CG(rtol=1e-6, atol=1e-6)).value
```

## Sources

- Hestenes and Stiefel (1952), J. Res. Natl. Bur. Stand. 49, 409–436
