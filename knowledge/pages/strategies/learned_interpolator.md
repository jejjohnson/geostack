# learned_interpolator

Taught in: scientific ml (chapter 4).

Verb: `map`, a kind of `estimation`.
Rung: model.
Layer: general.

A fitted network that maps sparse observations to a field and its uncertainty, such as 4DVarNet.

## What the name hides

The data it was trained on: a field unlike those, or observations laid out another way, gives an answer with no warning, and its uncertainty is calibrated only on fields like the ones it was trained on.

## In maths

```text
x̂, v = g_θ(y, locations)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `obs_values` | (obs) | `{value}` |
| input | `obs_locations` | (obs, coord) | `{length}` |
| input | `grid_locations` | (cell, coord) | `{length}` |
| output | `mean` | (cell) | `{value}` |
| output | `variance` | (cell) | `{value}2` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `calibrated_interval_per_cell` | `trained_model_available` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1e5*N` | illustrative |
| memory | `1e3*N` | illustrative |
| accuracy | `data_dependent` |  |

## Where it is used

- `argo_profile_at_every_metre`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives calibrated_interval_per_cell).
- `fill_cloud_gaps_sst`, clause `reconstruct_under_clouds`: wrong answer (asked for best_estimate_per_cell; it gives calibrated_interval_per_cell).
- `find_dominant_tides`, clause `fill_gauge_gaps`: wrong answer (asked for between_neighbours; it gives calibrated_interval_per_cell).
- `heat_content_of_a_profile`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives calibrated_interval_per_cell).
- `map_methane_column`, clause `map_xch4`: undetermined (needs trained_model_available, which the sentence does not declare).
- `map_sea_surface_height`, clause `map_sla`: undetermined (needs trained_model_available, which the sentence does not declare).

## In GeoStack

**jejjohnson/vardax** (GeoML), read.
- [`learned_descent`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/descent.py#L114) in `src/vardax/_src/descent.py`
- [`solve_4dvarnet_1d_fixedpoint`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/solver.py#L72) in `src/vardax/_src/solver.py`

How the code differs from this entry:
These are the solver loops of 4DVarNet.
Whether they return an uncertainty was not checked.

## Other notations

```tex
(\hat{\vect{x}}, \vect{v}) = g_{\gvect{\theta}}(\vect{y}, \mat{S})
```

```python
mean, variance = model(obs_values, obs_locations, grid_locations)
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Fablet et al. (2021), J. Adv. Model. Earth Syst. 13, e2021MS002572
