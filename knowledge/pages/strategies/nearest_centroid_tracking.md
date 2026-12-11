# nearest_centroid_tracking

Also called: centroid linking.

Verb: `track`, a kind of `matching`.
Rung: algorithm.
Layer: general.

Give a feature on one frame the label of the nearest feature on the frame before, within a search radius, and a new label otherwise.

## What the name hides

The search radius, which must be larger than how far a feature moves between frames and smaller than the distance between neighbours; between the two there may be no room.
Features of different size and sign are matched only if a rule says they cannot be.

## In maths

```text
label_t(k) = label_{t−1}(argmin_j ‖c_t(k) − c_{t−1}(j)‖) if that distance < ρ, else a new label
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `labels` | (time, {element}) | `1` |
| output | `tracks` | (time, {element}) | `1` |

Settings: `search_radius_km` = `150.0`, `same_sign_only` = `True`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `same_label_for_the_same_feature` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `10*T*N` | illustrative |
| memory | `3*N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `align_2022_with_2003`, clause `align_two_heatwaves`: wrong answer (asked for least_total_difference; it gives same_label_for_the_same_feature).
- `argo_floats_near_crossovers`, clause `floats_within_radius_of_crossovers`: wrong answer (asked for within_radius; it gives same_label_for_the_same_feature).
- `attach_wind_to_detections`, clause `attach_wind_steps`: wrong answer (asked for latest_at_or_before; it gives same_label_for_the_same_feature).
- `drought_at_each_heatwave_onset`, clause `drought_in_force_at_onset`: wrong answer (asked for latest_at_or_before; it gives same_label_for_the_same_feature).
- `find_facilities_near_soundings`, clause `find_facilities_within_radius`: wrong answer (asked for within_radius; it gives same_label_for_the_same_feature).
- `find_maintenance_at_detection`, clause `find_maintenance_covering_detections`: wrong answer (asked for overlaps_the_query; it gives same_label_for_the_same_feature).
- `find_scenes_over_site`, clause `keep_scenes_over_site`: wrong answer (asked for boxes_overlap; it gives same_label_for_the_same_feature).
- `follow_flooded_areas`, clause `link_flooded_areas`: admitted. It is in the plan selection chose.
- `gauge_hours_for_altimeter_passes`, clause `gauge_hour_at_each_pass`: wrong answer (asked for latest_at_or_before; it gives same_label_for_the_same_feature).
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: wrong answer (asked for one_partner_or_none; it gives same_label_for_the_same_feature).
- `reuse_pipeline_results`, clause `reuse_stored_results`: wrong answer (asked for same_inputs_same_result; it gives same_label_for_the_same_feature).
- `track_ocean_eddies`, clause `link_eddies_in_time`: admitted. A feasible plan uses it, but a faster one was chosen.

## In GeoStack

Searched for and not found.
Searched: The same search as for overlap tracking, plus "centroid"; nothing links features between frames.

## Other notations

```tex
\ell_t(k) = \ell_{t-1}(\op{argmin}_j \Vert \vect{c}_t(k) - \vect{c}_{t-1}(j) \Vert_2)
```

```scipy
distance, nearest = cKDTree(previous_centroids).query(centroids, distance_upper_bound=radius)
```

## Principles it rests on

- `identity_through_time`: A feature seen at two times is the same feature only if it moved less than the distance to its neighbours, so the time between frames sets what can be tracked.
