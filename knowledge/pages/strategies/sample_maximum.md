# sample_maximum

Taught in: maths (chapter 15).

Verb: `aggregate`, a kind of `accumulation`.
Rung: primitive.
Layer: general.

The largest value of a sample.

## What the name hides

That the largest value of a sample grows with the size of the sample, so maxima of samples of different sizes cannot be compared, and that it is set by one member alone.

## In maths

```text
m = max_i x_i
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({sample}) | `{value}` |
| output | `maximum` | scalar | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `extreme_of_a_sample` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `average_basin_column_over_a_decade`, clause `average_decade_xch4`: wrong answer (asked for mean_of_a_sample; it gives extreme_of_a_sample).
- `clean_a_basin_flood_mask`, clause `stitch_mask_patches`: wrong answer (asked for weighted_blend; it gives extreme_of_a_sample).
- `count_scenes_across_missions`, clause `count_distinct_scenes`: wrong answer (asked for approximate_count; it gives extreme_of_a_sample).
- `count_sources_seen`, clause `count_distinct_sources`: wrong answer (asked for approximate_count; it gives extreme_of_a_sample).
- `count_summer_maxima_by_bin`, clause `histogram_of_summer_maxima`: wrong answer (asked for count_per_bin; it gives extreme_of_a_sample).
- `despeckle_a_basin_mosaic`, clause `stitch_despeckled_patches`: wrong answer (asked for weighted_blend; it gives extreme_of_a_sample).
- `estimate_heat_return_period`, clause `take_annual_maximum`: admitted. It is in the plan selection chose.
- `estimate_sea_level_trend`, clause `average_sea_level_by_month`: wrong answer (asked for one_value_per_group; it gives extreme_of_a_sample).
- `find_dominant_tides`, clause `combine_harmonic_pairs`: wrong answer (asked for one_value_per_group; it gives extreme_of_a_sample).
- `find_heatwave_events`, clause `summarise_heatwave`: wrong answer (asked for records_with_attributes; it gives extreme_of_a_sample).
- `group_detections_into_sources`, clause `locate_sources`: wrong answer (asked for mean_of_a_sample; it gives extreme_of_a_sample).
- `mean_of_a_forty_year_sst_archive`, clause `mean_of_the_sst_archive`: wrong answer (asked for mean_of_a_sample; it gives extreme_of_a_sample).
- `rank_facilities_by_unreported_methane`, clause `average_detected_rate`: wrong answer (asked for mean_of_a_sample; it gives extreme_of_a_sample).
- `rolling_maximum_temperature`, clause `rolling_seven_day_max`: wrong answer (asked for one_value_per_row; it gives extreme_of_a_sample).
- `smooth_buoy_temperature`, clause `running_mean_31_days`: wrong answer (asked for one_value_per_row; it gives extreme_of_a_sample).
- `track_ocean_eddies`, clause `summarise_eddy`: wrong answer (asked for records_with_attributes; it gives extreme_of_a_sample).

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`temporal_block_maxima`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/extraction/block_maxima.py#L153) in `packages/pyrox-xtreme/src/pyrox_xtreme/extraction/block_maxima.py`

How the code differs from this entry:
It is the grouping and the maximum in one call: the blocks are a resampling frequency or a number of steps, not a key handed in.

## Other notations

```tex
m = \max_i x_i
```

```numpy
values.max()
```

```sql
SELECT max(value) FROM sample
```
