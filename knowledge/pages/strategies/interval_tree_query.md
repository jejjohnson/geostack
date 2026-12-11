# interval_tree_query

Taught in: data structures (chapter 13).

Lives: in memory.

Verb: `matching`.
Rung: algorithm.
Layer: general.

Find every stored interval that overlaps a given one, without checking them all.

## What the name hides

Whether the ends are included, which decides if two intervals that only touch overlap.
And that the saving comes from the answer being small: a query that overlaps most intervals costs as much as a scan.

## In maths

```text
{ i : a_i ≤ q_hi and b_i ≥ q_lo }
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `start` | ({element}) | `{time}` |
| input | `end` | ({element}) | `{time}` |
| input | `queries` | ({query}) | `{time}` |
| output | `overlapping` | ({query}, {element}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `overlaps_the_query` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n + 20*m` | illustrative |
| memory | `3*n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `align_2022_with_2003`, clause `align_two_heatwaves`: wrong answer (asked for least_total_difference; it gives overlaps_the_query).
- `argo_floats_near_crossovers`, clause `floats_within_radius_of_crossovers`: wrong answer (asked for within_radius; it gives overlaps_the_query).
- `attach_wind_to_detections`, clause `attach_wind_steps`: wrong answer (asked for latest_at_or_before; it gives overlaps_the_query).
- `drought_at_each_heatwave_onset`, clause `drought_in_force_at_onset`: wrong answer (asked for latest_at_or_before; it gives overlaps_the_query).
- `find_facilities_near_soundings`, clause `find_facilities_within_radius`: wrong answer (asked for within_radius; it gives overlaps_the_query).
- `find_maintenance_at_detection`, clause `find_maintenance_covering_detections`: admitted. It is in the plan selection chose.
- `find_scenes_over_site`, clause `keep_scenes_over_site`: wrong answer (asked for boxes_overlap; it gives overlaps_the_query).
- `follow_flooded_areas`, clause `link_flooded_areas`: wrong answer (asked for same_label_for_the_same_feature; it gives overlaps_the_query).
- `gauge_hours_for_altimeter_passes`, clause `gauge_hour_at_each_pass`: wrong answer (asked for latest_at_or_before; it gives overlaps_the_query).
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: wrong answer (asked for one_partner_or_none; it gives overlaps_the_query).
- `reuse_pipeline_results`, clause `reuse_stored_results`: wrong answer (asked for same_inputs_same_result; it gives overlaps_the_query).
- `track_ocean_eddies`, clause `link_eddies_in_time`: wrong answer (asked for same_label_for_the_same_feature; it gives overlaps_the_query).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: interval, overlaps.

## Other notations

```tex
\{ i : a_i \le q_\text{hi} \text{ and } b_i \ge q_\text{lo} \}
```

```pandas
pd.IntervalIndex.from_arrays(start, end, closed='both').overlaps(pd.Interval(lo, hi, closed='both'))
```
