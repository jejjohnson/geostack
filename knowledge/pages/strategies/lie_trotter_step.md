# lie_trotter_step

Also called: Lie splitting, sequential splitting.

Taught in: operators (chapter 9).

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: algorithm.
Layer: general.

Advance a model with two processes by a full step of one and then a full step of the other, over and over.

## What the name hides

That the processes do not commute, so taking them in turn leaves an error of the order of the step itself, however exact each sub-step.
That the symmetric order costs one more half-step per step and removes that order of error.
And which process goes first, which shifts the answer.

## In maths

```text
x_{t+1} = e^(Δt B) e^(Δt A) x_t
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `state` | (cell) | `{value}` |
| output | `next_state` | (cell) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `first_order_in_the_step` | none |
| `point_value` | `state_after_the_steps` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*T*F*N` | derived: T steps, each two sub-steps (step_a, then step_b), taken to cost F operations for each of the N cells |
| memory | `2*N` | derived: the state and the result of a sub-step, N numbers each |
| accuracy | `h` | cited: McLachlan and Quispel (2002), Splitting methods, Acta Numerica 11, 341–434: Lie–Trotter splitting has order 1 |

## Where it is used

- `advance_a_plume_by_splitting`, clause `advance_plume_an_hour`: admitted. No plan with it is feasible: error 0.05 over 0.01.
- `advect_sst_with_long_steps`, clause `advect_sst_ten_days`: unbound (no binding from the clause's nouns to its contract).
- `forecast_an_ensemble_with_a_neural_operator`, clause `advance_qg_ensemble_a_day`: unbound (no binding from the clause's nouns to its contract).
- `forecast_sea_level_anomaly`, clause `forecast_sla_ten_days`: wrong answer (asked for state_at_lead; it gives first_order_in_the_step, state_after_the_steps).
- `mix_a_column_for_a_month`, clause `mix_column_a_month`: unbound (no binding from the clause's nouns to its contract).
- `red_noise_records_at_a_buoy`, clause `draw_red_noise_records`: wrong answer (asked for one_draw_of_the_path; it gives first_order_in_the_step, state_after_the_steps).
- `step_qg_model_ten_days`, clause `step_qg_ten_days`: unbound (no binding from the clause's nouns to its contract).
- `virtual_drifters_in_the_gulf_stream`, clause `track_virtual_drifters`: wrong answer (asked for path_of_each_parcel; it gives first_order_in_the_step, state_after_the_steps).

## In GeoStack

Searched for and not found.
Searched: integrix's march and pipekit-cycle, for "trotter", "lie" and "split"; integrix's split_explicit_step sub-steps the fast terms of one model, and no step takes two processes in turn.

## Other notations

```tex
\vect{x}_{t+1} = e^{\Delta t \mat{B}} e^{\Delta t \mat{A}} \vect{x}_t
```

```python
state = step_b(step_a(state, step), step)
```

## Sources

- Trotter (1959), Proc. Amer. Math. Soc. 10(4), 545–551
