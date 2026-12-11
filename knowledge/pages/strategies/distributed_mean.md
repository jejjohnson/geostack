# distributed_mean

Also called: mean by map and reduce.

Lives: distributed.

Verb: `aggregate`, a kind of `accumulation`.
Rung: algorithm.
Layer: general.

A mean over more values than fit in memory: each worker reads its files and returns a sum and a count, and the pairs are added in any order.

## What the name hides

That the partial results combine in any order, which a sum and a count do and a median does not.
Floating-point sums in a different order give slightly different answers.

## Steps

The name stands for these steps, joined by `for_each`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`map_reduce`](map_reduce.md) | `aggregate` | Apply one function to every piece of a dataset, then combine the results two at a time; with one worker it is a single pass that keeps a running summary. |

## In maths

```text
x̄ = (Σ_p S_p) / (Σ_p n_p),  S_p, n_p the sum and count of piece p
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({sample}) | `{value}` |
| output | `mean` | scalar | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `mean_of_a_sample` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*n` | illustrative |
| memory | `B` | derived: one block of B values on each worker |
| accuracy | `0.0` | derived: no error of method: a sum of the blocks' sums and a division, exact but for rounding of order n u at worst (Higham (2002), Accuracy and Stability of Numerical Algorithms, 2nd ed., ch. 4), which the claim leaves out |

## Where it is used

- `average_basin_column_over_a_decade`, clause `average_decade_xch4`: admitted. It is in the plan selection chose.
- `clean_a_basin_flood_mask`, clause `stitch_mask_patches`: wrong answer (asked for weighted_blend; it gives mean_of_a_sample).
- `count_scenes_across_missions`, clause `count_distinct_scenes`: wrong answer (asked for approximate_count; it gives mean_of_a_sample).
- `count_sources_seen`, clause `count_distinct_sources`: wrong answer (asked for approximate_count; it gives mean_of_a_sample).
- `count_summer_maxima_by_bin`, clause `histogram_of_summer_maxima`: wrong answer (asked for count_per_bin; it gives mean_of_a_sample).
- `despeckle_a_basin_mosaic`, clause `stitch_despeckled_patches`: wrong answer (asked for weighted_blend; it gives mean_of_a_sample).
- `estimate_heat_return_period`, clause `take_annual_maximum`: wrong answer (asked for extreme_of_a_sample; it gives mean_of_a_sample).
- `estimate_sea_level_trend`, clause `average_sea_level_by_month`: wrong answer (asked for one_value_per_group; it gives mean_of_a_sample).
- `find_dominant_tides`, clause `combine_harmonic_pairs`: wrong answer (asked for one_value_per_group; it gives mean_of_a_sample).
- `find_heatwave_events`, clause `summarise_heatwave`: wrong answer (asked for records_with_attributes; it gives mean_of_a_sample).
- `group_detections_into_sources`, clause `locate_sources`: unbound (no binding from the clause's nouns to its contract).
- `mean_of_a_forty_year_sst_archive`, clause `mean_of_the_sst_archive`: admitted. It is in the plan selection chose.
- `rank_facilities_by_unreported_methane`, clause `average_detected_rate`: unbound (no binding from the clause's nouns to its contract).
- `rolling_maximum_temperature`, clause `rolling_seven_day_max`: wrong answer (asked for one_value_per_row; it gives mean_of_a_sample).
- `smooth_buoy_temperature`, clause `running_mean_31_days`: wrong answer (asked for one_value_per_row; it gives mean_of_a_sample).
- `track_ocean_eddies`, clause `summarise_eddy`: wrong answer (asked for records_with_attributes; it gives mean_of_a_sample).

## In GeoStack

**jejjohnson/pipekit** (GeoStack), read.
- [`Map`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/execution/_map.py#L254) in `packages/pipekit-ops/src/pipekit_ops/execution/_map.py`
- [`Fold`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/execution/_map.py#L692) in `packages/pipekit-ops/src/pipekit_ops/execution/_map.py`

How the code differs from this entry:
A general map over pieces and a fold of their results; the sum and the count that make a mean are the caller's operators.

## Other notations

```tex
\bar{x} = \frac{\sum_p S_p}{\sum_p n_p}
```

```dask
mean = values.sum().compute() / values.size
```
