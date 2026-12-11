# exact_membership

Also called: hash set membership.

Verb: `filtering`.
Rung: primitive.
Layer: general.

Put every stored key in a hash set, and answer each query exactly.

## What the name hides

Memory for every stored key, which is what a Bloom filter trades for a few false positives.
Spread over workers by a hash of the key, each holds its share and answers the queries that hash to it; sending them there is not costed.

## In maths

```text
present(q) = [q ∈ K]
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `queries` | ({query}) | `1` |
| output | `maybe_present` | ({query}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `boolean` | `no_false_negatives` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*n + 2*m` | illustrative |
| memory | `11*n + 6.15*m` | measured, `python` notation, in `geobench/costs/second_batch.json` |
| accuracy | `0.0` | derived: it looks each value up in a set of the stored values themselves |

## Where it is used

- `audit_sample_of_scenes`, clause `sample_scenes_for_audit`: wrong answer (asked for uniform_sample; it gives no_false_negatives).
- `choose_scenes_to_label`, clause `pick_scenes_to_label`: wrong answer (asked for most_informative_within_budget; it gives no_false_negatives).
- `clean_a_basin_flood_mask`, clause `open_each_mask_patch`: wrong answer (asked for pieces_that_hold_the_shape; it gives no_false_negatives).
- `deduplicate_delivered_detections`, clause `keep_latest_version`: wrong answer (asked for one_row_per_key; it gives no_false_negatives).
- `estimate_heat_return_period`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives no_false_negatives).
- `find_heatwave_events`, clause `keep_persistent_heat`: wrong answer (asked for all_that_pass; it gives no_false_negatives).
- `find_new_offered_scenes`, clause `check_offers_against_archive`: infeasible (declared memory 176.2 GB is over the platform).
- `find_scenes_over_site`, clause `keep_scenes_in_month`: wrong answer (asked for key_in_range; it gives no_false_negatives).
- `group_detections_into_sources`, clause `flag_new_sources`: wrong answer (asked for none_within_radius; it gives no_false_negatives).
- `invert_basin_emissions`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives no_false_negatives).
- `latest_granule_of_each_scene`, clause `keep_latest_granule`: wrong answer (asked for one_row_per_key; it gives no_false_negatives).
- `map_methane_column`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives no_false_negatives).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives no_false_negatives).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives no_false_negatives).
- `scenes_far_from_labelled_sites`, clause `keep_scenes_away_from_labels`: wrong answer (asked for none_within_radius; it gives no_false_negatives).

## In GeoStack

Searched for and not found.
Searched: The source of the libraries under references/, for "membership", "in_archive" and "seen"; the catalogue's ingest checks items one by one against its store, and offers no set to query.

## Other notations

```tex
\mathrm{present}(q) = [q \in K]
```

```python
stored = set(keys)
maybe_present = [query in stored for query in queries]
```
