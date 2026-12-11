# explicit_euler_step

Also called: forward Euler.

Taught in: numerical methods (chapter 20), maths (chapter 13).

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: primitive.
Layer: general.

Advance a state by one step using its rate of change now.

## What the name hides

The step limit set by the fastest process in the model: past it the solution grows without bound, and nothing else warns.
And that the error is proportional to the step, so halving the step only halves it.

## In maths

```text
x_{t+1} = x_t + Δt f(x_t)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `state` | ({element}) | `{value}` |
| output | `next_state` | ({element}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `first_order_in_the_step` | none |
| `point_value` | `state_after_the_steps` | `step_within_stability_limit` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `T*F*N` | derived: T steps, each one evaluation of the tendency, F operations for each of the N cells; the update itself is left out |
| memory | `2*N` | derived: the state and its tendency, N numbers each |
| accuracy | `h` | cited: Hairer, Nørsett and Wanner (1993), Solving Ordinary Differential Equations I, 2nd ed.: Euler's method has order 1, so the error after a fixed time falls like h |

## Where it is used

- `advance_a_plume_by_splitting`, clause `advance_plume_an_hour`: undetermined (needs step_within_stability_limit, which the sentence does not declare).
- `advect_sst_with_long_steps`, clause `advect_sst_ten_days`: wrong answer (needs step_within_stability_limit = True; declared False).
- `forecast_an_ensemble_with_a_neural_operator`, clause `advance_qg_ensemble_a_day`: unbound (no binding from the clause's nouns to its contract).
- `forecast_sea_level_anomaly`, clause `forecast_sla_ten_days`: wrong answer (asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps).
- `mix_a_column_for_a_month`, clause `mix_column_a_month`: wrong answer (needs step_within_stability_limit = True; declared False).
- `red_noise_records_at_a_buoy`, clause `draw_red_noise_records`: wrong answer (asked for one_draw_of_the_path; it gives first_order_in_the_step, state_after_the_steps).
- `step_qg_model_ten_days`, clause `step_qg_ten_days`: admitted. No plan with it is feasible: error 0.05 over 0.01.
- `virtual_drifters_in_the_gulf_stream`, clause `track_virtual_drifters`: wrong answer (asked for path_of_each_parcel; it gives first_order_in_the_step, state_after_the_steps).

## In GeoStack

**jejjohnson/integrix** (Core), read.
- [`euler_step`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/march/_erk.py#L294) in `src/integrix/_src/march/_erk.py`
- [`ForwardEulerDfx`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/march/_erk.py#L56) in `src/integrix/_src/march/_erk.py`

## Other notations

```tex
\vect{x}_{t+1} = \vect{x}_t + \Delta t f(\vect{x}_t)
```

```numpy
next_state = state + step * tendency(state)
```
