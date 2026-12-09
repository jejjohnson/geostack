# linear_interpolation

Taught in: algorithms (chapter 21), numerical methods (chapter 3).

Lives: in memory.

Verb: `estimation`.
Rung: primitive.
Layer: general.

Estimate a value between two known ones by drawing a straight line between them.

## What the name hides

That nothing happens between two samples that a straight line misses: a peak between them is cut off.
And what is done outside the range, where it either refuses or holds the end value.

## In maths

```text
f(x) ≈ f_i + (f_{i+1} − f_i)(x − x_i) / (x_{i+1} − x_i),  for x_i ≤ x ≤ x_{i+1}
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `positions` | ({element}) | `{coordinate}` |
| input | `values` | ({element}) | `{value}` |
| input | `queries` | ({query}) | `{coordinate}` |
| output | `estimate` | ({query}) | `{value}` |

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `between_neighbours` | `well_sampled` = True |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `20*m` | illustrative |
| memory | `m` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `estimate_heat_return_period`, clause `fit_annual_maxima`: wrong answer (asked for calibrated_interval; it gives between_neighbours).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives between_neighbours).
- `estimate_heat_return_period`, clause `fit_threshold_excesses`: wrong answer (asked for calibrated_interval; it gives between_neighbours).
- `estimate_sea_level_trend`, clause `fit_sea_level_trend`: wrong answer (asked for least_squared_misfit; it gives between_neighbours).
- `find_dominant_tides`, clause `fill_gauge_gaps`: wrong answer (needs well_sampled = True; declared False).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance_per_frequency; it gives between_neighbours).
- `find_dominant_tides`, clause `fit_tidal_harmonics`: wrong answer (asked for least_squared_misfit; it gives between_neighbours).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives between_neighbours).
- `map_methane_column`, clause `map_xch4`: wrong answer (asked for calibrated_interval_per_cell; it gives between_neighbours).
- `map_sea_surface_height`, clause `map_sla`: wrong answer (asked for calibrated_interval_per_cell; it gives between_neighbours).

## In GeoStack

**jejjohnson/functax** (Core), read.
- [`Linear`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/interp/_schemes.py#L302) in `src/functax/_src/interp/_schemes.py`

How the code differs from this entry:
A scheme object for any number of axes on a regular grid, applied through the interpolation machinery, not a function of positions and queries.

## Other notations

```tex
f(x) \approx f_i + (f_{i+1} - f_i) \frac{x - x_i}{x_{i+1} - x_i}
```

```numpy
np.interp(queries, positions, values)
```

## Concepts it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
