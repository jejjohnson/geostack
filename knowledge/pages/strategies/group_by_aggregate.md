# group_by_aggregate

Also called: roll-up.

Taught in: databases (chapter 1), databases (chapter 9).

Lives: in memory, at rest.

Verb: `aggregate`, a kind of `accumulation`.
Rung: primitive.
Layer: general.

Split rows by a key and reduce each group to one row.

## What the name hides

What happens to missing keys and missing values, which differs between engines and libraries.
And that the number of groups, not the number of rows, decides the memory.
Rolled up a hierarchy, only some measures add: counts and masses do, means and ratios must be rebuilt from their parts, and distinct counts cannot be rolled up at all.

## In maths

```text
y_g = ⊕_{i : k_i = g} x_i, for a reduction ⊕ such as a sum
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `key` | ({element}) | `1` |
| input | `values` | ({element}) | `{value}` |
| output | `reduced` | ({group}) | `{value}` |

Settings: `reduction` = `sum`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `one_value_per_group` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `3*n` | illustrative |
| memory | `2*G` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `average_basin_column_over_a_decade`, clause `average_decade_xch4`: wrong answer (asked for mean_of_a_sample; it gives one_value_per_group).
- `clean_a_basin_flood_mask`, clause `stitch_mask_patches`: wrong answer (asked for weighted_blend; it gives one_value_per_group).
- `count_scenes_across_missions`, clause `count_distinct_scenes`: wrong answer (asked for approximate_count; it gives one_value_per_group).
- `count_sources_seen`, clause `count_distinct_sources`: wrong answer (asked for approximate_count; it gives one_value_per_group).
- `count_summer_maxima_by_bin`, clause `histogram_of_summer_maxima`: wrong answer (asked for count_per_bin; it gives one_value_per_group).
- `despeckle_a_basin_mosaic`, clause `stitch_despeckled_patches`: wrong answer (asked for weighted_blend; it gives one_value_per_group).
- `estimate_heat_return_period`, clause `take_annual_maximum`: wrong answer (asked for extreme_of_a_sample; it gives one_value_per_group).
- `estimate_sea_level_trend`, clause `average_sea_level_by_month`: admitted. It is in the plan selection chose.
- `find_dominant_tides`, clause `combine_harmonic_pairs`: admitted. It is in the plan selection chose.
- `find_heatwave_events`, clause `summarise_heatwave`: wrong answer (asked for records_with_attributes; it gives one_value_per_group).
- `group_detections_into_sources`, clause `locate_sources`: wrong answer (asked for mean_of_a_sample; it gives one_value_per_group).
- `mean_of_a_forty_year_sst_archive`, clause `mean_of_the_sst_archive`: wrong answer (asked for mean_of_a_sample; it gives one_value_per_group).
- `rank_facilities_by_unreported_methane`, clause `average_detected_rate`: wrong answer (asked for mean_of_a_sample; it gives one_value_per_group).
- `rolling_maximum_temperature`, clause `rolling_seven_day_max`: wrong answer (asked for one_value_per_row; it gives one_value_per_group).
- `smooth_buoy_temperature`, clause `running_mean_31_days`: wrong answer (asked for one_value_per_row; it gives one_value_per_group).
- `track_ocean_eddies`, clause `summarise_eddy`: wrong answer (asked for records_with_attributes; it gives one_value_per_group).

## In GeoStack

**jejjohnson/pipekit** (Core), read.
- [`GroupBy`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/operators/_seq.py#L275) in `packages/pipekit-ops/src/pipekit_ops/operators/_seq.py`

How the code differs from this entry:
It groups items by a key and returns the groups; the reduction of each group is a second operator.

## Other notations

```tex
y_g = \bigoplus_{i : k_i = g} x_i
```

```sql
SELECT key, sum(value) FROM t GROUP BY key
```

```pandas
t.groupby('key')['value'].sum()
```

```sql_rollup
SELECT region, basin, sum(volume) FROM stations GROUP BY ROLLUP (region, basin)
```

## Principles it rests on

- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.
