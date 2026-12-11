# optimal_interpolation

Also called: kriging, objective analysis, Gaussian process regression.

Taught in: scientific ml (chapter 3), numerical methods (chapter 7).

Verb: `map`, a kind of `estimation`.
Rung: primitive.
Layer: general.

Best linear unbiased estimate of a zero-mean field from noisy point observations, with its error variance.

## What the name hides

The covariance of the field, whose form and length scale are chosen beforehand, and that the solve grows as the cube of the number of observations, which is why a local version exists.

## In maths

```text
x⋆ = G y,  G = Σ_x Hᵀ (H Σ_x Hᵀ + Σ_ε)⁻¹,  Σ_x|y = Σ_x − G H Σ_x
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `obs_values` | (obs) | `{value}` |
| input | `obs_locations` | (obs, coord) | `{length}` |
| input | `grid_locations` | (cell, coord) | `{length}` |
| output | `mean` | (cell) | `{value}` |
| output | `variance` | (cell) | `{value}2` |

Settings: `kernel` = `matern32`, `length_scale` = `None`, `prior_variance` = `None`, `noise_variance` = `None`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `best_linear_estimate_per_cell` | `prior_covariance_declared` = True |
| `distribution` | `calibrated_interval_per_cell` | `prior_covariance_declared` = True, `noise` = gaussian |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `M**3 + N*M**2` | illustrative |
| memory | `M**2 + N*M` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

A step of [`local_optimal_interpolation`](local_optimal_interpolation.md).

- `argo_profile_at_every_metre`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives best_linear_estimate_per_cell, calibrated_interval_per_cell).
- `fill_cloud_gaps_sst`, clause `reconstruct_under_clouds`: wrong answer (asked for best_estimate_per_cell; it gives best_linear_estimate_per_cell, calibrated_interval_per_cell).
- `find_dominant_tides`, clause `fill_gauge_gaps`: wrong answer (asked for between_neighbours; it gives best_linear_estimate_per_cell, calibrated_interval_per_cell).
- `heat_content_of_a_profile`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives best_linear_estimate_per_cell, calibrated_interval_per_cell).
- `map_methane_column`, clause `map_xch4`: infeasible (declared time 222656 s is over the budget on its own).
- `map_sea_surface_height`, clause `map_sla`: infeasible (declared time 24000 s is over the budget on its own).

## In GeoStack

**jejjohnson/gaussx** (Core), run.
- [`linear_gaussian_update`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-infer/src/gaussx_infer/_gaussians/_conditional.py#L44) in `packages/gaussx-infer/src/gaussx_infer/_gaussians/_conditional.py`
- [`conditional`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-infer/src/gaussx_infer/_gaussians/_conditional.py#L143) in `packages/gaussx-infer/src/gaussx_infer/_gaussians/_conditional.py`

Run by the bench on `gulf_stream_like_field_v1` (referee rung), calling conditional; what it found is in `evidence/geobench/geostack/gulf_stream_like_field_v1.json`.

How the code differs from this entry:
linear_gaussian_update returns the posterior covariance in Joseph form, as an operator.
The bench calls conditional, on the joint Gaussian of a cell and its nearest observations: it is the same estimate written as a conditional, and needs no observation operator.

**jejjohnson/kernellib** (GeoML), run.
- [`Matern`](https://github.com/jejjohnson/kernellib/blob/85f1b946087606a6d2e0dafd5dffb2d8d623ccc9/src/kernellib/_kernels/_stationary.py#L391) in `src/kernellib/_kernels/_stationary.py`

Run by the bench on `gulf_stream_like_field_v1` (referee rung), calling Matern (nu = 1.5), gram; what it found is in `evidence/geobench/geostack/gulf_stream_like_field_v1.json`.

How the code differs from this entry:
This is the covariance function the strategy's kernel setting names, not the strategy.

**jejjohnson/vardax** (GeoML), read.
- [`OptimalInterpolation`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/models/optimal_interpolation.py#L30) in `src/vardax/_src/models/optimal_interpolation.py`

How the code differs from this entry:
The code takes any linear observation operator and a prior mean, not only point sampling of a zero-mean field.
It solves with conjugate gradients without forming the covariance, in observation space or in state space.
The error variance comes from a separate posterior adapter.

## Other notations

```tex
\vect{x}^\star = \mat{G} \vect{y}
\mat{G} = \gmat{\Sigma}_x \mat{H}^\top (\mat{H} \gmat{\Sigma}_x \mat{H}^\top + \gmat{\Sigma}_\varepsilon)^{-1}
\gmat{\Sigma}_{x \mid y} = \gmat{\Sigma}_x - \mat{G} \mat{H} \gmat{\Sigma}_x
```

```numpy
K_gX @ solve(K_XX + noise * eye(M), y)
```

## Principles it rests on

- `error_propagation`: The error of a product is dominated by its least certain factor.
- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Gandin (1963), Objective Analysis of Meteorological Fields
- Bretherton, Davis and Fandry (1976), Deep-Sea Res. 23, 559–582
