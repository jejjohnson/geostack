# runs_declustering

Also called: declustering, runs method.

Taught in: maths (chapter 15).

Verb: `select`, a kind of `filtering`.
Rung: primitive.
Layer: general.

From each run of marked steps, keep the one with the largest value.

## What the name hides

How long a gap has to be before the next marked step starts a new run.
One unmarked step here; a longer gap joins neighbouring runs and leaves fewer, more independent peaks.

## In maths

```text
for each run R of consecutive marked steps: keep t* = argmax_{t ∈ R} x_t
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `marked` | ({step}) | `1` |
| input | `values` | ({step}) | `{value}` |
| input | `positions` | ({step}) | `{position}` |
| output | `peaks` | ({kept}) | `{value}` |
| output | `positions` | ({kept}) | `{position}` |

Settings: `separation` = `1`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `one_per_cluster` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `3*n` | illustrative |
| memory | `2*n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `audit_sample_of_scenes`, clause `sample_scenes_for_audit`: wrong answer (asked for uniform_sample; it gives one_per_cluster).
- `choose_scenes_to_label`, clause `pick_scenes_to_label`: wrong answer (asked for most_informative_within_budget; it gives one_per_cluster).
- `clean_a_basin_flood_mask`, clause `open_each_mask_patch`: wrong answer (asked for pieces_that_hold_the_shape; it gives one_per_cluster).
- `deduplicate_delivered_detections`, clause `keep_latest_version`: wrong answer (asked for one_row_per_key; it gives one_per_cluster).
- `estimate_heat_return_period`, clause `keep_cluster_peaks`: admitted. A feasible plan uses it, but a faster one was chosen.
- `find_heatwave_events`, clause `keep_persistent_heat`: wrong answer (asked for all_that_pass; it gives one_per_cluster).
- `find_new_offered_scenes`, clause `check_offers_against_archive`: wrong answer (asked for no_false_negatives; it gives one_per_cluster).
- `find_scenes_over_site`, clause `keep_scenes_in_month`: wrong answer (asked for key_in_range; it gives one_per_cluster).
- `group_detections_into_sources`, clause `flag_new_sources`: wrong answer (asked for none_within_radius; it gives one_per_cluster).
- `invert_basin_emissions`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives one_per_cluster).
- `latest_granule_of_each_scene`, clause `keep_latest_granule`: wrong answer (asked for one_row_per_key; it gives one_per_cluster).
- `map_methane_column`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives one_per_cluster).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives one_per_cluster).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives one_per_cluster).
- `scenes_far_from_labelled_sites`, clause `keep_scenes_away_from_labels`: wrong answer (asked for none_within_radius; it gives one_per_cluster).

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`decluster_runs`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/extraction/decluster.py#L17) in `packages/pyrox-xtreme/src/pyrox_xtreme/extraction/decluster.py`

How the code differs from this entry:
It returns an array as long as the input with the peak of each run at the run's last step and no value elsewhere, not the peaks alone; the peak may be a mean, a sum or a minimum.

## Other notations

```tex
t^\star_R = \op{argmax}_{t \in R} x_t, \text{ for each run } R
```

```numpy
peaks = [values[run].max() for run in runs_of(marked)]
```

## Principles it rests on

- `independence_of_extremes`: Extreme values come in runs, so the values above a threshold are not independent until one is kept from each run.
