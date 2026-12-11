# pruned_scan

Also called: zone map scan, min-max pruning, row-group skipping.

Lives: at rest.

Verb: `select`, a kind of `filtering`.
Rung: algorithm.
Layer: general.

A name for two steps on a table kept in pieces with no index: skip every piece whose stored smallest and largest key lie outside the range, then test each row of the pieces that are left.

## What the name hides

That it is only as good as the order the table was written in.
If the rows were written in order of the key, a narrow range meets a few pieces; if not, every piece spans the whole range of keys and all of them are read, with no warning.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`range_pruning`](range_pruning.md) | `select` | Read only the pieces of a stored dataset (chunks, files or partitions) whose recorded extent can hold what was asked for. |

## In maths

```text
P = {p : [min_p, max_p] ∩ [a, b] ≠ ∅};  S = {i ∈ rows(P) : a ≤ key_i ≤ b}
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `key` | ({element}) | `{value}` |
| input | `piece_min` | ({piece}) | `{value}` |
| input | `piece_max` | ({piece}) | `{value}` |
| output | `rows` | ({hit}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `key_in_range` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*P + 2*K` | illustrative |
| memory | `K` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `audit_sample_of_scenes`, clause `sample_scenes_for_audit`: wrong answer (asked for uniform_sample; it gives key_in_range).
- `choose_scenes_to_label`, clause `pick_scenes_to_label`: wrong answer (asked for most_informative_within_budget; it gives key_in_range).
- `clean_a_basin_flood_mask`, clause `open_each_mask_patch`: wrong answer (asked for pieces_that_hold_the_shape; it gives key_in_range).
- `deduplicate_delivered_detections`, clause `keep_latest_version`: wrong answer (asked for one_row_per_key; it gives key_in_range).
- `estimate_heat_return_period`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives key_in_range).
- `find_heatwave_events`, clause `keep_persistent_heat`: wrong answer (asked for all_that_pass; it gives key_in_range).
- `find_new_offered_scenes`, clause `check_offers_against_archive`: wrong answer (asked for no_false_negatives; it gives key_in_range).
- `find_scenes_over_site`, clause `keep_scenes_in_month`: admitted. It is in the plan selection chose.
- `group_detections_into_sources`, clause `flag_new_sources`: wrong answer (asked for none_within_radius; it gives key_in_range).
- `invert_basin_emissions`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives key_in_range).
- `latest_granule_of_each_scene`, clause `keep_latest_granule`: wrong answer (asked for one_row_per_key; it gives key_in_range).
- `map_methane_column`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives key_in_range).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives key_in_range).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives key_in_range).
- `scenes_far_from_labelled_sites`, clause `keep_scenes_away_from_labels`: wrong answer (asked for none_within_radius; it gives key_in_range).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for "prun", "row_group", "filters=", "pushdown" and "partition". geocatalog writes a catalogue in Hive partitions by year, month and day so that a reader can prune, and passes filters to its sources; nothing in the stack reads a table by its pieces' bounds.

## Other notations

```tex
P = \{ p : [a, b] \cap [\min_p, \max_p] \ne \emptyset \}
```

```python
rows = pq.read_table(path, filters=[("time", ">=", first), ("time", "<=", last)])
```

```sql
SELECT * FROM read_parquet('scenes/*.parquet') WHERE time BETWEEN $first AND $last
```
