# reservoir_sampling

Taught in: algorithms (chapter 23).

Lives: in memory.

Verb: `select`, a kind of `filtering`.
Rung: primitive.
Layer: general.

Keep a fair sample of fixed size from a stream whose length is not known beforehand.

## What the name hides

That every item ends in the sample with the same chance only if the replacement rule is followed exactly.
And that it samples items, so a stream with many readings from one place gives a sample with many readings from that place.

## In maths

```text
keep item t with probability k / t, in the place of a kept item drawn at random
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({element}) | `{value}` |
| output | `sample` | ({kept}) | `{value}` |

Settings: `k` = `1000`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `uniform_sample` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*n` | illustrative |
| memory | `k` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `audit_sample_of_scenes`, clause `sample_scenes_for_audit`: admitted. It is in the plan selection chose.
- `choose_scenes_to_label`, clause `pick_scenes_to_label`: wrong answer (asked for most_informative_within_budget; it gives uniform_sample).
- `clean_a_basin_flood_mask`, clause `open_each_mask_patch`: wrong answer (asked for pieces_that_hold_the_shape; it gives uniform_sample).
- `deduplicate_delivered_detections`, clause `keep_latest_version`: wrong answer (asked for one_row_per_key; it gives uniform_sample).
- `estimate_heat_return_period`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives uniform_sample).
- `find_heatwave_events`, clause `keep_persistent_heat`: wrong answer (asked for all_that_pass; it gives uniform_sample).
- `find_new_offered_scenes`, clause `check_offers_against_archive`: wrong answer (asked for no_false_negatives; it gives uniform_sample).
- `find_scenes_over_site`, clause `keep_scenes_in_month`: wrong answer (asked for key_in_range; it gives uniform_sample).
- `group_detections_into_sources`, clause `flag_new_sources`: wrong answer (asked for none_within_radius; it gives uniform_sample).
- `invert_basin_emissions`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives uniform_sample).
- `latest_granule_of_each_scene`, clause `keep_latest_granule`: wrong answer (asked for one_row_per_key; it gives uniform_sample).
- `map_methane_column`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives uniform_sample).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives uniform_sample).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives uniform_sample).
- `scenes_far_from_labelled_sites`, clause `keep_scenes_away_from_labels`: wrong answer (asked for none_within_radius; it gives uniform_sample).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`Reservoir`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-patcher/src/geopatcher/_src/spatial/aggregation.py#L1694) in `packages/geotoolz-patcher/src/geopatcher/_src/spatial/aggregation.py`

How the code differs from this entry:
An aggregation over patches: it returns at most k values drawn evenly from every finite value of every patch.

## Other notations

```tex
P(\text{item } t \text{ is kept}) = \frac{k}{t}
```

```python
sample = np.where(np.arange(k) == j, item, sample)  # j = rng.integers(0, t + 1)
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
