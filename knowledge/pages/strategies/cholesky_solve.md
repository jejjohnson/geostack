# cholesky_solve

Taught in: numerical methods (chapter 2), operators (chapter 1).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `inversion`.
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

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n**3 / 3` | illustrative |
| memory | `n**2` | illustrative |
| accuracy | `0.0` | illustrative |

## In GeoStack

**jejjohnson/gaussx** (Core), read.
- [`cholesky`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-linalg/src/gaussx_linalg/_primitives/_cholesky.py#L88) in `packages/gaussx-linalg/src/gaussx_linalg/_primitives/_cholesky.py`
- [`solve`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-linalg/src/gaussx_linalg/_primitives/_solve.py#L59) in `packages/gaussx-linalg/src/gaussx_linalg/_primitives/_solve.py`

## Other notations

```tex
\mat{A} = \mat{L} \mat{L}^\top
\mat{L} \vect{z} = \vect{b}
\mat{L}^\top \vect{x} = \vect{z}
```

```lineax
lx.linear_solve(lx.MatrixLinearOperator(matrix, lx.positive_semidefinite_tag), b, solver=lx.Cholesky()).value
```
