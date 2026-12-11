# eigen_decomposition

Taught in: numerical methods (chapter 2), maths (chapter 11), operators (chapter 1).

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
| `point_value` | `condition_number` | `symmetric_positive_definite` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `52.5*(n**2) + 0.0522*(n**3)` | measured, `numpy` notation, in `geobench/costs/first_batch.json` |
| memory | `5.09*(n**2)` | measured, `numpy` notation, in `geobench/costs/first_batch.json` |
| accuracy | `0.0` | derived: no error of method: the symmetric QR algorithm is backward stable (Golub and Van Loan (2013), Matrix Computations, 4th ed., §8.3), so an eigenvalue's error is of order u ‖A‖, which the claim leaves out; an eigenvector's grows as its eigenvalue's gap shrinks |

## Where it is used

- `how_ill_conditioned_is_the_background`, clause `spectrum_of_background_covariance`: admitted. It is in the plan selection chose.
- `how_ill_posed_are_the_unit_plumes`, clause `spectrum_of_unit_plumes`: wrong answer (needs symmetric_positive_definite = True; declared False).
- `oscillating_sst_modes`, clause `find_oscillating_sst_modes`: wrong answer (asked for modes_with_one_frequency_each; it gives orthonormal_modes, condition_number).
- `patterns_of_european_summers`, clause `find_summer_patterns`: wrong answer (asked for most_variance_in_fewest_patterns; it gives orthonormal_modes, condition_number).
- `patterns_of_simulated_plumes`, clause `find_plume_patterns`: wrong answer (asked for most_variance_in_fewest_patterns; it gives orthonormal_modes, condition_number).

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
