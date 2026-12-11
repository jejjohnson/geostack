# grid_index_search

Taught in: algorithms (chapter 5).

Lives: in memory.

Verb: `matching`.
Rung: algorithm.
Layer: general.

Find the stored points near each query by looking only in the query's grid cell and the cells around it.

## What the name hides

The cell size: too small and most cells are empty, too large and each cell is a full scan.
Points crowded into a few cells bring the full scan back there.

## In maths

```text
candidates(q) = the points in the cells within r of cell(q)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `points` | ({stored}, coord) | `{length}` |
| input | `queries` | ({query}, coord) | `{length}` |
| output | `neighbours` | ({query}, {candidate}) | `1` |

Settings: `cell_size` = `1000.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `within_radius` | `evenly_spread` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*n + 30*m` | illustrative |
| memory | `2*n` | illustrative |
| accuracy | `0.0` | derived: the grid only narrows the candidates; every candidate's distance is computed in full, so the answer is the one an exhaustive search gives |

## Where it is used

- `align_2022_with_2003`, clause `align_two_heatwaves`: wrong answer (asked for least_total_difference; it gives within_radius).
- `argo_floats_near_crossovers`, clause `floats_within_radius_of_crossovers`: admitted. It is in the plan selection chose.
- `attach_wind_to_detections`, clause `attach_wind_steps`: wrong answer (asked for latest_at_or_before; it gives within_radius).
- `drought_at_each_heatwave_onset`, clause `drought_in_force_at_onset`: wrong answer (asked for latest_at_or_before; it gives within_radius).
- `find_facilities_near_soundings`, clause `find_facilities_within_radius`: wrong answer (needs evenly_spread = True; declared False).
- `find_maintenance_at_detection`, clause `find_maintenance_covering_detections`: wrong answer (asked for overlaps_the_query; it gives within_radius).
- `find_scenes_over_site`, clause `keep_scenes_over_site`: wrong answer (asked for boxes_overlap; it gives within_radius).
- `follow_flooded_areas`, clause `link_flooded_areas`: wrong answer (asked for same_label_for_the_same_feature; it gives within_radius).
- `gauge_hours_for_altimeter_passes`, clause `gauge_hour_at_each_pass`: wrong answer (asked for latest_at_or_before; it gives within_radius).
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: wrong answer (asked for one_partner_or_none; it gives within_radius).
- `reuse_pipeline_results`, clause `reuse_stored_results`: wrong answer (asked for same_inputs_same_result; it gives within_radius).
- `track_ocean_eddies`, clause `link_eddies_in_time`: wrong answer (asked for same_label_for_the_same_feature; it gives within_radius).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: grid index, cell list, bucket, spatial hash.

## Other notations

```tex
\op{candidates}(\vect{q}) = \bigcup_{c : d(c, \op{cell}(\vect{q})) \le r} \op{points}(c)
```

```numpy
cell = np.floor(points / cell_size).astype(np.int64)
```
