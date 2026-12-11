# binary_search

Taught in: algorithms (chapter 4).

Lives: in memory.

Verb: `matching`.
Rung: primitive.
Layer: general.

Find where a value belongs in a sorted list by halving the range that can hold it.

## What the name hides

That the list is sorted and stays sorted: on unsorted input it returns a position and no error.
And which end of a run of equal values it lands on.

## In maths

```text
i(q) = min{ i : a_i ≥ q }
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `sorted_values` | ({element}) | `{value}` |
| input | `queries` | ({query}) | `{value}` |
| output | `position` | ({query}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `insertion_position` | none |
| `assignment` | `latest_at_or_before` | `sorted_input` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `5.25*(m*log2(n))` | measured, `numpy` notation, in `geobench/costs/first_batch.json` |
| memory | `1.01*(n + m)` | measured, `numpy` notation, in `geobench/costs/first_batch.json` |
| accuracy | `0.0` | derived: it only compares keys, and returns the exact position of each query in the sorted keys |

## Where it is used

- `align_2022_with_2003`, clause `align_two_heatwaves`: wrong answer (asked for least_total_difference; it gives insertion_position, latest_at_or_before).
- `argo_floats_near_crossovers`, clause `floats_within_radius_of_crossovers`: wrong answer (asked for within_radius; it gives insertion_position, latest_at_or_before).
- `attach_wind_to_detections`, clause `attach_wind_steps`: undetermined (needs sorted_input, which the sentence does not declare).
- `drought_at_each_heatwave_onset`, clause `drought_in_force_at_onset`: undetermined (needs sorted_input, which the sentence does not declare).
- `find_facilities_near_soundings`, clause `find_facilities_within_radius`: wrong answer (asked for within_radius; it gives insertion_position, latest_at_or_before).
- `find_maintenance_at_detection`, clause `find_maintenance_covering_detections`: wrong answer (asked for overlaps_the_query; it gives insertion_position, latest_at_or_before).
- `find_scenes_over_site`, clause `keep_scenes_over_site`: wrong answer (asked for boxes_overlap; it gives insertion_position, latest_at_or_before).
- `follow_flooded_areas`, clause `link_flooded_areas`: wrong answer (asked for same_label_for_the_same_feature; it gives insertion_position, latest_at_or_before).
- `gauge_hours_for_altimeter_passes`, clause `gauge_hour_at_each_pass`: admitted. It is in the plan selection chose.
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: wrong answer (asked for one_partner_or_none; it gives insertion_position, latest_at_or_before).
- `reuse_pipeline_results`, clause `reuse_stored_results`: wrong answer (asked for same_inputs_same_result; it gives insertion_position, latest_at_or_before).
- `track_ocean_eddies`, clause `link_eddies_in_time`: wrong answer (asked for same_label_for_the_same_feature; it gives insertion_position, latest_at_or_before).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: searchsorted, bisect, binary search.
Searchsorted is called inline in 33 files and is nobody's function.

## Other notations

```tex
i(q) = \min \{ i : a_i \ge q \}
```

```numpy
np.searchsorted(sorted_values, queries, side='left')
```
