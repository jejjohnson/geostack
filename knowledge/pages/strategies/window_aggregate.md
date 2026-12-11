# window_aggregate

Taught in: databases (chapter 13).

Lives: in memory, at rest.

Verb: `aggregate`, a kind of `accumulation`.
Rung: primitive.
Layer: general.

For each row, reduce the rows near it in some order, and keep every row.

## What the name hides

The frame: which rows count as near, by number of rows or by distance in the key, and whether the current row is among them.
Where the series has gaps, a frame of seven rows is not seven days.

## In maths

```text
y_i = ⊕_{j ∈ W(i)} x_j, for the frame W(i) around row i
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({element}) | `{value}` |
| output | `reduced` | ({element}) | `{value}` |

Settings: `frame` = `7 days`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `one_value_per_row` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `13.1*n + 0.126*(n*w)` | measured, `numpy` notation, in `geobench/costs/first_batch.json` |
| memory | `2.01*n` | measured, `numpy` notation, in `geobench/costs/first_batch.json` |
| accuracy | `0.0` | derived: no error of method: each mean is a sum of w values and a division, exact but for rounding of order w u (Higham (2002), Accuracy and Stability of Numerical Algorithms, 2nd ed., ch. 4), which the claim leaves out |

## Where it is used

- `average_basin_column_over_a_decade`, clause `average_decade_xch4`: wrong answer (asked for mean_of_a_sample; it gives one_value_per_row).
- `clean_a_basin_flood_mask`, clause `stitch_mask_patches`: wrong answer (asked for weighted_blend; it gives one_value_per_row).
- `count_scenes_across_missions`, clause `count_distinct_scenes`: wrong answer (asked for approximate_count; it gives one_value_per_row).
- `count_sources_seen`, clause `count_distinct_sources`: wrong answer (asked for approximate_count; it gives one_value_per_row).
- `count_summer_maxima_by_bin`, clause `histogram_of_summer_maxima`: wrong answer (asked for count_per_bin; it gives one_value_per_row).
- `despeckle_a_basin_mosaic`, clause `stitch_despeckled_patches`: wrong answer (asked for weighted_blend; it gives one_value_per_row).
- `estimate_heat_return_period`, clause `take_annual_maximum`: wrong answer (asked for extreme_of_a_sample; it gives one_value_per_row).
- `estimate_sea_level_trend`, clause `average_sea_level_by_month`: wrong answer (asked for one_value_per_group; it gives one_value_per_row).
- `find_dominant_tides`, clause `combine_harmonic_pairs`: wrong answer (asked for one_value_per_group; it gives one_value_per_row).
- `find_heatwave_events`, clause `summarise_heatwave`: wrong answer (asked for records_with_attributes; it gives one_value_per_row).
- `group_detections_into_sources`, clause `locate_sources`: wrong answer (asked for mean_of_a_sample; it gives one_value_per_row).
- `mean_of_a_forty_year_sst_archive`, clause `mean_of_the_sst_archive`: wrong answer (asked for mean_of_a_sample; it gives one_value_per_row).
- `rank_facilities_by_unreported_methane`, clause `average_detected_rate`: wrong answer (asked for mean_of_a_sample; it gives one_value_per_row).
- `rolling_maximum_temperature`, clause `rolling_seven_day_max`: admitted. It is in the plan selection chose.
- `smooth_buoy_temperature`, clause `running_mean_31_days`: admitted. A feasible plan uses it, but a faster one was chosen.
- `track_ocean_eddies`, clause `summarise_eddy`: wrong answer (asked for records_with_attributes; it gives one_value_per_row).

## In GeoStack

**jejjohnson/pipekit** (Core), read.
- [`window`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-array/src/pipekit_array/named/_window.py#L34) in `packages/pipekit-array/src/pipekit_array/named/_window.py`

How the code differs from this entry:
It builds the windows as a new last dim; the reduction over that dim is a second step.
Windows are counted in elements, not in key distance.

## Other notations

```numpy
reduced = np.lib.stride_tricks.sliding_window_view(values, width).mean(axis=-1)
```

```tex
y_i = \bigoplus_{j \in W(i)} x_j
```

```pandas
series.rolling('7D').mean()
```

```sql
SELECT avg(value) OVER (PARTITION BY site ORDER BY t RANGE BETWEEN INTERVAL '6 days' PRECEDING AND CURRENT ROW) FROM series
```
