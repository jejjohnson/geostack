# runge_kutta_step

Also called: RK4.

Taught in: numerical methods (chapter 20).

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: algorithm.
Layer: general.

Advance a state by one step using four evaluations of its rate of change, combined so that the error falls with the fourth power of the step.

## What the name hides

That it is still explicit, with a step limit only a little larger than the simplest scheme's, at four times the cost per step.
And that it conserves nothing by itself: energy or mass drift unless the scheme in space keeps them.

## In maths

```text
x_{t+1} = x_t + (Δt / 6)(k₁ + 2k₂ + 2k₃ + k₄)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `state` | ({element}) | `{value}` |
| output | `next_state` | ({element}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `fourth_order_in_the_step` | none |
| `point_value` | `state_after_the_steps` | `step_within_stability_limit` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4*T*F*N` | derived: T steps, each four evaluations of the tendency (k1 to k4), F operations for each of the N cells; the combination of the stages is left out |
| memory | `5*N` | derived: the state and its four stages, N numbers each |
| accuracy | `h**4` | cited: Hairer, Nørsett and Wanner (1993), Solving Ordinary Differential Equations I, 2nd ed.: the classical Runge–Kutta method has order 4, so the error after a fixed time falls like h⁴ |

## Where it is used

- `advance_a_plume_by_splitting`, clause `advance_plume_an_hour`: undetermined (needs step_within_stability_limit, which the sentence does not declare).
- `advect_sst_with_long_steps`, clause `advect_sst_ten_days`: wrong answer (needs step_within_stability_limit = True; declared False).
- `forecast_an_ensemble_with_a_neural_operator`, clause `advance_qg_ensemble_a_day`: infeasible (declared time 15099 s is over the budget on its own).
- `forecast_sea_level_anomaly`, clause `forecast_sla_ten_days`: wrong answer (asked for state_at_lead; it gives fourth_order_in_the_step, state_after_the_steps).
- `mix_a_column_for_a_month`, clause `mix_column_a_month`: wrong answer (needs step_within_stability_limit = True; declared False).
- `red_noise_records_at_a_buoy`, clause `draw_red_noise_records`: wrong answer (asked for one_draw_of_the_path; it gives fourth_order_in_the_step, state_after_the_steps).
- `step_qg_model_ten_days`, clause `step_qg_ten_days`: admitted. It is in the plan selection chose.
- `virtual_drifters_in_the_gulf_stream`, clause `track_virtual_drifters`: wrong answer (asked for path_of_each_parcel; it gives fourth_order_in_the_step, state_after_the_steps).

## In GeoStack

**jejjohnson/integrix** (Core), read.
- [`rk4_step`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/march/_erk.py#L384) in `src/integrix/_src/march/_erk.py`
- [`RK4Classic`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/march/_erk.py#L176) in `src/integrix/_src/march/_erk.py`

## Other notations

```tex
\vect{x}_{t+1} = \vect{x}_t + \frac{\Delta t}{6} (\vect{k}_1 + 2 \vect{k}_2 + 2 \vect{k}_3 + \vect{k}_4)
```

```numpy
next_state = state + step / 6.0 * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
```
