# elementwise_ratio

Also called: scaled variable.

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Divide one collection by another, element by element, to get the ratio an outcome depends on.

## What the name hides

That the two are aligned on the same elements, and that the denominator is never near zero: a calm day with almost no wind sends the ratio to infinity.

## In maths

```text
r_i = a_i / b_i
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `numerator` | ({element}) | `{top}` |
| input | `denominator` | ({element}) | `{bottom}` |
| output | `ratio` | ({element}) | `{top} / ({bottom})` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `ratio_per_element` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `drifters_from_their_eddy_centres`, clause `drifter_to_eddy_geodesics`: wrong answer (asked for shortest_path_on_the_ellipsoid; it gives ratio_per_element).
- `estimate_detection_probability`, clause `scale_rates_by_wind`: admitted. It is in the plan selection chose.
- `forecast_sea_level_anomaly`, clause `score_against_persistence`: wrong answer (asked for beats_reference; it gives ratio_per_element).
- `map_flood_extent`, clause `difference_backscatter`: wrong answer (asked for difference_per_element; it gives ratio_per_element).
- `rank_facilities_by_unreported_methane`, clause `compute_excess_over_reported`: wrong answer (asked for difference_per_element; it gives ratio_per_element).
- `score_an_ssh_ensemble_forecast`, clause `score_ssh_ensemble`: wrong answer (asked for proper_score; it gives ratio_per_element).

## In GeoStack

**jejjohnson/plumax** (GeoModels), read.
- [`log_flux_wind_ratio`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/population/_src/pod.py#L154) in `src/plumax/population/_src/pod.py`

How the code differs from this entry:
It returns the logarithm of the rate over the wind, the predictor of the detection models, not the ratio itself.

## Other notations

```tex
r_i = a_i / b_i
```

```numpy
ratio = numerator / denominator
```

## Principles it rests on

- `dimensionless_scaling`: When an outcome depends on several quantities only through their ratio, the ratio is the variable to fit on, and data from different conditions line up along it.
- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.
