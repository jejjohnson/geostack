# morphological_opening

Taught in: algorithms (chapter 6).

Lives: in memory.

Verb: `select`, a kind of `filtering`.
Rung: algorithm.
Layer: general.

Remove from a mask every piece too small to hold a given shape, by eroding it and then dilating what is left.

## What the name hides

The shape and its size, which decide what counts as noise.
And that it also rounds the corners and cuts the thin bridges of what it keeps.

## In maths

```text
A ∘ B = (A ⊖ B) ⊕ B
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `mask` | (cell) | `1` |
| output | `opened` | (cell) | `1` |

Settings: `shape` = `3x3`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `pieces_that_hold_the_shape` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `18*P` | illustrative |
| memory | `2*P` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `audit_sample_of_scenes`, clause `sample_scenes_for_audit`: wrong answer (asked for uniform_sample; it gives pieces_that_hold_the_shape).
- `choose_scenes_to_label`, clause `pick_scenes_to_label`: wrong answer (asked for most_informative_within_budget; it gives pieces_that_hold_the_shape).
- `clean_a_basin_flood_mask`, clause `open_each_mask_patch`: admitted. It is in the plan selection chose.
- `deduplicate_delivered_detections`, clause `keep_latest_version`: wrong answer (asked for one_row_per_key; it gives pieces_that_hold_the_shape).
- `estimate_heat_return_period`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives pieces_that_hold_the_shape).
- `find_heatwave_events`, clause `keep_persistent_heat`: wrong answer (asked for all_that_pass; it gives pieces_that_hold_the_shape).
- `find_new_offered_scenes`, clause `check_offers_against_archive`: wrong answer (asked for no_false_negatives; it gives pieces_that_hold_the_shape).
- `find_scenes_over_site`, clause `keep_scenes_in_month`: wrong answer (asked for key_in_range; it gives pieces_that_hold_the_shape).
- `group_detections_into_sources`, clause `flag_new_sources`: wrong answer (asked for none_within_radius; it gives pieces_that_hold_the_shape).
- `invert_basin_emissions`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives pieces_that_hold_the_shape).
- `latest_granule_of_each_scene`, clause `keep_latest_granule`: wrong answer (asked for one_row_per_key; it gives pieces_that_hold_the_shape).
- `map_methane_column`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives pieces_that_hold_the_shape).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives pieces_that_hold_the_shape).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives pieces_that_hold_the_shape).
- `scenes_far_from_labelled_sites`, clause `keep_scenes_away_from_labels`: wrong answer (asked for none_within_radius; it gives pieces_that_hold_the_shape).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`OpenMask`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/mask/_src/operators.py#L552) in `packages/geotoolz-ops/src/geoops/mask/_src/operators.py`

How the code differs from this entry:
It is an operator on a GeoArray mask and applies over the trailing spatial axes; the shape is a square of a given size.

## Other notations

```tex
A \circ B = (A \ominus B) \oplus B
```

```scipy
ndimage.binary_opening(mask, structure=np.ones((3, 3)))
```
