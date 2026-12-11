# elementwise_difference

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Subtract one collection from another, element by element.

## What the name hides

That the two are aligned on the same elements and in the same units.

## In maths

```text
d_i = a_i − b_i
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `minuend` | ({element}) | `{value}` |
| input | `subtrahend` | ({element}) | `{value}` |
| output | `difference` | ({element}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `difference_per_element` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `drifters_from_their_eddy_centres`, clause `drifter_to_eddy_geodesics`: wrong answer (asked for shortest_path_on_the_ellipsoid; it gives difference_per_element).
- `estimate_detection_probability`, clause `scale_rates_by_wind`: wrong answer (asked for ratio_per_element; it gives difference_per_element).
- `forecast_sea_level_anomaly`, clause `score_against_persistence`: wrong answer (asked for beats_reference; it gives difference_per_element).
- `map_flood_extent`, clause `difference_backscatter`: admitted. It is in the plan selection chose.
- `rank_facilities_by_unreported_methane`, clause `compute_excess_over_reported`: admitted. It is in the plan selection chose.
- `score_an_ssh_ensemble_forecast`, clause `score_ssh_ensemble`: wrong answer (asked for proper_score; it gives difference_per_element).

## In GeoStack

Searched for and not found.
Searched: Not searched for as a function: it is the subtraction of two arrays, which NumPy, JAX and xarray provide and no library of the stack wraps.

## Other notations

```tex
d_i = a_i - b_i
```

```numpy
minuend - subtrahend
```

## Principles it rests on

- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.
