# fourier_neural_operator

Also called: FNO, neural operator.

Taught in: operators (chapter 12).

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: model.
Layer: general.

Map a field to the field some time later with a network whose layers multiply the field's lowest Fourier modes by learned weights, trained on pairs from a model.

## What the name hides

The training pairs and the model and regimes they came from: a state unlike them is extrapolation.
That the Fourier layers treat the domain as periodic, so a coast or an open boundary needs padding.
That only the modes it keeps are learned, so detail finer than them is left to the pointwise layers.
And an error that is a property of the training, known only from held-out runs.

## In maths

```text
v_{l+1}(s) = σ(W v_l(s) + 𝓕⁻¹(R_l · 𝓕v_l)(s)),  x_{t+Δ} ≈ Q v_L
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `state` | ({element}) | `{value}` |
| output | `next_state` | ({element}) | `{value}` |

Settings: `modes` = `16`, `width` = `32`, `layers` = `4`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `state_after_the_steps` | `trained_model_available` = True, `periodic_domain` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `8000*N` | illustrative |
| memory | `20*N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `advance_a_plume_by_splitting`, clause `advance_plume_an_hour`: undetermined (needs trained_model_available, which the sentence does not declare).
- `advect_sst_with_long_steps`, clause `advect_sst_ten_days`: undetermined (needs trained_model_available, which the sentence does not declare).
- `forecast_an_ensemble_with_a_neural_operator`, clause `advance_qg_ensemble_a_day`: admitted. It is in the plan selection chose.
- `forecast_sea_level_anomaly`, clause `forecast_sla_ten_days`: wrong answer (asked for state_at_lead; it gives state_after_the_steps).
- `mix_a_column_for_a_month`, clause `mix_column_a_month`: undetermined (needs trained_model_available, which the sentence does not declare).
- `red_noise_records_at_a_buoy`, clause `draw_red_noise_records`: wrong answer (asked for one_draw_of_the_path; it gives state_after_the_steps).
- `step_qg_model_ten_days`, clause `step_qg_ten_days`: undetermined (needs trained_model_available, which the sentence does not declare).
- `virtual_drifters_in_the_gulf_stream`, clause `track_virtual_drifters`: wrong answer (asked for path_of_each_parcel; it gives state_after_the_steps).

## In GeoStack

**jejjohnson/geonnax** (GeoML), read.
- [`FNO`](https://github.com/jejjohnson/geonnax/blob/463beeb13050edadc16cbccded61a3c94a6cf6c6/src/geonnax/_src/operators/_fno.py#L186) in `src/geonnax/_src/operators/_fno.py`
- [`DomainPadding`](https://github.com/jejjohnson/geonnax/blob/463beeb13050edadc16cbccded61a3c94a6cf6c6/src/geonnax/_src/operators/_fno.py#L21) in `src/geonnax/_src/operators/_fno.py`

How the code differs from this entry:
The network alone, with optional factorised spectral weights and padding for a domain that is not periodic; training it on a model's pairs is the caller's (or pipekit-train's).

## Other notations

```tex
v_{l+1}(\vect{s}) = \sigma ( \mat{W} v_l(\vect{s}) + \mathcal{F}^{-1} ( \mat{R}_l \cdot \mathcal{F} v_l ) (\vect{s}) )
```

```geonnax
next_state = fno(state)
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Li et al. (2021), Fourier neural operator for parametric partial differential equations, ICLR
