# truncated_svd_solve

Taught in: operators (chapter 14).

Lives: in memory.

Verb: `solve`, a kind of `inversion`.
Rung: algorithm.
Layer: general.

Invert a linear operator using only the directions it stretches enough to rise above the noise, and leave the rest at zero.

## What the name hides

The number of directions kept, which trades noise against what is thrown away.
That what is thrown away is the fine detail: a sharp source comes back smeared.
And that the part set to zero is an assumption, not a measurement.

## In maths

```text
x̂ = Σ_{i ≤ k} (u_iᵀ y / σ_i) v_i
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `observed` | (obs) | `{signal}` |
| output | `estimate` | ({unknown}) | `{value}` |

Settings: `rank` = `100`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `least_squares_in_the_kept_directions` | none |
| `point_value` | `stable_least_squares` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `10*m*n**2` | illustrative |
| memory | `4.97*(m*n)` | measured, `numpy` notation, in `geobench/costs/second_batch.json` |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `recover_rates_from_pixels`, clause `recover_source_rates`: admitted. A feasible plan uses it, but a faster one was chosen.
- `streamfunction_from_vorticity`, clause `invert_laplacian_for_streamfunction`: wrong answer (asked for solves_a_positive_definite_system; it gives least_squares_in_the_kept_directions, stable_least_squares).
- `whiten_matched_filter_target`, clause `whiten_target_against_background`: wrong answer (asked for solves_a_positive_definite_system; it gives least_squares_in_the_kept_directions, stable_least_squares).

## In GeoStack

**jejjohnson/gaussx** (Core), read.
- [`randomized_svd`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-sketch/src/gaussx_sketch/_randomized/_svd.py#L28) in `packages/gaussx-sketch/src/gaussx_sketch/_randomized/_svd.py`

How the code differs from this entry:
It gives the truncated factors only; applying them as an inverse is left to the caller.

## Other notations

```tex
\hat{\vect{x}} = \sum_{i=1}^{k} \frac{\vect{u}_i^\top \vect{y}}{\sigma_i} \vect{v}_i
```

```numpy
left, stretch, patterns = np.linalg.svd(A, full_matrices=False)
estimate = (left[:, :k].T @ observed / stretch[:k]) @ patterns[:k]
```

## Principles it rests on

- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.

## Sources

- Hansen (2010), Discrete Inverse Problems, SIAM
