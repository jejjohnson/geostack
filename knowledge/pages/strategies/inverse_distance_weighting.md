# inverse_distance_weighting

Taught in: algorithms (chapter 21).

Verb: `map`, a kind of `estimation`.
Rung: primitive.
Layer: general.

Average of the observations, each weighted by a power of its inverse distance to the cell.

## What the name hides

The power, which sets how fast a weight falls with distance and which nothing in the data decides.
That it gives no error.
And that every estimate lies between the smallest and the largest observation, so it cannot show a peak that no observation hit.

## In maths

```text
x̂_g = Σ_i w_i y_i / Σ_i w_i,  w_i = d(g, i)^(−p)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `obs_values` | (obs) | `{value}` |
| input | `obs_locations` | (obs, coord) | `{length}` |
| input | `grid_locations` | (cell, coord) | `{length}` |
| output | `mean` | (cell) | `{value}` |

Settings: `power` = `2`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `weighted_average_per_cell` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `N*M` | illustrative |
| memory | `N + M` | illustrative |
| accuracy | `data_dependent` |  |

## Where it is used

- `argo_profile_at_every_metre`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives weighted_average_per_cell).
- `fill_cloud_gaps_sst`, clause `reconstruct_under_clouds`: wrong answer (asked for best_estimate_per_cell; it gives weighted_average_per_cell).
- `find_dominant_tides`, clause `fill_gauge_gaps`: wrong answer (asked for between_neighbours; it gives weighted_average_per_cell).
- `heat_content_of_a_profile`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives weighted_average_per_cell).
- `map_methane_column`, clause `map_xch4`: wrong answer (asked for calibrated_interval_per_cell; it gives weighted_average_per_cell).
- `map_sea_surface_height`, clause `map_sla`: wrong answer (asked for calibrated_interval_per_cell; it gives weighted_average_per_cell).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`inverse_distance`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/_src/scattered.py#L77) in `packages/geotoolz-ops/src/geoops/_src/scattered.py`

How the code differs from this entry:
It uses the k nearest sources within a radius, and delegates the arithmetic to functax.

## Other notations

```tex
\hat{x}_g = \frac{\sum_i w_i y_i}{\sum_i w_i}
w_i = d(g, i)^{-p}
```

```numpy
distance = np.linalg.norm(grid_locations[:, None] - obs_locations[None], axis=-1)
weights = distance**-power
mean = weights @ obs_values / weights.sum(axis=1)
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
