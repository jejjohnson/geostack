# sample_mean

Taught in: maths (chapter 8).

Verb: `aggregate`, a kind of `accumulation`.
Rung: primitive.
Layer: general.

The average of a sample.

## What the name hides

Who is in the sample.
The average of what was seen is the average of what happened only if being seen did not depend on the value.

## In maths

```text
x̄ = (1 / n) Σ_i x_i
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
| time | `n` | illustrative |
| memory | `19 + 1*n` | measured, `numpy` notation, in `geobench/costs/second_batch.json` |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `average_basin_column_over_a_decade`, clause `average_decade_xch4`: infeasible (declared memory 800.0 GB is over the platform).
- `clean_a_basin_flood_mask`, clause `stitch_mask_patches`: wrong answer (asked for weighted_blend; it gives mean_of_a_sample).
- `count_scenes_across_missions`, clause `count_distinct_scenes`: wrong answer (asked for approximate_count; it gives mean_of_a_sample).
- `count_sources_seen`, clause `count_distinct_sources`: wrong answer (asked for approximate_count; it gives mean_of_a_sample).
- `count_summer_maxima_by_bin`, clause `histogram_of_summer_maxima`: wrong answer (asked for count_per_bin; it gives mean_of_a_sample).
- `despeckle_a_basin_mosaic`, clause `stitch_despeckled_patches`: wrong answer (asked for weighted_blend; it gives mean_of_a_sample).
- `estimate_heat_return_period`, clause `take_annual_maximum`: wrong answer (asked for extreme_of_a_sample; it gives mean_of_a_sample).
- `estimate_sea_level_trend`, clause `average_sea_level_by_month`: wrong answer (asked for one_value_per_group; it gives mean_of_a_sample).
- `find_dominant_tides`, clause `combine_harmonic_pairs`: wrong answer (asked for one_value_per_group; it gives mean_of_a_sample).
- `find_heatwave_events`, clause `summarise_heatwave`: wrong answer (asked for records_with_attributes; it gives mean_of_a_sample).
- `group_detections_into_sources`, clause `locate_sources`: admitted. It is in the plan selection chose.
- `mean_of_a_forty_year_sst_archive`, clause `mean_of_the_sst_archive`: infeasible (declared memory 1600.0 GB is over the platform).
- `rank_facilities_by_unreported_methane`, clause `average_detected_rate`: admitted. It is in the plan selection chose.
- `rolling_maximum_temperature`, clause `rolling_seven_day_max`: wrong answer (asked for one_value_per_row; it gives mean_of_a_sample).
- `smooth_buoy_temperature`, clause `running_mean_31_days`: wrong answer (asked for one_value_per_row; it gives mean_of_a_sample).
- `track_ocean_eddies`, clause `summarise_eddy`: wrong answer (asked for records_with_attributes; it gives mean_of_a_sample).

## In GeoStack

**jejjohnson/pipekit** (Core), read.
- [`GroupBy`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/operators/_seq.py#L275) in `packages/pipekit-ops/src/pipekit_ops/operators/_seq.py`
- [`Reduce`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/operators/_seq.py#L163) in `packages/pipekit-ops/src/pipekit_ops/operators/_seq.py`

How the code differs from this entry:
These are the grouping and a general fold over a list of items; the mean itself is whatever function the caller folds with.
On arrays, the mean is NumPy's or xarray's own.

## Other notations

```tex
\bar{x} = \frac{1}{n} \sum_{i=1}^{n} x_i
```

```numpy
values.mean()
```

```sql
SELECT avg(value) FROM sample
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
- `detection_limit`: A test with a fixed false-alarm rate misses signals below a size set by the noise, so no detection is not no source.
