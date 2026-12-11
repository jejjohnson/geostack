# semi_lagrangian_advection

Taught in: numerical methods (chapter 21).

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: algorithm.
Layer: general.

Advect a field by asking, for each grid point, where the air there came from, and interpolating the old field at that place.

## What the name hides

That it has no step limit from the wind, which is why it is used.
That it does not conserve the total: each interpolation loses or adds a little.
And the interpolation, which smooths at each step, so many small steps blur more than a few large ones.

## In maths

```text
c(x_i, t + Δt) = c(x_i − Δt u, t)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{value}` |
| input | `velocity` | (cell, coord) | `m s-1` |
| output | `next_field` | (cell) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `stable_at_any_step` | none |
| `point_value` | `state_after_the_steps` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `40*T*P` | illustrative |
| memory | `7.14*P` | measured, `scipy` notation, in `geobench/costs/second_batch.json` |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `advance_a_plume_by_splitting`, clause `advance_plume_an_hour`: unbound (no binding from the clause's nouns to its contract).
- `advect_sst_with_long_steps`, clause `advect_sst_ten_days`: admitted. It is in the plan selection chose.
- `forecast_an_ensemble_with_a_neural_operator`, clause `advance_qg_ensemble_a_day`: unbound (no binding from the clause's nouns to its contract).
- `forecast_sea_level_anomaly`, clause `forecast_sla_ten_days`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `mix_a_column_for_a_month`, clause `mix_column_a_month`: unbound (no binding from the clause's nouns to its contract).
- `red_noise_records_at_a_buoy`, clause `draw_red_noise_records`: wrong answer (asked for one_draw_of_the_path; it gives stable_at_any_step, state_after_the_steps).
- `step_qg_model_ten_days`, clause `step_qg_ten_days`: unbound (no binding from the clause's nouns to its contract).
- `virtual_drifters_in_the_gulf_stream`, clause `track_virtual_drifters`: wrong answer (asked for path_of_each_parcel; it gives stable_at_any_step, state_after_the_steps).

## In GeoStack

**jejjohnson/integrix** (Core), read.
- [`semi_lagrangian_step`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/march/_semi_lagrangian.py#L132) in `src/integrix/_src/march/_semi_lagrangian.py`
- [`SemiLagrangianSolver`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/march/_semi_lagrangian.py#L234) in `src/integrix/_src/march/_semi_lagrangian.py`

## Other notations

```tex
c(\vect{x}_i, t + \Delta t) = c(\vect{x}_i - \Delta t \vect{u}, t)
```

```scipy
next_field = ndimage.map_coordinates(field, departure_points, order=3, mode='nearest')
```
