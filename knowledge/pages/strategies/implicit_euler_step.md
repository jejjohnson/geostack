# implicit_euler_step

Also called: backward Euler.

Taught in: numerical methods (chapter 23).

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: algorithm.
Layer: general.

Advance a state by one step using its rate of change at the end of the step, which means solving a system at every step.

## What the name hides

That it is stable at any step, and that stable is not accurate: a step far past the explicit limit damps fast motions that were really there.
The solve, linear or not, is the cost and usually the method.

## In maths

```text
x_{t+1} = x_t + Δt f(x_{t+1});  for a linear f = L:  (I − Δt L) x_{t+1} = x_t
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `state` | ({element}) | `{value}` |
| output | `next_state` | ({element}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `stable_at_any_step` | none |
| `point_value` | `state_after_the_steps` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `30*K*T*N` | illustrative |
| memory | `5*N` | derived: the state, and the solution, residual, search direction and operator product of the iterative solve, N numbers each |
| accuracy | `h` | cited: Hairer and Wanner (1996), Solving Ordinary Differential Equations II, 2nd ed.: the implicit Euler method has order 1, so the error after a fixed time falls like h |

## Where it is used

- `advance_a_plume_by_splitting`, clause `advance_plume_an_hour`: unbound (no binding from the clause's nouns to its contract).
- `advect_sst_with_long_steps`, clause `advect_sst_ten_days`: admitted. A feasible plan uses it, but a faster one was chosen.
- `forecast_an_ensemble_with_a_neural_operator`, clause `advance_qg_ensemble_a_day`: unbound (no binding from the clause's nouns to its contract).
- `forecast_sea_level_anomaly`, clause `forecast_sla_ten_days`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `mix_a_column_for_a_month`, clause `mix_column_a_month`: admitted. It is in the plan selection chose.
- `red_noise_records_at_a_buoy`, clause `draw_red_noise_records`: wrong answer (asked for one_draw_of_the_path; it gives stable_at_any_step, state_after_the_steps).
- `step_qg_model_ten_days`, clause `step_qg_ten_days`: admitted. No plan with it is feasible: error 0.05 over 0.01.
- `virtual_drifters_in_the_gulf_stream`, clause `track_virtual_drifters`: wrong answer (asked for path_of_each_parcel; it gives stable_at_any_step, state_after_the_steps).

## In GeoStack

**jejjohnson/integrix** (Core), read.
- [`IMEX_SSP2`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/march/_imex.py#L36) in `src/integrix/_src/march/_imex.py`

How the code differs from this entry:
It is an implicit–explicit pair of second order, which treats only the stiff term implicitly; there is no plain backward Euler step.

## Other notations

```tex
(\mat{I} - \Delta t \mat{L}) \vect{x}_{t+1} = \vect{x}_t
```

```lineax
next_state = lx.linear_solve(identity - step * operator, state).value
```
