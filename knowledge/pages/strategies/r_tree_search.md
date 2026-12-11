# r_tree_search

Taught in: databases (chapter 12).

Lives: in memory, at rest.

Verb: `matching`.
Rung: algorithm.
Layer: general.

Find the stored shapes whose bounding boxes meet a query box, by descending a tree of nested boxes.

## What the name hides

That it returns candidates by box, and the exact test on the shapes comes after; a long diagonal shape has a box that matches nearly everything.
Boxes in longitude and latitude break at the antimeridian and at the poles.

## In maths

```text
{ i : box_i ∩ box_q ≠ ∅ }
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `boxes` | ({stored}, bound) | `{length}` |
| input | `query` | (bound) | `{length}` |
| output | `candidates` | ({hit}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `boxes_overlap` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n + 40*m` | illustrative |
| memory | `3*n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `align_2022_with_2003`, clause `align_two_heatwaves`: wrong answer (asked for least_total_difference; it gives boxes_overlap).
- `argo_floats_near_crossovers`, clause `floats_within_radius_of_crossovers`: wrong answer (asked for within_radius; it gives boxes_overlap).
- `attach_wind_to_detections`, clause `attach_wind_steps`: wrong answer (asked for latest_at_or_before; it gives boxes_overlap).
- `drought_at_each_heatwave_onset`, clause `drought_in_force_at_onset`: wrong answer (asked for latest_at_or_before; it gives boxes_overlap).
- `find_facilities_near_soundings`, clause `find_facilities_within_radius`: wrong answer (asked for within_radius; it gives boxes_overlap).
- `find_maintenance_at_detection`, clause `find_maintenance_covering_detections`: wrong answer (asked for overlaps_the_query; it gives boxes_overlap).
- `find_scenes_over_site`, clause `keep_scenes_over_site`: admitted. It is in the plan selection chose.
- `follow_flooded_areas`, clause `link_flooded_areas`: wrong answer (asked for same_label_for_the_same_feature; it gives boxes_overlap).
- `gauge_hours_for_altimeter_passes`, clause `gauge_hour_at_each_pass`: wrong answer (asked for latest_at_or_before; it gives boxes_overlap).
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: wrong answer (asked for one_partner_or_none; it gives boxes_overlap).
- `reuse_pipeline_results`, clause `reuse_stored_results`: wrong answer (asked for same_inputs_same_result; it gives boxes_overlap).
- `track_ocean_eddies`, clause `link_eddies_in_time`: wrong answer (asked for same_label_for_the_same_feature; it gives boxes_overlap).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: r-tree, strtree, sindex, spatial index.
An STRtree is built inline in geocatalog's matchup.

## Other notations

```tex
\{ i : \text{box}_i \cap \text{box}_q \ne \emptyset \}
```

```shapely
candidates = shapely.STRtree(geometries).query(box)
```

```sql
SELECT id FROM shapes WHERE geom && ST_MakeEnvelope(:xmin, :ymin, :xmax, :ymax, 4326)
```
