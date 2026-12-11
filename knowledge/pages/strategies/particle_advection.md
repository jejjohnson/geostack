# particle_advection

Also called: Lagrangian tracking.

Taught in: numerical methods (chapter 16).

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: algorithm.
Layer: general.

Follow parcels through a velocity field by moving each one with the velocity where it is.

## What the name hides

The velocity between grid points and between stored times, which has to be interpolated and decides the paths.
That errors grow along a path and are never corrected.
And what happens to a parcel that reaches land or the edge.

## In maths

```text
dx_p/dt = u(x_p, t)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `position` | (particle, coord) | `m` |
| input | `velocity` | (cell, coord) | `m s-1` |
| output | `path` | (time, particle, coord) | `m` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `path_of_each_parcel` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `40*T*N` | illustrative |
| memory | `T*N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `advance_a_plume_by_splitting`, clause `advance_plume_an_hour`: wrong answer (asked for state_after_the_steps; it gives path_of_each_parcel).
- `advect_sst_with_long_steps`, clause `advect_sst_ten_days`: wrong answer (asked for state_after_the_steps; it gives path_of_each_parcel).
- `forecast_an_ensemble_with_a_neural_operator`, clause `advance_qg_ensemble_a_day`: wrong answer (asked for state_after_the_steps; it gives path_of_each_parcel).
- `forecast_sea_level_anomaly`, clause `forecast_sla_ten_days`: wrong answer (asked for state_at_lead; it gives path_of_each_parcel).
- `mix_a_column_for_a_month`, clause `mix_column_a_month`: wrong answer (asked for state_after_the_steps; it gives path_of_each_parcel).
- `red_noise_records_at_a_buoy`, clause `draw_red_noise_records`: wrong answer (asked for one_draw_of_the_path; it gives path_of_each_parcel).
- `step_qg_model_ten_days`, clause `step_qg_ten_days`: wrong answer (asked for state_after_the_steps; it gives path_of_each_parcel).
- `virtual_drifters_in_the_gulf_stream`, clause `track_virtual_drifters`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/plumax** (GeoModels), read.
- [`simulate_lagrangian`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/lagrangian/_src/concentration.py#L39) in `src/plumax/lagrangian/_src/concentration.py`

How the code differs from this entry:
It returns the concentration field the particles make, not their paths.

**jejjohnson/tracerax** (GeoNumerics), read.
- [`ParticleStep`](https://github.com/jejjohnson/tracerax/blob/102c6ded6f72d2dcd3cab9b6313ace710c1743dd/src/tracerax/_src/particles/step.py#L16) in `src/tracerax/_src/particles/step.py`

## Other notations

```tex
\frac{\mathrm{d}\vect{x}_p}{\mathrm{d}t} = \vect{u}(\vect{x}_p, t)
```

```numpy
position = position + step * interpolate(velocity, position)
```
