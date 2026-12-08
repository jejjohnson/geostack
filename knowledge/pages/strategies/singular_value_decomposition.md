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

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `orthogonal_factors` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `10*m*n**2` | illustrative |
| memory | `3*m*n` | illustrative |
| accuracy | `0.0` | illustrative |

## Other notations

```tex
['\\mat{A} = \\mat{U} \\mat{S} \\mat{V}^\\top']
```

```numpy
left, singular_values, right_transposed = np.linalg.svd(matrix, full_matrices=False)
```
