# containment_join

Also called: point in polygon, spatial join.

Taught in: databases (chapter 12), algorithms (chapter 8).

Verb: `matching`.
Rung: primitive.
Layer: general.

Pair each point with the outline it falls inside, or with none.

## What the name hides

That a point on an edge, or inside two outlines that overlap, has no single partner, and that the points and the outlines must be in the same coordinate reference system.

## In maths

```text
j(i) = the j with a_i ∈ B_j, or none
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `left` | ({left}, coord) | `{length}` |
| input | `right` | ({right}) | `{length}` |
| output | `partner` | ({left}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `one_partner_or_none` | `footprints_available` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `50*nl` | illustrative |
| memory | `2*nr` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `align_2022_with_2003`, clause `align_two_heatwaves`: wrong answer (asked for least_total_difference; it gives one_partner_or_none).
- `argo_floats_near_crossovers`, clause `floats_within_radius_of_crossovers`: wrong answer (asked for within_radius; it gives one_partner_or_none).
- `attach_wind_to_detections`, clause `attach_wind_steps`: wrong answer (asked for latest_at_or_before; it gives one_partner_or_none).
- `drought_at_each_heatwave_onset`, clause `drought_in_force_at_onset`: wrong answer (asked for latest_at_or_before; it gives one_partner_or_none).
- `find_facilities_near_soundings`, clause `find_facilities_within_radius`: wrong answer (asked for within_radius; it gives one_partner_or_none).
- `find_maintenance_at_detection`, clause `find_maintenance_covering_detections`: wrong answer (asked for overlaps_the_query; it gives one_partner_or_none).
- `find_scenes_over_site`, clause `keep_scenes_over_site`: wrong answer (asked for boxes_overlap; it gives one_partner_or_none).
- `follow_flooded_areas`, clause `link_flooded_areas`: wrong answer (asked for same_label_for_the_same_feature; it gives one_partner_or_none).
- `gauge_hours_for_altimeter_passes`, clause `gauge_hour_at_each_pass`: wrong answer (asked for latest_at_or_before; it gives one_partner_or_none).
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: wrong answer (needs footprints_available = True; declared False).
- `reuse_pipeline_results`, clause `reuse_stored_results`: wrong answer (asked for same_inputs_same_result; it gives one_partner_or_none).
- `track_ocean_eddies`, clause `link_eddies_in_time`: wrong answer (asked for same_label_for_the_same_feature; it gives one_partner_or_none).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes of the stack (docs/api/capabilities*.md) for "attribut", "match", "join", "contains" and "within". georeader reads the raster inside a polygon (read_from_polygon); nothing pairs points with the outlines that hold them.

## Other notations

```tex
j(i) = \text{the } j \text{ with } \vect{a}_i \in B_j, \text{ or none}
```

```sql
SELECT a.id, b.id FROM a LEFT JOIN b ON ST_Contains(b.geom, a.geom)
```
