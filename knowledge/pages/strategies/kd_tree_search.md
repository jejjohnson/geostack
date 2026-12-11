# kd_tree_search

Taught in: algorithms (chapter 5).

Lives: in memory.

Verb: `matching`.
Rung: algorithm.
Layer: general.

Find the stored points nearest to each query by descending a tree that halves space along one coordinate at a time.

## What the name hides

That it is fast only in a few dimensions; past about ten, nearly every branch has to be opened.
That distance is straight-line in the coordinates given, so longitude and latitude need projecting first.
And the build, which is paid once and again whenever the points change.

## In maths

```text
j(q) = argmin_j ‖q − p_j‖
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `points` | ({stored}, coord) | `{length}` |
| input | `queries` | ({query}, coord) | `{length}` |
| output | `nearest` | ({query}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `nearest_stored_point` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n + 40*m` | illustrative |
| memory | `3*n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `align_2022_with_2003`, clause `align_two_heatwaves`: wrong answer (asked for least_total_difference; it gives nearest_stored_point).
- `argo_floats_near_crossovers`, clause `floats_within_radius_of_crossovers`: wrong answer (asked for within_radius; it gives nearest_stored_point).
- `attach_wind_to_detections`, clause `attach_wind_steps`: wrong answer (asked for latest_at_or_before; it gives nearest_stored_point).
- `drought_at_each_heatwave_onset`, clause `drought_in_force_at_onset`: wrong answer (asked for latest_at_or_before; it gives nearest_stored_point).
- `find_facilities_near_soundings`, clause `find_facilities_within_radius`: wrong answer (asked for within_radius; it gives nearest_stored_point).
- `find_maintenance_at_detection`, clause `find_maintenance_covering_detections`: wrong answer (asked for overlaps_the_query; it gives nearest_stored_point).
- `find_scenes_over_site`, clause `keep_scenes_over_site`: wrong answer (asked for boxes_overlap; it gives nearest_stored_point).
- `follow_flooded_areas`, clause `link_flooded_areas`: wrong answer (asked for same_label_for_the_same_feature; it gives nearest_stored_point).
- `gauge_hours_for_altimeter_passes`, clause `gauge_hour_at_each_pass`: wrong answer (asked for latest_at_or_before; it gives nearest_stored_point).
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: wrong answer (asked for one_partner_or_none; it gives nearest_stored_point).
- `reuse_pipeline_results`, clause `reuse_stored_results`: wrong answer (asked for same_inputs_same_result; it gives nearest_stored_point).
- `track_ocean_eddies`, clause `link_eddies_in_time`: wrong answer (asked for same_label_for_the_same_feature; it gives nearest_stored_point).

## In GeoStack

**jejjohnson/kernellib** (GeoML), read.
- [`nearest_neighbors`](https://github.com/jejjohnson/kernellib/blob/85f1b946087606a6d2e0dafd5dffb2d8d623ccc9/src/kernellib/_graph/_neighbors.py#L62) in `src/kernellib/_graph/_neighbors.py`
- [`KNNGraph`](https://github.com/jejjohnson/kernellib/blob/85f1b946087606a6d2e0dafd5dffb2d8d623ccc9/src/kernellib/_graph/_neighbors.py#L41) in `src/kernellib/_graph/_neighbors.py`

How the code differs from this entry:
The default backend compares all pairs in blocks; the tree search is scikit-learn's, behind an option.
It finds neighbours among the stored points themselves and takes no separate queries.

## Other notations

```tex
j(\vect{q}) = \mathrm{argmin}_j \Vert \vect{q} - \vect{p}_j \Vert_2
```

```scipy
distance, nearest = spatial.cKDTree(points).query(queries, k=1)
```
