# linear_inverse_model

Also called: LIM, empirical linear forecast.

Verb: `forecast`, a kind of `simulation`.
Rung: model.
Layer: general.

Fit a linear operator that carries the leading patterns of the field from one day to the next, from the record itself, and apply it for as many days as the lead.

## What the name hides

That the field's evolution is linear in a few patterns, with the rest as noise, so a feature that the patterns do not hold (a new eddy) is not forecast.
The number of patterns and the lag the operator is fitted at.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`singular_value_decomposition`](singular_value_decomposition.md) | `decompose` | Write a matrix as a rotation, a stretch along perpendicular directions, and another rotation. |

## In maths

```text
z_{t+τ} = exp(L τ) z_t,  exp(L τ₀) = C(τ₀) C(0)⁻¹,  z the leading EOF amplitudes
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `history` | (time, cell) | `{value}` |
| output | `forecast` | (cell) | `{value}` |

Settings: `modes` = `30`, `fit_lag_days` = `1`, `lead_days` = `10`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `function` | `state_at_lead` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `T*E*N + E**3` | illustrative |
| memory | `E*N + T*N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `advance_a_plume_by_splitting`, clause `advance_plume_an_hour`: wrong answer (asked for state_after_the_steps; it gives state_at_lead).
- `advect_sst_with_long_steps`, clause `advect_sst_ten_days`: wrong answer (asked for state_after_the_steps; it gives state_at_lead).
- `forecast_an_ensemble_with_a_neural_operator`, clause `advance_qg_ensemble_a_day`: wrong answer (asked for state_after_the_steps; it gives state_at_lead).
- `forecast_sea_level_anomaly`, clause `forecast_sla_ten_days`: admitted. It is in the plan selection chose.
- `mix_a_column_for_a_month`, clause `mix_column_a_month`: wrong answer (asked for state_after_the_steps; it gives state_at_lead).
- `red_noise_records_at_a_buoy`, clause `draw_red_noise_records`: wrong answer (asked for one_draw_of_the_path; it gives state_at_lead).
- `step_qg_model_ten_days`, clause `step_qg_ten_days`: wrong answer (asked for state_after_the_steps; it gives state_at_lead).
- `virtual_drifters_in_the_gulf_stream`, clause `track_virtual_drifters`: wrong answer (asked for path_of_each_parcel; it gives state_at_lead).

## In GeoStack

Searched for and not found.
Searched: xrops, vardax and filterax, for "linear_inverse", "propagator" and "lagged". xrops decomposes a field into EOFs; nothing fits an operator that carries their amplitudes forward.

## Other notations

```tex
\vect{z}_{t+\tau} = \exp(\mat{L} \tau) \vect{z}_t
\exp(\mat{L} \tau_0) = \mat{C}(\tau_0) \mat{C}(0)^{-1}
```

```numpy
propagator = lagged_cov @ np.linalg.inv(cov)
forecast = patterns @ np.linalg.matrix_power(propagator, lead) @ amplitudes[-1]
```

## Principles it rests on

- `reference_forecast`: A forecast is skilful only by comparison with a forecast that costs nothing, such as persistence or climatology, scored on the same cases.
