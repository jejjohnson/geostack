# running_window_by_prefix_sums

Also called: running mean by cumulative sums.

Verb: `aggregate`, a kind of `accumulation`.
Rung: algorithm.
Layer: general.

A reduction over a sliding window from one pass: take the running total once, and each window's value is the difference of two totals.

## What the name hides

That the reduction has an inverse: a sum minus a sum is a sum, a maximum minus a maximum is nothing.
With floats, a long running total loses digits, so a window far from the start carries the rounding of everything before it.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`prefix_sum`](prefix_sum.md) | `aggregate` | The running total of a sequence: each output is the sum of everything up to it. |

## In maths

```text
S_i = Σ_{j ≤ i} x_j,  W_i = S_i − S_{i−w}
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({element}) | `{value}` |
| output | `reduced` | ({element}) | `{value}` |

Settings: `frame` = `31 days`, `reduction` = `mean`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `one_value_per_row` | `invertible_reduction` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `3.42*n` | measured, `numpy` notation, in `geobench/costs/first_batch.json` |
| memory | `3*n` | measured, `numpy` notation, in `geobench/costs/first_batch.json` |
| accuracy | `data_dependent` | data dependent |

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
- `rolling_maximum_temperature`, clause `rolling_seven_day_max`: wrong answer (needs invertible_reduction = True; declared False).
- `smooth_buoy_temperature`, clause `running_mean_31_days`: admitted. It is in the plan selection chose.
- `track_ocean_eddies`, clause `summarise_eddy`: wrong answer (asked for records_with_attributes; it gives one_value_per_row).

## In GeoStack

Searched for and not found.
Searched: xrtoolz and geotoolz, for "cumsum", "rolling" and "window"; cumulative sums appear only inside Otsu's threshold and a histogram normalisation, and rolling windows are left to xarray.

## Other notations

```tex
W_i = S_i - S_{i-w}, S_i = \sum_{j \le i} x_j
```

```numpy
total = np.concatenate([[0.0], np.cumsum(values)])
reduced = (total[w:] - total[:-w]) / w
```
