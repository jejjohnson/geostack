# sort_merge_join

Taught in: databases (chapter 11).

Lives: at rest.

Verb: `matching`.
Rung: algorithm.
Layer: general.

Pair the rows of two tables that share a key, by sorting both on the key and walking down them together.

## What the name hides

That it pays when the inputs are already sorted or the result must be; otherwise the two sorts are the cost.
Unlike a hash join it also serves ranges, which is how as-of and interval joins are built.

## In maths

```text
A ⋈ B = { (a, b) : a.k = b.k }, read off two sorted lists in one pass
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `left_key` | ({left}) | `1` |
| input | `right_key` | ({right}) | `1` |
| output | `partner` | ({left}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `equal_keys` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*nl + 20*nr` | illustrative |
| memory | `nl + nr` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `align_2022_with_2003`, clause `align_two_heatwaves`: wrong answer (asked for least_total_difference; it gives equal_keys).
- `argo_floats_near_crossovers`, clause `floats_within_radius_of_crossovers`: wrong answer (asked for within_radius; it gives equal_keys).
- `attach_wind_to_detections`, clause `attach_wind_steps`: wrong answer (asked for latest_at_or_before; it gives equal_keys).
- `drought_at_each_heatwave_onset`, clause `drought_in_force_at_onset`: wrong answer (asked for latest_at_or_before; it gives equal_keys).
- `find_facilities_near_soundings`, clause `find_facilities_within_radius`: wrong answer (asked for within_radius; it gives equal_keys).
- `find_maintenance_at_detection`, clause `find_maintenance_covering_detections`: wrong answer (asked for overlaps_the_query; it gives equal_keys).
- `find_scenes_over_site`, clause `keep_scenes_over_site`: wrong answer (asked for boxes_overlap; it gives equal_keys).
- `follow_flooded_areas`, clause `link_flooded_areas`: wrong answer (asked for same_label_for_the_same_feature; it gives equal_keys).
- `gauge_hours_for_altimeter_passes`, clause `gauge_hour_at_each_pass`: wrong answer (asked for latest_at_or_before; it gives equal_keys).
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: wrong answer (asked for one_partner_or_none; it gives equal_keys).
- `reuse_pipeline_results`, clause `reuse_stored_results`: wrong answer (asked for same_inputs_same_result; it gives equal_keys).
- `track_ocean_eddies`, clause `link_eddies_in_time`: wrong answer (asked for same_label_for_the_same_feature; it gives equal_keys).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: merge join, merge_ordered.

## Other notations

```tex
A \bowtie B = \{ (a, b) : a.k = b.k \}
```

```pandas
pd.merge_ordered(a, b, on='key', how='inner')
```

```sql
SELECT * FROM a JOIN b ON a.key = b.key ORDER BY a.key
```
