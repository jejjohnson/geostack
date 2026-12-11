# count_distinct_sketch

Also called: HyperLogLog.

Taught in: algorithms (chapter 23).

Lives: in memory, distributed.

Verb: `aggregate`, a kind of `accumulation`.
Rung: algorithm.
Layer: general.

Estimate how many different values a stream holds, in a few kilobytes, from the longest run of leading zeros seen among their hashes.

## What the name hides

That the count is an estimate, good to a few percent set by the memory given.
That two sketches can be merged, which is why it is used.
And that it counts distinct values only: it cannot say which, or how often each came.

## In maths

```text
n̂ = α_m m² / Σ_j 2^(−M_j), with M_j the longest run seen in register j of m
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({element}) | `1` |
| output | `distinct` | scalar | `1` |

Settings: `registers` = `4096`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `cardinality` | `approximate_count` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `5*n` | illustrative |
| memory | `4096` | derived: the m = 4096 registers, each counted as one number; a register needs six bits, so this is an upper bound |
| accuracy | `0.0163` | cited: Flajolet, Fusy, Gandouet and Meunier (2007), HyperLogLog: the analysis of a near-optimal cardinality estimation algorithm, AofA 2007: a standard error of 1.04 / √m, 0.0163 with the m = 4096 registers this claim assumes |

## Where it is used

- `average_basin_column_over_a_decade`, clause `average_decade_xch4`: wrong answer (asked for mean_of_a_sample; it gives approximate_count).
- `clean_a_basin_flood_mask`, clause `stitch_mask_patches`: wrong answer (asked for weighted_blend; it gives approximate_count).
- `count_scenes_across_missions`, clause `count_distinct_scenes`: admitted. It is in the plan selection chose. On `cluster_32_nodes` it is not in the plan selection chose.
- `count_sources_seen`, clause `count_distinct_sources`: admitted. It is in the plan selection chose. On `cluster_32_nodes` it is not in the plan selection chose.
- `count_summer_maxima_by_bin`, clause `histogram_of_summer_maxima`: wrong answer (asked for count_per_bin; it gives approximate_count).
- `despeckle_a_basin_mosaic`, clause `stitch_despeckled_patches`: wrong answer (asked for weighted_blend; it gives approximate_count).
- `estimate_heat_return_period`, clause `take_annual_maximum`: wrong answer (asked for extreme_of_a_sample; it gives approximate_count).
- `estimate_sea_level_trend`, clause `average_sea_level_by_month`: wrong answer (asked for one_value_per_group; it gives approximate_count).
- `find_dominant_tides`, clause `combine_harmonic_pairs`: wrong answer (asked for one_value_per_group; it gives approximate_count).
- `find_heatwave_events`, clause `summarise_heatwave`: wrong answer (asked for records_with_attributes; it gives approximate_count).
- `group_detections_into_sources`, clause `locate_sources`: wrong answer (asked for mean_of_a_sample; it gives approximate_count).
- `mean_of_a_forty_year_sst_archive`, clause `mean_of_the_sst_archive`: wrong answer (asked for mean_of_a_sample; it gives approximate_count).
- `rank_facilities_by_unreported_methane`, clause `average_detected_rate`: wrong answer (asked for mean_of_a_sample; it gives approximate_count).
- `rolling_maximum_temperature`, clause `rolling_seven_day_max`: wrong answer (asked for one_value_per_row; it gives approximate_count).
- `smooth_buoy_temperature`, clause `running_mean_31_days`: wrong answer (asked for one_value_per_row; it gives approximate_count).
- `track_ocean_eddies`, clause `summarise_eddy`: wrong answer (asked for records_with_attributes; it gives approximate_count).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`ApproxCardinality`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-patcher/src/geopatcher/_src/spatial/aggregation.py#L1524) in `packages/geotoolz-patcher/src/geopatcher/_src/spatial/aggregation.py`

How the code differs from this entry:
An aggregation over patches that returns one count for the whole field.

## Other notations

```tex
\hat{n} = \alpha_m m^2 \left( \sum_{j=1}^{m} 2^{-M_j} \right)^{-1}
```

```sql
SELECT approx_count_distinct(id) FROM events
```

## Sources

- Flajolet et al. (2007), Proc. AofA, 137–156
