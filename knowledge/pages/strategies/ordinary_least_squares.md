# ordinary_least_squares

Also called: linear regression.

Taught in: numerical methods (chapter 2), maths (chapter 8), scientific ml (chapter 2).

Lives: in memory.

Verb: `estimation`.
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

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `least_squared_misfit` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `2*n*p**2` | illustrative |
| memory | `n*p` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `estimate_heat_return_period`, clause `fit_annual_maxima`: wrong answer (asked for calibrated_interval; it gives least_squared_misfit).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives least_squared_misfit).
- `estimate_heat_return_period`, clause `fit_threshold_excesses`: wrong answer (asked for calibrated_interval; it gives least_squared_misfit).
- `estimate_sea_level_trend`, clause `fit_sea_level_trend`: admitted. It is in the plan selection chose.
- `find_dominant_tides`, clause `fill_gauge_gaps`: wrong answer (asked for between_neighbours; it gives least_squared_misfit). It is in the plan selection chose.
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance_per_frequency; it gives least_squared_misfit). It is in the plan selection chose.
- `find_dominant_tides`, clause `fit_tidal_harmonics`: admitted. It is in the plan selection chose.
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives least_squared_misfit).
- `map_methane_column`, clause `map_xch4`: wrong answer (asked for calibrated_interval_per_cell; it gives least_squared_misfit).
- `map_sea_surface_height`, clause `map_sla`: wrong answer (asked for calibrated_interval_per_cell; it gives least_squared_misfit).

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

## Concepts it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
