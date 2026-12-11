# ordinary_least_squares

Also called: linear regression.

Taught in: numerical methods (chapter 2), maths (chapter 8), scientific ml (chapter 2).

Lives: in memory.

Verb: `regress`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Fit the weights of a linear model by making the sum of squared misfits as small as it can be.

## What the name hides

That every observation is trusted equally and the errors are independent; one outlier, or errors that grow with the signal, pull the fit.
That the inputs are taken as exact.
And that the quoted error of the weights is right only if the model is.

## In maths

```text
β̂ = argmin_β ‖y − X β‖² = (XᵀX)⁻¹ Xᵀ y
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `features` | ({sample}, feature) | `{value}` |
| input | `targets` | ({sample}) | `{signal}` |
| output | `weights` | (feature) | `{signal}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `least_squared_misfit` | none |
| `distribution` | `calibrated_interval` | `independent_errors` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*n*p**2` | illustrative |
| memory | `2.05*(n*p)` | measured, `numpy` notation, in `geobench/costs/second_batch.json` |
| accuracy | `data_dependent` | data dependent |

## Where it is used

A step of [`residual_block_bootstrap`](residual_block_bootstrap.md).

- `estimate_detection_probability`, clause `fit_detection_curve`: wrong answer (asked for probability_of_an_outcome; it gives least_squared_misfit, calibrated_interval).
- `estimate_sea_level_trend`, clause `fit_sea_level_trend`: wrong answer (needs independent_errors = True; declared False).
- `find_dominant_tides`, clause `fit_tidal_harmonics`: admitted. It is in the plan selection chose.
- `fit_a_background_model_by_minibatches`, clause `fit_background_model`: infeasible (declared time 6400 s is over the budget on its own).
- `heatwave_chance_by_soil_moisture`, clause `heatwave_chance_by_deficit`: wrong answer (asked for probability_of_an_outcome; it gives least_squared_misfit, calibrated_interval).

## In GeoStack

**jejjohnson/functax** (Core), read.
- [`least_squares`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/project/_linear.py#L67) in `src/functax/_src/project/_linear.py`

How the code differs from this entry:
It has a ridge term β, zero by default, so one function is this entry and tikhonov_regularisation.

## Other notations

```tex
\hat{\gvect{\beta}} = \mathrm{argmin}_{\gvect{\beta}} \Vert \vect{y} - \mat{X} \gvect{\beta} \Vert_2^2
```

```numpy
weights, residual, rank, singular_values = np.linalg.lstsq(features, targets, rcond=None)
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
