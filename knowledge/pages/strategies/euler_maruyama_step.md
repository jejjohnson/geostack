# euler_maruyama_step

Taught in: numerical methods (chapter 22).

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: primitive.
Layer: general.

Advance a state that is pushed by noise: one deterministic step, plus a random kick that grows with the square root of the step.

## What the name hides

The square root: a kick proportional to the step is a different, noiseless model.
That single paths converge only with the square root of the step.
And which reading of the noise, Itô or Stratonovich, the model was written in.

## In maths

```text
x_{t+1} = x_t + Δt f(x_t) + √Δt g(x_t) ξ_t, with ξ_t standard normal
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `state` | ({element}) | `{value}` |
| output | `path` | (time, {element}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `one_draw_of_the_path` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*T*F*N` | illustrative |
| memory | `T*N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `advance_a_plume_by_splitting`, clause `advance_plume_an_hour`: wrong answer (asked for state_after_the_steps; it gives one_draw_of_the_path).
- `advect_sst_with_long_steps`, clause `advect_sst_ten_days`: wrong answer (asked for state_after_the_steps; it gives one_draw_of_the_path).
- `forecast_an_ensemble_with_a_neural_operator`, clause `advance_qg_ensemble_a_day`: wrong answer (asked for state_after_the_steps; it gives one_draw_of_the_path).
- `forecast_sea_level_anomaly`, clause `forecast_sla_ten_days`: wrong answer (asked for state_at_lead; it gives one_draw_of_the_path).
- `mix_a_column_for_a_month`, clause `mix_column_a_month`: wrong answer (asked for state_after_the_steps; it gives one_draw_of_the_path).
- `red_noise_records_at_a_buoy`, clause `draw_red_noise_records`: admitted. It is in the plan selection chose.
- `step_qg_model_ten_days`, clause `step_qg_ten_days`: wrong answer (asked for state_after_the_steps; it gives one_draw_of_the_path).
- `virtual_drifters_in_the_gulf_stream`, clause `track_virtual_drifters`: wrong answer (asked for path_of_each_parcel; it gives one_draw_of_the_path).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: maruyama, sde, stochastic step.
Plumax steps its Ornstein–Uhlenbeck offsets with the exact transition instead, and filterax and gaussx name the scheme only in comments.

## Other notations

```tex
\vect{x}_{t+1} = \vect{x}_t + \Delta t f(\vect{x}_t) + \sqrt{\Delta t} g(\vect{x}_t) \gvect{\xi}_t
```

```numpy
next_state = state + step * drift(state) + np.sqrt(step) * diffusion(state) * rng.standard_normal(state.shape)
```
