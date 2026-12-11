# cubic_spline_interpolation

Taught in: numerical methods (chapter 3), algorithms (chapter 21).

Lives: in memory.

Verb: `map`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Draw a smooth curve through known values with a cubic piece between each pair, joined so that slope and curvature have no jumps.

## What the name hides

That it overshoots near a jump, and can go negative between positive values.
The conditions at the two ends, which change the curve near them.
And that it passes through every value, noise included.

## In maths

```text
s(x) = a cubic on each [x_i, x_{i+1}], with s, s′ and s″ continuous and s(x_i) = f_i
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `positions` | ({element}) | `{coordinate}` |
| input | `values` | ({element}) | `{value}` |
| input | `queries` | ({query}) | `{coordinate}` |
| output | `estimate` | ({query}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `smooth_through_every_value` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n + 20*m` | illustrative |
| memory | `4*n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `argo_profile_at_every_metre`, clause `interpolate_profile_smoothly`: admitted. It is in the plan selection chose.
- `fill_cloud_gaps_sst`, clause `reconstruct_under_clouds`: wrong answer (asked for best_estimate_per_cell; it gives smooth_through_every_value).
- `find_dominant_tides`, clause `fill_gauge_gaps`: wrong answer (asked for between_neighbours; it gives smooth_through_every_value).
- `heat_content_of_a_profile`, clause `interpolate_profile_smoothly`: admitted. It is in the plan selection chose.
- `map_methane_column`, clause `map_xch4`: wrong answer (asked for calibrated_interval_per_cell; it gives smooth_through_every_value).
- `map_sea_surface_height`, clause `map_sla`: wrong answer (asked for calibrated_interval_per_cell; it gives smooth_through_every_value).

## In GeoStack

**jejjohnson/functax** (Core), read.
- [`Cubic`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/interp/_schemes.py#L438) in `src/functax/_src/interp/_schemes.py`
- [`BSpline`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/interp/_schemes.py#L474) in `src/functax/_src/interp/_schemes.py`

How the code differs from this entry:
Scheme objects on a regular grid: a local cubic and a B-spline with a prefilter, not a spline through unevenly spaced knots.

## Other notations

```tex
s(x) = a_i + b_i (x - x_i) + c_i (x - x_i)^2 + d_i (x - x_i)^3, \text{ for } x \in [x_i, x_{i+1}]
s(x_i) = f_i, \text{ with } s, s^{\prime}, s^{\prime\prime} \text{ continuous}
```

```scipy
estimate = interpolate.CubicSpline(positions, values)(queries)
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
