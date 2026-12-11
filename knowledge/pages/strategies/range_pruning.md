# range_pruning

Also called: chunked read, partition pruning, predicate pushdown.

Taught in: data structures (chapter 19), databases (chapter 16), geo apps (chapter 2).

Lives: at rest.

Verb: `select`, a kind of `filtering`.
Rung: primitive.
Layer: general.

Read only the pieces of a stored dataset (chunks, files or partitions) whose recorded extent can hold what was asked for.

## What the name hides

That the unit of work is the piece and not the value: one value costs a whole piece, fetched and decompressed.
That the pieces were laid out when the data was written, for some other reader's pattern.
And that a filter on anything but the layout's own columns, or on a function of them, reads everything with no warning.

## In maths

```text
read { p : extent(p) ∩ R ≠ ∅ }, for the requested region or range R
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `piece_min` | ({piece}) | `{value}` |
| input | `piece_max` | ({piece}) | `{value}` |
| output | `read` | ({hit}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `may_hold_a_match` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `C*B` | illustrative |
| memory | `C*B` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

A step of [`pruned_scan`](pruned_scan.md).

- `audit_sample_of_scenes`, clause `sample_scenes_for_audit`: wrong answer (asked for uniform_sample; it gives may_hold_a_match).
- `choose_scenes_to_label`, clause `pick_scenes_to_label`: wrong answer (asked for most_informative_within_budget; it gives may_hold_a_match).
- `clean_a_basin_flood_mask`, clause `open_each_mask_patch`: wrong answer (asked for pieces_that_hold_the_shape; it gives may_hold_a_match).
- `deduplicate_delivered_detections`, clause `keep_latest_version`: wrong answer (asked for one_row_per_key; it gives may_hold_a_match).
- `estimate_heat_return_period`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives may_hold_a_match).
- `find_heatwave_events`, clause `keep_persistent_heat`: wrong answer (asked for all_that_pass; it gives may_hold_a_match).
- `find_new_offered_scenes`, clause `check_offers_against_archive`: wrong answer (asked for no_false_negatives; it gives may_hold_a_match).
- `find_scenes_over_site`, clause `keep_scenes_in_month`: wrong answer (asked for key_in_range; it gives may_hold_a_match).
- `group_detections_into_sources`, clause `flag_new_sources`: wrong answer (asked for none_within_radius; it gives may_hold_a_match).
- `invert_basin_emissions`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives may_hold_a_match).
- `latest_granule_of_each_scene`, clause `keep_latest_granule`: wrong answer (asked for one_row_per_key; it gives may_hold_a_match).
- `map_methane_column`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives may_hold_a_match).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives may_hold_a_match).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives may_hold_a_match).
- `scenes_far_from_labelled_sites`, clause `keep_scenes_away_from_labels`: wrong answer (asked for none_within_radius; it gives may_hold_a_match).

## In GeoStack

**spaceml-org/georeader** (GeoStack), read.
- [`read_from_bounds`](https://github.com/spaceml-org/georeader/blob/6065dd4311f63cefce7a7a712cca0b3f0f65e89b/georeader/read.py#L667) in `georeader/read.py`

How the code differs from this entry:
It reads the window of a raster that a bounding box covers. georeader is spaceml-org's library, which GeoStack pins and does not own.

## Other notations

```tex
\{ p : \text{extent}(p) \cap R \ne \emptyset \}
```

```xarray
region = xr.open_zarr(store)[name].sel(time=slice(start, stop)).load()
```

```sql
SELECT * FROM read_parquet('obs/*/*.parquet', hive_partitioning = true) WHERE year = 2024
```
