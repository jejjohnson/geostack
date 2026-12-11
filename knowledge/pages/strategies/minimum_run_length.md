# minimum_run_length

Also called: persistence filter, spell filter.

Verb: `select`, a kind of `filtering`.
Rung: primitive.
Layer: general.

Keep the marked steps of a sequence that sit in a run of at least L marked steps in a row.

## What the name hides

Whether a short gap ends a run.
Here one unmarked step does; many event definitions join two runs that a gap of a day or two separates.

## In maths

```text
b'_t = b_t ∧ [the run of consecutive marked steps that holds t has length ≥ L]
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `marked` | ({step}) | `1` |
| output | `marked` | ({step}) | `1` |

Settings: `min_length` = `3`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `all_that_pass` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `3*n` | illustrative |
| memory | `2*n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `audit_sample_of_scenes`, clause `sample_scenes_for_audit`: wrong answer (asked for uniform_sample; it gives all_that_pass).
- `choose_scenes_to_label`, clause `pick_scenes_to_label`: wrong answer (asked for most_informative_within_budget; it gives all_that_pass).
- `clean_a_basin_flood_mask`, clause `open_each_mask_patch`: wrong answer (asked for pieces_that_hold_the_shape; it gives all_that_pass).
- `deduplicate_delivered_detections`, clause `keep_latest_version`: wrong answer (asked for one_row_per_key; it gives all_that_pass).
- `estimate_heat_return_period`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives all_that_pass).
- `find_heatwave_events`, clause `keep_persistent_heat`: admitted. It is in the plan selection chose.
- `find_new_offered_scenes`, clause `check_offers_against_archive`: wrong answer (asked for no_false_negatives; it gives all_that_pass).
- `find_scenes_over_site`, clause `keep_scenes_in_month`: wrong answer (asked for key_in_range; it gives all_that_pass).
- `group_detections_into_sources`, clause `flag_new_sources`: wrong answer (asked for none_within_radius; it gives all_that_pass).
- `invert_basin_emissions`, clause `select_valid_soundings`: unbound (no binding from the clause's nouns to its contract).
- `latest_granule_of_each_scene`, clause `keep_latest_granule`: wrong answer (asked for one_row_per_key; it gives all_that_pass).
- `map_methane_column`, clause `select_valid_soundings`: unbound (no binding from the clause's nouns to its contract).
- `map_sea_surface_height`, clause `select_valid_tracks`: unbound (no binding from the clause's nouns to its contract).
- `map_sea_surface_height`, clause `select_valid_tracks`: unbound (no binding from the clause's nouns to its contract).
- `scenes_far_from_labelled_sites`, clause `keep_scenes_away_from_labels`: wrong answer (asked for none_within_radius; it gives all_that_pass).

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`decluster_runs`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/extraction/decluster.py#L17) in `packages/pyrox-xtreme/src/pyrox_xtreme/extraction/decluster.py`

How the code differs from this entry:
It finds the runs above a threshold and reduces each to one value at its last step.
It has no minimum length; its setting is the gap that separates two runs, which the entry lists under what the name hides.

## Other notations

```tex
b^{\prime}_t = b_t \wedge [\vert R(t) \vert \ge L]
R(t) = \text{the run of marked steps that holds } t
```

```numpy
runs = np.diff(np.flatnonzero(np.diff(np.r_[0, marked, 0])))[::2]
```
