# conjugate_gradient

Taught in: algorithms (chapter 19), numerical methods (chapter 23).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `inversion`.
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

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `30*K*n` | illustrative |
| memory | `5*n` | illustrative |
| accuracy | `0.000001` | illustrative |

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
