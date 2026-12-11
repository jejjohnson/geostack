# flag_predicate

Verb: `select`, a kind of `filtering`.
Rung: primitive.
Layer: general.

Keep the elements whose quality flag passes.

## What the name hides

That a flag means what the product's documentation says, which changes between versions, and that keeping only the good values biases what is left when bad values are more frequent in some conditions, over water or at high angles.

## In maths

```text
S = {i : flag_i = 0}
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | (obs) | `{value}` |
| input | `flags` | (obs) | `1` |
| output | `values` | (obs) | `{value}` |

Settings: `good` = `0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `all_that_pass` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `M` | illustrative |
| memory | `M` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `audit_sample_of_scenes`, clause `sample_scenes_for_audit`: wrong answer (asked for uniform_sample; it gives all_that_pass).
- `choose_scenes_to_label`, clause `pick_scenes_to_label`: wrong answer (asked for most_informative_within_budget; it gives all_that_pass).
- `clean_a_basin_flood_mask`, clause `open_each_mask_patch`: wrong answer (asked for pieces_that_hold_the_shape; it gives all_that_pass).
- `deduplicate_delivered_detections`, clause `keep_latest_version`: wrong answer (asked for one_row_per_key; it gives all_that_pass).
- `estimate_heat_return_period`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives all_that_pass).
- `find_heatwave_events`, clause `keep_persistent_heat`: unbound (no binding from the clause's nouns to its contract).
- `find_new_offered_scenes`, clause `check_offers_against_archive`: wrong answer (asked for no_false_negatives; it gives all_that_pass).
- `find_scenes_over_site`, clause `keep_scenes_in_month`: wrong answer (asked for key_in_range; it gives all_that_pass).
- `group_detections_into_sources`, clause `flag_new_sources`: wrong answer (asked for none_within_radius; it gives all_that_pass).
- `invert_basin_emissions`, clause `select_valid_soundings`: admitted. It is in the plan selection chose.
- `latest_granule_of_each_scene`, clause `keep_latest_granule`: wrong answer (asked for one_row_per_key; it gives all_that_pass).
- `map_methane_column`, clause `select_valid_soundings`: admitted. It is in the plan selection chose.
- `map_sea_surface_height`, clause `select_valid_tracks`: admitted. It is in the plan selection chose.
- `map_sea_surface_height`, clause `select_valid_tracks`: admitted. It is in the plan selection chose.
- `scenes_far_from_labelled_sites`, clause `keep_scenes_away_from_labels`: wrong answer (asked for none_within_radius; it gives all_that_pass).

## In GeoStack

Searched for and not found.
Searched: geotoolz at the commit above. geoops.qa decodes quality bands of images (clouds, shadow, saturation) and geoops marks invalid pixels; neither filters along-track points by a flag.

## Other notations

```tex
S = \{ i : f_i = 0 \}
```

```numpy
values[flags == 0]
```

```sql
SELECT value FROM track WHERE flag = 0
```
