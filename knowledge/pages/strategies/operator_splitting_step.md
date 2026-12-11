# operator_splitting_step

Also called: Strang splitting.

Taught in: numerical methods (chapter 21), operators (chapter 9).

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: algorithm.
Layer: general.

Advance a model with several processes by stepping each process alone, one after another, each with the method that suits it.

## What the name hides

That the processes are not really sequential: the error of taking them in turn is set by how much they fail to commute, and it stays even when each sub-step is exact.
The order matters, and a symmetric order is one order of accuracy better.

## In maths

```text
x_{t+1} = e^(Δt A / 2) e^(Δt B) e^(Δt A / 2) x_t
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `state` | (cell) | `{value}` |
| output | `next_state` | (cell) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `second_order_in_the_step` | none |
| `point_value` | `state_after_the_steps` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `3*T*F*N` | derived: T steps, each three sub-steps (half a step_a, a step_b, half a step_a), taken to cost F operations for each of the N cells |
| memory | `2*N` | derived: the state and the result of a sub-step, N numbers each |
| accuracy | `h**2` | cited: Strang (1968), On the construction and comparison of difference schemes, SIAM J. Numer. Anal. 5(3), 506–517: the symmetric splitting has order 2 |

## Where it is used

- `advance_a_plume_by_splitting`, clause `advance_plume_an_hour`: admitted. It is in the plan selection chose.
- `advect_sst_with_long_steps`, clause `advect_sst_ten_days`: unbound (no binding from the clause's nouns to its contract).
- `forecast_an_ensemble_with_a_neural_operator`, clause `advance_qg_ensemble_a_day`: unbound (no binding from the clause's nouns to its contract).
- `forecast_sea_level_anomaly`, clause `forecast_sla_ten_days`: wrong answer (asked for state_at_lead; it gives second_order_in_the_step, state_after_the_steps).
- `mix_a_column_for_a_month`, clause `mix_column_a_month`: unbound (no binding from the clause's nouns to its contract).
- `red_noise_records_at_a_buoy`, clause `draw_red_noise_records`: wrong answer (asked for one_draw_of_the_path; it gives second_order_in_the_step, state_after_the_steps).
- `step_qg_model_ten_days`, clause `step_qg_ten_days`: unbound (no binding from the clause's nouns to its contract).
- `virtual_drifters_in_the_gulf_stream`, clause `track_virtual_drifters`: wrong answer (asked for path_of_each_parcel; it gives second_order_in_the_step, state_after_the_steps).

## In GeoStack

**jejjohnson/integrix** (Core), read.
- [`split_explicit_step`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/march/_split_explicit.py#L88) in `src/integrix/_src/march/_split_explicit.py`

How the code differs from this entry:
It splits fast from slow terms and sub-steps the fast ones, which is one kind of splitting; it is not the symmetric three-part step of the entry.

## Other notations

```tex
\vect{x}_{t+1} = e^{\Delta t \mat{A} / 2} e^{\Delta t \mat{B}} e^{\Delta t \mat{A} / 2} \vect{x}_t
```

```python
state = step_a(step_b(step_a(state, step / 2), step), step / 2)
```
