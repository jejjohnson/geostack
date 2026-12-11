# kalman_update

Also called: Kalman filter analysis, Bayesian linear update.

Taught in: numerical methods (chapter 28), scientific ml (chapter 5), operators (chapter 8).

Lives: in memory.

Verb: `assimilate`, a kind of `inversion`.
Rung: algorithm.
Layer: general.

Correct a forecast with a new observation, weighting each by how uncertain it is.

## What the name hides

That forecast and observation errors are Gaussian, unbiased and unrelated to each other, and that both covariances are known; they rarely are, and the weight is only as good as they are.
The observation operator is taken as linear.

## In maths

```text
G = Σ_x Hᵀ (H Σ_x Hᵀ + Σ_ε)⁻¹;  μ⁺ = μ + G (y − H μ);  Σ⁺ = (I − G H) Σ_x
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `forecast_mean` | (cell) | `{value}` |
| input | `observed` | (obs) | `{signal}` |
| output | `analysis_mean` | (cell) | `{value}` |
| output | `analysis_variance` | (cell) | `{value}2` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `minimum_variance_linear_estimate` | none |
| `distribution` | `calibrated_interval_per_cell` | `linear_regime` = True, `prior_covariance_declared` = True, `noise` = gaussian |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `M**3 + N*M**2` | illustrative |
| memory | `N*M` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `map_sea_surface_height`, clause `assimilate_sla`: undetermined (needs linear_regime, which the sentence does not declare).
- `update_todays_sea_level_map`, clause `update_sla_with_todays_tracks`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/gaussx** (Core), read.
- [`kalman_gain`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-infer/src/gaussx_infer/_ssm/_kalman.py#L729) in `packages/gaussx-infer/src/gaussx_infer/_ssm/_kalman.py`
- [`etkf_analysis`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-infer/src/gaussx_infer/_ensemble/_etkf.py#L205) in `packages/gaussx-infer/src/gaussx_infer/_ensemble/_etkf.py`

## Other notations

```tex
\mat{G} = \gmat{\Sigma}_x \mat{H}^\top (\mat{H} \gmat{\Sigma}_x \mat{H}^\top + \gmat{\Sigma}_\varepsilon)^{-1}
\gvect{\mu}_{x \mid y} = \gvect{\mu}_x + \mat{G} (\vect{y} - \mat{H} \gvect{\mu}_x)
\gmat{\Sigma}_{x \mid y} = (\mat{I} - \mat{G} \mat{H}) \gmat{\Sigma}_x
```

```numpy
gain = np.linalg.solve(H @ P @ H.T + R, H @ P).T
analysis = forecast + gain @ (observed - H @ forecast)
```

## Principles it rests on

- `error_propagation`: The error of a product is dominated by its least certain factor.

## Sources

- Kalman (1960), J. Basic Eng. 82, 35–45
