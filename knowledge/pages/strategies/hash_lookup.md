# hash_lookup

Also called: hash join, dictionary lookup.

Taught in: data structures (chapter 12), databases (chapter 11).

Lives: in memory, at rest.

Verb: `matching`.
Rung: primitive.
Layer: general.

Find the record stored under a key by computing where it must be; done for every row of one table against another, it is a join on equal keys.

## What the name hides

That equal keys must hash equally: two floats that print the same, or two strings that differ in case, are different keys.
That the order of what comes back means nothing.
And that the constant time is an average, which a poor hash destroys.
As a join it matches on equality only, a missing key matches nothing, and the table that is hashed must fit in memory.

## In maths

```text
slot(k) = h(k) mod m
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `keys` | ({element}) | `1` |
| input | `queries` | ({query}) | `1` |
| output | `partner` | ({query}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `exact_key_match` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*n + 2*m` | illustrative |
| memory | `3*n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `align_2022_with_2003`, clause `align_two_heatwaves`: wrong answer (asked for least_total_difference; it gives exact_key_match).
- `argo_floats_near_crossovers`, clause `floats_within_radius_of_crossovers`: wrong answer (asked for within_radius; it gives exact_key_match).
- `attach_wind_to_detections`, clause `attach_wind_steps`: wrong answer (asked for latest_at_or_before; it gives exact_key_match).
- `drought_at_each_heatwave_onset`, clause `drought_in_force_at_onset`: wrong answer (asked for latest_at_or_before; it gives exact_key_match).
- `find_facilities_near_soundings`, clause `find_facilities_within_radius`: wrong answer (asked for within_radius; it gives exact_key_match).
- `find_maintenance_at_detection`, clause `find_maintenance_covering_detections`: wrong answer (asked for overlaps_the_query; it gives exact_key_match).
- `find_scenes_over_site`, clause `keep_scenes_over_site`: wrong answer (asked for boxes_overlap; it gives exact_key_match).
- `follow_flooded_areas`, clause `link_flooded_areas`: wrong answer (asked for same_label_for_the_same_feature; it gives exact_key_match).
- `gauge_hours_for_altimeter_passes`, clause `gauge_hour_at_each_pass`: wrong answer (asked for latest_at_or_before; it gives exact_key_match).
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: wrong answer (asked for one_partner_or_none; it gives exact_key_match).
- `reuse_pipeline_results`, clause `reuse_stored_results`: wrong answer (asked for same_inputs_same_result; it gives exact_key_match).
- `track_ocean_eddies`, clause `link_eddies_in_time`: wrong answer (asked for same_label_for_the_same_feature; it gives exact_key_match).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: hash, join, merge.
Pipekit's Merge is a union of mappings, not a join.

## Other notations

```tex
i = h(k) \bmod m
A \bowtie B = \{ (a, b) : a.k = b.k \}
```

```python
partner = [table.get(query) for query in queries]  # table: a dict from key to row
```

```sql
SELECT * FROM a JOIN b USING (key)
```

```pandas
a.merge(b, on='key', how='inner')
```
