# local_optimal_interpolation

Taught in: scientific ml (chapter 3).

Verb: `map`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Optimal interpolation of each cell from its m nearest observations only.

## What the name hides

That a cell's estimate jumps where its set of nearest observations changes, so the field is not smooth from one cell to the next, and that the number of neighbours trades accuracy against cost.

## Steps

The name stands for these steps, joined by `for_each`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`nearest_observations`](nearest_observations.md) | `select` | The m points of a set that lie closest to a given location. |
| 2 | [`optimal_interpolation`](optimal_interpolation.md) | `map` | Best linear unbiased estimate of a zero-mean field from noisy point observations, with its error variance. |

## In maths

```text
for each cell g: x̂_g = k_gX' (K_X'X' + σ² I)⁻¹ y',  X' = the m observations nearest to g
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `obs_values` | (obs) | `{value}` |
| input | `obs_locations` | (obs, coord) | `{length}` |
| input | `grid_locations` | (cell, coord) | `{length}` |
| output | `mean` | (cell) | `{value}` |
| output | `variance` | (cell) | `{value}2` |

Settings: `kernel` = `matern32`, `length_scale` = `None`, `prior_variance` = `None`, `noise_variance` = `None`, `neighbours` = `200`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `best_linear_estimate_per_cell` | `prior_covariance_declared` = True |
| `distribution` | `calibrated_interval_per_cell` | `prior_covariance_declared` = True, `noise` = gaussian |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `N*(M + m**3)` | illustrative |
| memory | `N + M + m**2` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `argo_profile_at_every_metre`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives best_linear_estimate_per_cell, calibrated_interval_per_cell).
- `fill_cloud_gaps_sst`, clause `reconstruct_under_clouds`: wrong answer (asked for best_estimate_per_cell; it gives best_linear_estimate_per_cell, calibrated_interval_per_cell).
- `find_dominant_tides`, clause `fill_gauge_gaps`: wrong answer (asked for between_neighbours; it gives best_linear_estimate_per_cell, calibrated_interval_per_cell).
- `heat_content_of_a_profile`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives best_linear_estimate_per_cell, calibrated_interval_per_cell).
- `map_methane_column`, clause `map_xch4`: admitted. It is in the plan selection chose.
- `map_sea_surface_height`, clause `map_sla`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: vardax and gaussx at the commits above, for "local", "neighbour", "nearest", "patch" and "vecchia" among public functions and classes. vardax has patch utilities for time windows and no interpolation limited to the nearest observations.
The bench assembles one from kernellib's Matern, gaussx's conditional and a SciPy neighbour search (geokb/_src/bench/ssh_geostack.py), which is the function GeoStack lacks.

## Other notations

```tex
\hat{x}_g = \vect{k}_{g X^{\prime}} (\mat{K}_{X^{\prime} X^{\prime}} + \sigma^2 \mat{I})^{-1} \vect{y}^{\prime}
X^{\prime} = \text{the } m \text{ observations nearest to } g
```

```scipy
distance, nearest = spatial.cKDTree(obs_locations).query(grid_locations, k=200)
```

## Principles it rests on

- `error_propagation`: The error of a product is dominated by its least certain factor.
- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Le Traon, Nadal and Ducet (1998), J. Atmos. Oceanic Technol. 15, 522–534
