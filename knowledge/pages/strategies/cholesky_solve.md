# cholesky_solve

Taught in: numerical methods (chapter 2), operators (chapter 1).

Lives: in memory.

Verb: `solve`, a kind of `inversion`.
Rung: algorithm.
Layer: general.

Solve a linear system with a symmetric positive definite matrix by writing the matrix as a triangle times its transpose, once, and then solving two triangular systems.

## What the name hides

That the matrix is positive definite in floating point too: a covariance that is nearly singular fails here, and the usual cure, a small number added to the diagonal, changes the problem.
The factor is the cost; every further right-hand side is cheap.

## In maths

```text
A = L Lᵀ;  L z = b;  Lᵀ x = z
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `right_side` | ({unknown}) | `{signal}` |
| output | `solution` | ({unknown}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `exact_to_rounding` | none |
| `point_value` | `solves_a_positive_definite_system` | `symmetric_positive_definite` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20300 + 0.014*(n**3)` | measured, `numpy` notation, in `geobench/costs/first_batch.json` |
| memory | `3.02*(n**2)` | measured, `numpy` notation, in `geobench/costs/first_batch.json` |
| accuracy | `0.0` | derived: no error of method: in exact arithmetic it solves A x = b exactly; in floating point it is backward stable, so the relative error is of order κ(A) u (Higham (2002), Accuracy and Stability of Numerical Algorithms, 2nd ed., ch. 10), which the claim leaves out |

## Where it is used

- `recover_rates_from_pixels`, clause `recover_source_rates`: wrong answer (asked for stable_least_squares; it gives exact_to_rounding, solves_a_positive_definite_system).
- `streamfunction_from_vorticity`, clause `invert_laplacian_for_streamfunction`: infeasible (declared time 14000000 s is over the budget on its own).
- `whiten_matched_filter_target`, clause `whiten_target_against_background`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/gaussx** (Core), read.
- [`cholesky`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-linalg/src/gaussx_linalg/_primitives/_cholesky.py#L88) in `packages/gaussx-linalg/src/gaussx_linalg/_primitives/_cholesky.py`
- [`solve`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-linalg/src/gaussx_linalg/_primitives/_solve.py#L59) in `packages/gaussx-linalg/src/gaussx_linalg/_primitives/_solve.py`

## Other notations

```numpy
solution = scipy.linalg.cho_solve(scipy.linalg.cho_factor(matrix), right_side)
```

```tex
\mat{A} = \mat{L} \mat{L}^\top
\mat{L} \vect{z} = \vect{b}
\mat{L}^\top \vect{x} = \vect{z}
```

```lineax
lx.linear_solve(lx.MatrixLinearOperator(matrix, lx.positive_semidefinite_tag), b, solver=lx.Cholesky()).value
```
