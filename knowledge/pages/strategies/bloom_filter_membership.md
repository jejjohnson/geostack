# bloom_filter_membership

Taught in: data structures (chapter 12).

Lives: in memory.

Verb: `filtering`.
Rung: algorithm.
Layer: general.

Test whether a value may be in a set, using a few bits per stored value: it can say yes wrongly, and never no wrongly.

## What the name hides

The rate of wrong yeses, fixed by the bits per value and worse once the set grows past the size it was planned for.
That nothing can be removed.
And that it answers membership only: the value is not stored.

## In maths

```text
p ≈ (1 − e^(−k n / m))^k, for n values, m bits and k hashes
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `queries` | ({query}) | `1` |
| output | `maybe_present` | ({query}) | `1` |

Settings: `bits_per_value` = `10`, `hashes` = `7`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `boolean` | `no_false_negatives` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `7*m` | illustrative |
| memory | `10*n/64` | derived: ten bits per stored key, 10 n bits, counted in 8-byte numbers |
| accuracy | `0.0082` | cited: Bloom (1970), Space/time trade-offs in hash coding with allowable errors, CACM 13(7), 422–426, and Broder and Mitzenmacher (2004), Network applications of Bloom filters: a survey, Internet Mathematics 1(4), 485–509: with ten bits per key and the best number of hashes, k = 7, the false-positive rate is (1 − e^(−k/10))^k = 0.0082 |

## Where it is used

- `audit_sample_of_scenes`, clause `sample_scenes_for_audit`: wrong answer (asked for uniform_sample; it gives no_false_negatives).
- `choose_scenes_to_label`, clause `pick_scenes_to_label`: wrong answer (asked for most_informative_within_budget; it gives no_false_negatives).
- `clean_a_basin_flood_mask`, clause `open_each_mask_patch`: wrong answer (asked for pieces_that_hold_the_shape; it gives no_false_negatives).
- `deduplicate_delivered_detections`, clause `keep_latest_version`: wrong answer (asked for one_row_per_key; it gives no_false_negatives).
- `estimate_heat_return_period`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives no_false_negatives).
- `find_heatwave_events`, clause `keep_persistent_heat`: wrong answer (asked for all_that_pass; it gives no_false_negatives).
- `find_new_offered_scenes`, clause `check_offers_against_archive`: admitted. It is in the plan selection chose.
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
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: bloom.

## Other notations

```tex
p \approx (1 - e^{-k n / m})^k
```

```python
maybe_present = all(bits[h(value) % size] for h in hashes)
```

## Sources

- Bloom (1970), Commun. ACM 13, 422–426
