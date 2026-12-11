# mse_skill_score

Also called: skill score, mean square error skill score.

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Score a set of forecasts by how much smaller their squared error is than that of a reference forecast on the same cases, and say whether it is smaller at all.

## What the name hides

The reference, which decides what skill means: persistence at short leads, climatology at long ones.
That the cases are the same for both and the verifying field the same, which includes its own error.

## Steps

The name stands for these steps, joined by `for_each`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`persistence_forecast`](persistence_forecast.md) | `forecast` | Forecast that the field at the lead is the field today. |

## In maths

```text
SS = 1 − MSE(forecast) / MSE(reference);  the forecast beats the reference when SS > 0
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `forecasts` | ({case}, cell) | `{value}` |
| input | `record` | (time, cell) | `{value}` |
| output | `decision` | scalar | `1` |

Settings: `reference` = `persistence`, `lead_days` = `10`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `boolean` | `beats_reference` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `3*H*N` | illustrative |
| memory | `2*N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `drifters_from_their_eddy_centres`, clause `drifter_to_eddy_geodesics`: wrong answer (asked for shortest_path_on_the_ellipsoid; it gives beats_reference).
- `estimate_detection_probability`, clause `scale_rates_by_wind`: wrong answer (asked for ratio_per_element; it gives beats_reference).
- `forecast_sea_level_anomaly`, clause `score_against_persistence`: admitted. It is in the plan selection chose.
- `map_flood_extent`, clause `difference_backscatter`: wrong answer (asked for difference_per_element; it gives beats_reference).
- `rank_facilities_by_unreported_methane`, clause `compute_excess_over_reported`: wrong answer (asked for difference_per_element; it gives beats_reference).
- `score_an_ssh_ensemble_forecast`, clause `score_ssh_ensemble`: wrong answer (asked for proper_score; it gives beats_reference).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`rmse_skill_scores`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/metrics/_src/composite.py#L15) in `packages/xrtoolz-ops/src/xrops/metrics/_src/composite.py`

How the code differs from this entry:
RMSE diagnostics of a prediction against one reference field (the truth); there is no reference forecast, such as persistence, against which the prediction's error is compared.

## Other notations

```tex
\mathrm{SS} = 1 - \frac{\mathrm{MSE}_f}{\mathrm{MSE}_r}
```

```numpy
skill = 1 - np.mean((forecasts - verifying) ** 2) / np.mean((persisted - verifying) ** 2)
decision = skill > 0
```

## Principles it rests on

- `reference_forecast`: A forecast is skilful only by comparison with a forecast that costs nothing, such as persistence or climatology, scored on the same cases.

## Sources

- Murphy (1988), Mon. Weather Rev. 116(12), 2417–2424
