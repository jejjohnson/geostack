# region_summary

Also called: region properties, zonal statistics.

Verb: `aggregate`, a kind of `accumulation`.
Rung: primitive.
Layer: general.

A few numbers that describe one group of elements, such as where it starts, how many it holds and its largest value.

## What the name hides

Which numbers, and their units: a count of elements is not an area or a duration until it is multiplied by a cell area or a time step.

## In maths

```text
t₀ = min_i t_i;  n_t = max_i t_i − t₀ + 1;  n_c = |{c_i}|;  a_max = max_i a_i,  over the members i = (t_i, c_i)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({member}) | `{value}` |
| output | `first_step` | scalar | `1` |
| output | `steps` | scalar | `1` |
| output | `extent` | scalar | `1` |
| output | `peak` | scalar | `{value}` |

Settings: `along` = `time`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `records_with_attributes` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `average_basin_column_over_a_decade`, clause `average_decade_xch4`: wrong answer (asked for mean_of_a_sample; it gives records_with_attributes).
- `clean_a_basin_flood_mask`, clause `stitch_mask_patches`: wrong answer (asked for weighted_blend; it gives records_with_attributes).
- `count_scenes_across_missions`, clause `count_distinct_scenes`: wrong answer (asked for approximate_count; it gives records_with_attributes).
- `count_sources_seen`, clause `count_distinct_sources`: wrong answer (asked for approximate_count; it gives records_with_attributes).
- `count_summer_maxima_by_bin`, clause `histogram_of_summer_maxima`: wrong answer (asked for count_per_bin; it gives records_with_attributes).
- `despeckle_a_basin_mosaic`, clause `stitch_despeckled_patches`: wrong answer (asked for weighted_blend; it gives records_with_attributes).
- `estimate_heat_return_period`, clause `take_annual_maximum`: wrong answer (asked for extreme_of_a_sample; it gives records_with_attributes).
- `estimate_sea_level_trend`, clause `average_sea_level_by_month`: wrong answer (asked for one_value_per_group; it gives records_with_attributes).
- `find_dominant_tides`, clause `combine_harmonic_pairs`: wrong answer (asked for one_value_per_group; it gives records_with_attributes).
- `find_heatwave_events`, clause `summarise_heatwave`: admitted. It is in the plan selection chose.
- `group_detections_into_sources`, clause `locate_sources`: wrong answer (asked for mean_of_a_sample; it gives records_with_attributes).
- `mean_of_a_forty_year_sst_archive`, clause `mean_of_the_sst_archive`: wrong answer (asked for mean_of_a_sample; it gives records_with_attributes).
- `rank_facilities_by_unreported_methane`, clause `average_detected_rate`: wrong answer (asked for mean_of_a_sample; it gives records_with_attributes).
- `rolling_maximum_temperature`, clause `rolling_seven_day_max`: wrong answer (asked for one_value_per_row; it gives records_with_attributes).
- `smooth_buoy_temperature`, clause `running_mean_31_days`: wrong answer (asked for one_value_per_row; it gives records_with_attributes).
- `track_ocean_eddies`, clause `summarise_eddy`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`RegionProps`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/measure/_src/operators.py#L87) in `packages/geotoolz-ops/src/geoops/measure/_src/operators.py`

How the code differs from this entry:
It summarises the regions of a two-dimensional label map, in pixel units unless asked to scale.
It has no time dim, so it gives no start or duration.

## Other notations

```tex
t_0 = \min_i t_i
n_t = \max_i t_i - t_0 + 1
n_c = \vert \{ c_i \} \vert
a_\text{max} = \max_i a_i
```

```scipy
ndimage.labeled_comprehension(values, labels, index, np.max, float, np.nan)
```

## Principles it rests on

- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.
