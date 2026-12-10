# singular_value_decomposition

Also called: SVD.

Taught in: numerical methods (chapter 2), operators (chapter 0), maths (chapter 11).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `transformation`.
Rung: algorithm.
Layer: general.

Write a matrix as a rotation, a stretch along perpendicular directions, and another rotation.

## What the name hides

That the directions with small stretch are where an inverse amplifies noise, which is the reason to compute it.
That the signs of the vectors are arbitrary, and so are the vectors themselves when two stretches are equal.
And the cost, cubic in the smaller side.

## In maths

```text
A = U S Vᵀ, with UᵀU = I, VᵀV = I and S diagonal, σ₁ ≥ σ₂ ≥ … ≥ 0
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `matrix` | ({row}, {column}) | `{value}` |
| output | `singular_values` | ({mode}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `orthogonal_factors` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `10*m*n**2` | illustrative |
| memory | `3*m*n` | illustrative |
| accuracy | `0.0` | illustrative |

## In GeoStack

**jejjohnson/gaussx** (Core), read.
- [`svd`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-linalg/src/gaussx_linalg/_primitives/_svd.py#L31) in `packages/gaussx-linalg/src/gaussx_linalg/_primitives/_svd.py`
- [`randomized_svd`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-sketch/src/gaussx_sketch/_randomized/_svd.py#L28) in `packages/gaussx-sketch/src/gaussx_sketch/_randomized/_svd.py`

How the code differs from this entry:
One dispatches on the structure of the operator; the other gives a truncated factorisation by random projection.

## Other notations

```tex
\mat{A} = \mat{U} \mat{S} \mat{V}^\top
```

```numpy
left, singular_values, right_transposed = np.linalg.svd(matrix, full_matrices=False)
```
