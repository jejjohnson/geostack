# stitch_patches

Taught in: orchestration (chapter 6).

Lives: in memory, distributed.

Verb: `aggregate`, a kind of `accumulation`.
Rung: algorithm.
Layer: general.

Put processed patches back into one array, blending them where they overlap.

## What the name hides

The weights in the overlap: a hard cut gives seams, a plain average gives stripes at the edge of each margin, and a taper needs margins wide enough to fade in.
The blend means something only if both patches gave nearly the same answer there.

## In maths

```text
y_i = Σ_p w_p(i) y_p(i) / Σ_p w_p(i)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `patches` | (patch, {patch_cell}) | `{value}` |
| output | `field` | (cell) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `weighted_blend` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4*P` | illustrative |
| memory | `2*P` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `average_basin_column_over_a_decade`, clause `average_decade_xch4`: wrong answer (asked for mean_of_a_sample; it gives weighted_blend).
- `clean_a_basin_flood_mask`, clause `stitch_mask_patches`: admitted. It is in the plan selection chose.
- `count_scenes_across_missions`, clause `count_distinct_scenes`: wrong answer (asked for approximate_count; it gives weighted_blend).
- `count_sources_seen`, clause `count_distinct_sources`: wrong answer (asked for approximate_count; it gives weighted_blend).
- `count_summer_maxima_by_bin`, clause `histogram_of_summer_maxima`: wrong answer (asked for count_per_bin; it gives weighted_blend).
- `despeckle_a_basin_mosaic`, clause `stitch_despeckled_patches`: admitted. It is in the plan selection chose.
- `estimate_heat_return_period`, clause `take_annual_maximum`: wrong answer (asked for extreme_of_a_sample; it gives weighted_blend).
- `estimate_sea_level_trend`, clause `average_sea_level_by_month`: wrong answer (asked for one_value_per_group; it gives weighted_blend).
- `find_dominant_tides`, clause `combine_harmonic_pairs`: wrong answer (asked for one_value_per_group; it gives weighted_blend).
- `find_heatwave_events`, clause `summarise_heatwave`: wrong answer (asked for records_with_attributes; it gives weighted_blend).
- `group_detections_into_sources`, clause `locate_sources`: wrong answer (asked for mean_of_a_sample; it gives weighted_blend).
- `mean_of_a_forty_year_sst_archive`, clause `mean_of_the_sst_archive`: wrong answer (asked for mean_of_a_sample; it gives weighted_blend).
- `rank_facilities_by_unreported_methane`, clause `average_detected_rate`: wrong answer (asked for mean_of_a_sample; it gives weighted_blend).
- `rolling_maximum_temperature`, clause `rolling_seven_day_max`: wrong answer (asked for one_value_per_row; it gives weighted_blend).
- `smooth_buoy_temperature`, clause `running_mean_31_days`: wrong answer (asked for one_value_per_row; it gives weighted_blend).
- `track_ocean_eddies`, clause `summarise_eddy`: wrong answer (asked for records_with_attributes; it gives weighted_blend).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`Stitch`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/geom/_src/operators.py#L1244) in `packages/geotoolz-ops/src/geoops/geom/_src/operators.py`

## Other notations

```tex
y_i = \frac{\sum_p w_p(i) y_p(i)}{\sum_p w_p(i)}
```

```numpy
total[window] += weight * patch
norm[window] += weight
```
