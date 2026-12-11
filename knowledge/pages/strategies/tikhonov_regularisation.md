# tikhonov_regularisation

Also called: ridge regression, damped least squares.

Taught in: operators (chapter 14).

Lives: in memory.

Verb: `solve`, a kind of `inversion`.
Rung: algorithm.
Layer: general.

Invert a linear operator while penalising large answers, so that directions the data cannot see are pulled to zero and not blown up.

## What the name hides

The weight of the penalty, which is chosen and decides the answer.
That it is a prior in disguise: a Gaussian one centred on zero, with the same width for every unknown.
And that the answer is biased towards zero everywhere, most where the data say least.

## In maths

```text
x̂ = argmin_x ‖y − A x‖² + λ² ‖x‖² = (AᵀA + λ² I)⁻¹ Aᵀ y
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `observed` | (obs) | `{signal}` |
| output | `estimate` | ({unknown}) | `{value}` |

Settings: `penalty` = `1.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `penalised_least_squares` | none |
| `point_value` | `stable_least_squares` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `m*n**2 + n**3 / 3` | illustrative |
| memory | `1.32*(m*n)` | measured, `numpy` notation, in `geobench/costs/second_batch.json` |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `recover_rates_from_pixels`, clause `recover_source_rates`: admitted. It is in the plan selection chose.
- `streamfunction_from_vorticity`, clause `invert_laplacian_for_streamfunction`: wrong answer (asked for solves_a_positive_definite_system; it gives penalised_least_squares, stable_least_squares).
- `whiten_matched_filter_target`, clause `whiten_target_against_background`: wrong answer (asked for solves_a_positive_definite_system; it gives penalised_least_squares, stable_least_squares).

## In GeoStack

**jejjohnson/functax** (Core), read.
- [`least_squares`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/project/_linear.py#L67) in `src/functax/_src/project/_linear.py`

**jejjohnson/gaussx** (Core), read.
- [`tikhonov_augment`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-infer/src/gaussx_infer/_ensemble/_eki.py#L329) in `packages/gaussx-infer/src/gaussx_infer/_ensemble/_eki.py`

## Other notations

```tex
\hat{\vect{x}} = \mathrm{argmin}_{\vect{x}} \Vert \vect{y} - \mat{A} \vect{x} \Vert_2^2 + \lambda^2 \Vert \vect{x} \Vert_2^2
```

```numpy
estimate = np.linalg.solve(A.T @ A + penalty**2 * np.eye(A.shape[1]), A.T @ observed)
```

## Principles it rests on

- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.
