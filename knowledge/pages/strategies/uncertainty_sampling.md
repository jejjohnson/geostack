# uncertainty_sampling

Also called: active learning, least confident first.

Verb: `select`, a kind of `filtering`.
Rung: primitive.
Layer: general.

Pick for labelling the samples the current model is least sure about, as many as the labelling budget allows.

## What the name hides

That the model's scores are honest probabilities, so that a score near one half means unsure.
That the samples it picks are the hard ones, so the labelled set no longer says how often anything happens: rates measured on it are wrong.
And that many picks at once may all be near-copies of one hard case.

## In maths

```text
pick the k samples with the smallest |s_i − 1/2|
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `scores` | ({element}) | `1` |
| output | `chosen` | ({element}) | `1` |

Settings: `budget` = `200`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `most_informative_within_budget` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |
| human_effort | `k/25` | illustrative |

## Where it is used

- `audit_sample_of_scenes`, clause `sample_scenes_for_audit`: wrong answer (asked for uniform_sample; it gives most_informative_within_budget).
- `choose_scenes_to_label`, clause `pick_scenes_to_label`: admitted. It is in the plan selection chose.
- `clean_a_basin_flood_mask`, clause `open_each_mask_patch`: wrong answer (asked for pieces_that_hold_the_shape; it gives most_informative_within_budget).
- `deduplicate_delivered_detections`, clause `keep_latest_version`: wrong answer (asked for one_row_per_key; it gives most_informative_within_budget).
- `estimate_heat_return_period`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives most_informative_within_budget).
- `find_heatwave_events`, clause `keep_persistent_heat`: wrong answer (asked for all_that_pass; it gives most_informative_within_budget).
- `find_new_offered_scenes`, clause `check_offers_against_archive`: wrong answer (asked for no_false_negatives; it gives most_informative_within_budget).
- `find_scenes_over_site`, clause `keep_scenes_in_month`: wrong answer (asked for key_in_range; it gives most_informative_within_budget).
- `group_detections_into_sources`, clause `flag_new_sources`: wrong answer (asked for none_within_radius; it gives most_informative_within_budget).
- `invert_basin_emissions`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives most_informative_within_budget).
- `latest_granule_of_each_scene`, clause `keep_latest_granule`: wrong answer (asked for one_row_per_key; it gives most_informative_within_budget).
- `map_methane_column`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives most_informative_within_budget).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives most_informative_within_budget).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives most_informative_within_budget).
- `scenes_far_from_labelled_sites`, clause `keep_scenes_away_from_labels`: wrong answer (asked for none_within_radius; it gives most_informative_within_budget).

## In GeoStack

Searched for and not found.
Searched: The source of the libraries under references/, for "active", "acquisition", "uncertainty_sampling" and "query"; nothing chooses what to label.

## Other notations

```tex
S = \op{argmin}_{\vert S \vert = k} \sum_{i \in S} \vert s_i - 1/2 \vert
```

```numpy
chosen = np.argsort(np.abs(scores - 0.5))[:budget]
```

## Principles it rests on

- `sampling_bias`: A sample chosen for being informative is not a sample of the population, so rates and errors measured on it do not hold for the population.

## Sources

- Settles (2009), Computer Sciences Technical Report 1648, University of Wisconsin–Madison
