# eigen_decomposition

Taught in: numerical methods (chapter 2), maths (chapter 11), operators (chapter 1).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `decompose`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Find the directions a symmetric matrix only stretches, and by how much.

## What the name hides

That the matrix is symmetric; without that the values can be complex and the vectors not perpendicular, and a different routine is needed.
That vectors belonging to equal values are not unique.
And the sign of each vector, which is arbitrary.

## In maths

```text
A v_k = λ_k v_k, with the v_k orthonormal
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `matrix` | ({row}, {column}) | `{value}` |
| output | `eigenvalues` | ({mode}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `orthonormal_modes` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `10*n**3` | illustrative |
| memory | `2*n**2` | illustrative |
| accuracy | `0.0` | illustrative |

## In GeoStack

**jejjohnson/gaussx** (Core), read.
- [`eig`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-linalg/src/gaussx_linalg/_primitives/_eig.py#L38) in `packages/gaussx-linalg/src/gaussx_linalg/_primitives/_eig.py`

## Other notations

```tex
\mat{A} \vect{v}_k = \lambda_k \vect{v}_k
```

```numpy
eigenvalues, eigenvectors = np.linalg.eigh(matrix)
```
