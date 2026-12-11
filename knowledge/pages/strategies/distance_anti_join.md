# distance_anti_join

Also called: anti-join within a radius.

Verb: `select`, a kind of `filtering`.
Rung: primitive.
Layer: general.

Keep the points of one set that have no point of a second set within a radius.

## What the name hides

The radius, which has to cover how far apart two records of the same thing can be placed, and so the coarsest placing error of the instruments; too small and a known source looks new, too large and a new source near a known one is missed.

## In maths

```text
keep i when min_j ‖x_i − y_j‖ > ρ
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `left` | ({left}, coord) | `{length}` |
| input | `right` | ({right}, coord) | `{length}` |
| output | `kept` | ({left}) | `1` |

Settings: `radius_m` = `500.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `none_within_radius` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n + 20*m` | illustrative |
| memory | `n + m` | illustrative |
| accuracy | `0.0` | illustrative |
| latency | `1` | illustrative |

## Where it is used

- `audit_sample_of_scenes`, clause `sample_scenes_for_audit`: wrong answer (asked for uniform_sample; it gives none_within_radius).
- `choose_scenes_to_label`, clause `pick_scenes_to_label`: wrong answer (asked for most_informative_within_budget; it gives none_within_radius).
- `clean_a_basin_flood_mask`, clause `open_each_mask_patch`: wrong answer (asked for pieces_that_hold_the_shape; it gives none_within_radius).
- `deduplicate_delivered_detections`, clause `keep_latest_version`: wrong answer (asked for one_row_per_key; it gives none_within_radius).
- `estimate_heat_return_period`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives none_within_radius).
- `find_heatwave_events`, clause `keep_persistent_heat`: wrong answer (asked for all_that_pass; it gives none_within_radius).
- `find_new_offered_scenes`, clause `check_offers_against_archive`: wrong answer (asked for no_false_negatives; it gives none_within_radius).
- `find_scenes_over_site`, clause `keep_scenes_in_month`: wrong answer (asked for key_in_range; it gives none_within_radius).
- `group_detections_into_sources`, clause `flag_new_sources`: admitted. It is in the plan selection chose.
- `invert_basin_emissions`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives none_within_radius).
- `latest_granule_of_each_scene`, clause `keep_latest_granule`: wrong answer (asked for one_row_per_key; it gives none_within_radius).
- `map_methane_column`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives none_within_radius).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives none_within_radius).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives none_within_radius).
- `scenes_far_from_labelled_sites`, clause `keep_scenes_away_from_labels`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: The source of the libraries under references/, for "sjoin", "anti", "within_distance" and "radius".
The attribution code pairs plumes with their nearest facility; nothing keeps the points with no partner within a radius.

## Other notations

```tex
\min_j \Vert \vect{x}_i - \vect{y}_j \Vert_2 > \rho
```

```scipy
distance, _ = cKDTree(right).query(left)
kept = distance > radius
```

## Principles it rests on

- `localisation_error`: Each instrument places a signal with its own error, so detections of one source by different instruments scatter by the coarsest of those errors.
