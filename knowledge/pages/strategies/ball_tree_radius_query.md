# ball_tree_radius_query

Also called: tree radius query, KD-tree ball query.

Verb: `matching`.
Rung: algorithm.
Layer: general.

Build a tree that splits the stored points into nested regions, then for each query visit only the regions that reach within the radius.

## What the name hides

A tree built once for many queries: for a few queries a scan is cheaper.
The depth adapts to how the points crowd, which is why it does not care whether they are evenly spread, and a ball on a sphere needs a metric on the sphere, not on degrees.

## In maths

```text
N(q) = { i : ‖x_i − q‖ ≤ r },  visiting a node only if its region lies within r of q
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `points` | ({stored}, coord) | `{length}` |
| input | `queries` | ({query}, coord) | `{length}` |
| output | `neighbours` | ({query}, {candidate}) | `1` |

Settings: `radius_m` = `5000.0`, `leaf_size` = `40`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `within_radius` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n + 60*m` | illustrative |
| memory | `3*n` | illustrative |
| accuracy | `0.0` | derived: the tree skips only balls that lie wholly outside the radius; every point in a ball it opens is tested in full, so the answer is the one an exhaustive search gives |

## Where it is used

- `align_2022_with_2003`, clause `align_two_heatwaves`: wrong answer (asked for least_total_difference; it gives within_radius).
- `argo_floats_near_crossovers`, clause `floats_within_radius_of_crossovers`: admitted. A feasible plan uses it, but a faster one was chosen.
- `attach_wind_to_detections`, clause `attach_wind_steps`: wrong answer (asked for latest_at_or_before; it gives within_radius).
- `drought_at_each_heatwave_onset`, clause `drought_in_force_at_onset`: wrong answer (asked for latest_at_or_before; it gives within_radius).
- `find_facilities_near_soundings`, clause `find_facilities_within_radius`: admitted. It is in the plan selection chose.
- `find_maintenance_at_detection`, clause `find_maintenance_covering_detections`: wrong answer (asked for overlaps_the_query; it gives within_radius).
- `find_scenes_over_site`, clause `keep_scenes_over_site`: wrong answer (asked for boxes_overlap; it gives within_radius).
- `follow_flooded_areas`, clause `link_flooded_areas`: wrong answer (asked for same_label_for_the_same_feature; it gives within_radius).
- `gauge_hours_for_altimeter_passes`, clause `gauge_hour_at_each_pass`: wrong answer (asked for latest_at_or_before; it gives within_radius).
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: wrong answer (asked for one_partner_or_none; it gives within_radius).
- `reuse_pipeline_results`, clause `reuse_stored_results`: wrong answer (asked for same_inputs_same_result; it gives within_radius).
- `track_ocean_eddies`, clause `link_eddies_in_time`: wrong answer (asked for same_label_for_the_same_feature; it gives within_radius).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`_build_tree`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/interpolate/_src/spatial.py#L17) in `packages/xrtoolz-ops/src/xrops/interpolate/_src/spatial.py`

How the code differs from this entry:
A private helper that builds scikit-learn's ball tree (haversine) or KD-tree for nearest-neighbour interpolation; no radius query is offered as a function of its own.

## Other notations

```tex
N(q) = \{ i : \Vert \vect{x}_i - \vect{q} \Vert_2 \le r \}
```

```sklearn
neighbours = BallTree(points).query_radius(queries, r=radius)
```
