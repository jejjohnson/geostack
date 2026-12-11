# exact_distinct_count

Also called: hash set count, count distinct.

Verb: `aggregate`, a kind of `accumulation`.
Rung: primitive.
Layer: general.

Put every value in a hash set and count the set.

## What the name hides

Memory that grows with the number of distinct values, which is what a sketch avoids.
Spread over workers by a hash of the value, each holds and counts its share; the shuffle that sends each value to its worker is not costed.

## In maths

```text
|{ v_i : i = 1, …, n }|
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({element}) | `1` |
| output | `distinct` | scalar | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `cardinality` | `approximate_count` | none |
| `cardinality` | `exact_count` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `3*n` | illustrative |
| memory | `2.43*n` | measured, `numpy` notation, in `geobench/costs/second_batch.json` |
| accuracy | `0.0` | derived: it counts the distinct values themselves |

## Where it is used

- `average_basin_column_over_a_decade`, clause `average_decade_xch4`: wrong answer (asked for mean_of_a_sample; it gives approximate_count, exact_count).
- `clean_a_basin_flood_mask`, clause `stitch_mask_patches`: wrong answer (asked for weighted_blend; it gives approximate_count, exact_count).
- `count_scenes_across_missions`, clause `count_distinct_scenes`: infeasible (declared memory 972.0 GB is over the platform). On `cluster_32_nodes` it is in the plan selection chose.
- `count_sources_seen`, clause `count_distinct_sources`: infeasible (declared memory 388.8 GB is over the platform). On `cluster_32_nodes` it is in the plan selection chose.
- `count_summer_maxima_by_bin`, clause `histogram_of_summer_maxima`: wrong answer (asked for count_per_bin; it gives approximate_count, exact_count).
- `despeckle_a_basin_mosaic`, clause `stitch_despeckled_patches`: wrong answer (asked for weighted_blend; it gives approximate_count, exact_count).
- `estimate_heat_return_period`, clause `take_annual_maximum`: wrong answer (asked for extreme_of_a_sample; it gives approximate_count, exact_count).
- `estimate_sea_level_trend`, clause `average_sea_level_by_month`: wrong answer (asked for one_value_per_group; it gives approximate_count, exact_count).
- `find_dominant_tides`, clause `combine_harmonic_pairs`: wrong answer (asked for one_value_per_group; it gives approximate_count, exact_count).
- `find_heatwave_events`, clause `summarise_heatwave`: wrong answer (asked for records_with_attributes; it gives approximate_count, exact_count).
- `group_detections_into_sources`, clause `locate_sources`: wrong answer (asked for mean_of_a_sample; it gives approximate_count, exact_count).
- `mean_of_a_forty_year_sst_archive`, clause `mean_of_the_sst_archive`: wrong answer (asked for mean_of_a_sample; it gives approximate_count, exact_count).
- `rank_facilities_by_unreported_methane`, clause `average_detected_rate`: wrong answer (asked for mean_of_a_sample; it gives approximate_count, exact_count).
- `rolling_maximum_temperature`, clause `rolling_seven_day_max`: wrong answer (asked for one_value_per_row; it gives approximate_count, exact_count).
- `smooth_buoy_temperature`, clause `running_mean_31_days`: wrong answer (asked for one_value_per_row; it gives approximate_count, exact_count).
- `track_ocean_eddies`, clause `summarise_eddy`: wrong answer (asked for records_with_attributes; it gives approximate_count, exact_count).

## In GeoStack

Searched for and not found.
Searched: The source of the libraries under references/, for "distinct", "nunique" and "unique("; the hits count unique time steps of one archive, and nothing counts distinct keys as a method.

## Other notations

```tex
\vert \{ v_i \} \vert
```

```numpy
distinct = len(np.unique(values))
```
