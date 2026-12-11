# deduplicate_by_key

Taught in: databases (chapter 19).

Lives: in memory, at rest.

Verb: `select`, a kind of `filtering`.
Rung: primitive.
Layer: general.

Keep one row for each key and drop the repeats.

## What the name hides

Which one is kept, the first, the last or the best by some column.
Rows equal on the key can differ elsewhere, so dropping is a decision about which to believe.
Keys that differ by rounding or spelling are not repeats to it.

## In maths

```text
for each key g, keep argmax_{i : k_i = g} t_i
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `key` | ({element}) | `1` |
| input | `updated` | ({element}) | `{time}` |
| output | `kept` | ({group}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `one_row_per_key` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n` | illustrative |
| memory | `2*n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `audit_sample_of_scenes`, clause `sample_scenes_for_audit`: wrong answer (asked for uniform_sample; it gives one_row_per_key).
- `choose_scenes_to_label`, clause `pick_scenes_to_label`: wrong answer (asked for most_informative_within_budget; it gives one_row_per_key).
- `clean_a_basin_flood_mask`, clause `open_each_mask_patch`: wrong answer (asked for pieces_that_hold_the_shape; it gives one_row_per_key).
- `deduplicate_delivered_detections`, clause `keep_latest_version`: admitted. It is in the plan selection chose.
- `estimate_heat_return_period`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives one_row_per_key).
- `find_heatwave_events`, clause `keep_persistent_heat`: wrong answer (asked for all_that_pass; it gives one_row_per_key).
- `find_new_offered_scenes`, clause `check_offers_against_archive`: wrong answer (asked for no_false_negatives; it gives one_row_per_key).
- `find_scenes_over_site`, clause `keep_scenes_in_month`: wrong answer (asked for key_in_range; it gives one_row_per_key).
- `group_detections_into_sources`, clause `flag_new_sources`: wrong answer (asked for none_within_radius; it gives one_row_per_key).
- `invert_basin_emissions`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives one_row_per_key).
- `latest_granule_of_each_scene`, clause `keep_latest_granule`: admitted. It is in the plan selection chose.
- `map_methane_column`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives one_row_per_key).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives one_row_per_key).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives one_row_per_key).
- `scenes_far_from_labelled_sites`, clause `keep_scenes_away_from_labels`: wrong answer (asked for none_within_radius; it gives one_row_per_key).

## In GeoStack

**jejjohnson/pipekit** (Core), read.
- [`Unique`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/operators/_seq.py#L357) in `packages/pipekit-ops/src/pipekit_ops/operators/_seq.py`

How the code differs from this entry:
It keeps the first occurrence of each key, in the order given; choosing the latest means sorting first.

## Other notations

```tex
i(g) = \mathrm{argmax}_{i : k_i = g} t_i
```

```sql
SELECT DISTINCT ON (key) * FROM t ORDER BY key, updated DESC
```

```pandas
t.sort_values('updated').drop_duplicates('key', keep='last')
```
