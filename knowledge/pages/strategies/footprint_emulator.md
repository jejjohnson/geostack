# footprint_emulator

Also called: emulated footprint, learned Jacobian.

Taught in: operators (chapter 13).

Lives: in memory.

Verb: `observe`, a kind of `transformation`.
Rung: model.
Layer: general.

Predict each observation's row of the Jacobian from the meteorology and where the observation is, with a network trained on rows that the transport model computed.

## What the name hides

The training rows, each one run of the transport model, and the meteorology they covered: met outside it is extrapolation.
An error that is a property of the training, not of the method, and is known only from held-out runs.
And that one network was trained per site in the published case, so a new site or a satellite sounding may need training again.

## In maths

```text
K_{i·} ≈ g_θ(u_i, r_i), g_θ fitted to rows K_{j·} from the transport model
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `locations` | (obs, coord) | `{length}` |
| output | `jacobian` | (obs, {unknown}) | `{signal} / ({rate})` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `linear_response_matrix` | `trained_model_available` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `100*M*E` | illustrative |
| memory | `M*E` | derived: the M by E Jacobian |
| accuracy | `0.05` | illustrative |

## Where it is used

- `blur_a_simulated_scene`, clause `blur_by_point_spread`: wrong answer (asked for same_weights_everywhere; it gives linear_response_matrix).
- `footprints_for_a_week_at_a_tower`, clause `compute_tower_footprints`: wrong answer (needs trained_model_available = True; declared False).
- `footprints_for_a_year_at_four_towers`, clause `compute_tower_footprints`: admitted. It is in the plan selection chose.
- `invert_basin_emissions`, clause `build_transport_jacobian`: undetermined (needs trained_model_available, which the sentence does not declare).
- `model_heights_at_the_tracks`, clause `sample_model_at_tracks`: wrong answer (asked for exact_product; it gives linear_response_matrix).
- `plume_from_unit_sources`, clause `superpose_unit_plumes`: wrong answer (asked for sum_of_unit_responses; it gives linear_response_matrix).
- `radiance_at_instrument_resolution`, clause `convolve_with_line_shape`: wrong answer (asked for same_weights_everywhere; it gives linear_response_matrix).
- `smooth_an_sst_map`, clause `smooth_sst_map`: wrong answer (asked for same_weights_everywhere; it gives linear_response_matrix).

## In GeoStack

**jejjohnson/plumax** (GeoModels), read.
- [`emulated_footprint`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/lagrangian/_src/emulator.py#L463) in `src/plumax/lagrangian/_src/emulator.py`
- [`train_footprint_emulator`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/lagrangian/_src/emulator.py#L499) in `src/plumax/lagrangian/_src/emulator.py`

How the code differs from this entry:
The network takes a met context and the receptor's horizontal position, and is trained through pipekit-train on footprints the particle model computed; its 5 % error is the design's target, checked by emulator_relative_error.

## Other notations

```tex
\mat{K}_{i \cdot} \approx g_{\gvect{\theta}}(\vect{u}_i, \vect{r}_i)
```

```plumax
jacobian = emulated_footprint(emulator, met_context, receptors)
```

## Principles it rests on

- `linearisation`: A linear model of a nonlinear measurement holds only while the signal is small.
- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Fillola et al. (2023), Geosci. Model Dev. 16, 1997–2009
