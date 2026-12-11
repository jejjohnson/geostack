# singular_value_decomposition

Also called: SVD.

Taught in: numerical methods (chapter 2), operators (chapter 0), maths (chapter 11).

Lives: in memory.

Verb: `decompose`, a kind of `transformation`.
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
| `point_value` | `condition_number` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `0.0255*(m*n**2) + 1.39*(n**3)` | measured, `numpy` notation, in `geobench/costs/first_batch.json` |
| memory | `5.23*(m*n)` | measured, `numpy` notation, in `geobench/costs/first_batch.json` |
| accuracy | `0.0` | derived: no error of method: the algorithm is backward stable (Golub and Van Loan (2013), Matrix Computations, 4th ed., §8.6), so a singular value's error is of order u ‖A‖, which the claim leaves out |

## Where it is used

A step of [`dynamic_mode_decomposition`](dynamic_mode_decomposition.md), [`eof_reconstruction`](eof_reconstruction.md), [`linear_inverse_model`](linear_inverse_model.md).

- `how_ill_conditioned_is_the_background`, clause `spectrum_of_background_covariance`: admitted. A feasible plan uses it, but a faster one was chosen.
- `how_ill_posed_are_the_unit_plumes`, clause `spectrum_of_unit_plumes`: admitted. It is in the plan selection chose.
- `oscillating_sst_modes`, clause `find_oscillating_sst_modes`: wrong answer (asked for modes_with_one_frequency_each; it gives orthogonal_factors, condition_number).
- `patterns_of_european_summers`, clause `find_summer_patterns`: wrong answer (asked for most_variance_in_fewest_patterns; it gives orthogonal_factors, condition_number).
- `patterns_of_simulated_plumes`, clause `find_plume_patterns`: wrong answer (asked for most_variance_in_fewest_patterns; it gives orthogonal_factors, condition_number).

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
