# content_addressed_cache

Also called: memoisation.

Taught in: orchestration (chapter 13).

Lives: at rest.

Verb: `matching`.
Rung: primitive.
Layer: general.

Skip a computation when its result for the same inputs is already stored, by looking it up under a hash of those inputs.

## What the name hides

What goes into the hash.
Leave out the code version, a setting or a random seed, and a stale result comes back as if fresh, with no error.
Put a timestamp in, and nothing is ever reused.

## In maths

```text
result = store[h(inputs, code, settings)] when present; otherwise compute it and store it
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `request` | ({query}) | `1` |
| output | `stored_result` | ({query}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `same_inputs_same_result` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `100*m` | illustrative |
| memory | `m` | illustrative |
| accuracy | `0.0` | derived: a hit returns the bytes the same inputs, code and settings produced before; only a SHA-256 collision could return another result |
| storage | `b*m` | derived: the m results are kept, b bytes each |
| io | `m` | derived: one read of the store for each of the m requests |

## Where it is used

- `align_2022_with_2003`, clause `align_two_heatwaves`: wrong answer (asked for least_total_difference; it gives same_inputs_same_result).
- `argo_floats_near_crossovers`, clause `floats_within_radius_of_crossovers`: wrong answer (asked for within_radius; it gives same_inputs_same_result).
- `attach_wind_to_detections`, clause `attach_wind_steps`: wrong answer (asked for latest_at_or_before; it gives same_inputs_same_result).
- `drought_at_each_heatwave_onset`, clause `drought_in_force_at_onset`: wrong answer (asked for latest_at_or_before; it gives same_inputs_same_result).
- `find_facilities_near_soundings`, clause `find_facilities_within_radius`: wrong answer (asked for within_radius; it gives same_inputs_same_result).
- `find_maintenance_at_detection`, clause `find_maintenance_covering_detections`: wrong answer (asked for overlaps_the_query; it gives same_inputs_same_result).
- `find_scenes_over_site`, clause `keep_scenes_over_site`: wrong answer (asked for boxes_overlap; it gives same_inputs_same_result).
- `follow_flooded_areas`, clause `link_flooded_areas`: wrong answer (asked for same_label_for_the_same_feature; it gives same_inputs_same_result).
- `gauge_hours_for_altimeter_passes`, clause `gauge_hour_at_each_pass`: wrong answer (asked for latest_at_or_before; it gives same_inputs_same_result).
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: wrong answer (asked for one_partner_or_none; it gives same_inputs_same_result).
- `reuse_pipeline_results`, clause `reuse_stored_results`: admitted. It is in the plan selection chose. On `cluster_32_nodes` it is not in the plan selection chose.
- `track_ocean_eddies`, clause `link_eddies_in_time`: wrong answer (asked for same_label_for_the_same_feature; it gives same_inputs_same_result).

## In GeoStack

**jejjohnson/pipekit** (Core), read.
- [`Cache`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/operators/_cache.py#L47) in `packages/pipekit-ops/src/pipekit_ops/operators/_cache.py`
- [`pipeline_hash`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/saving/_hashing.py#L95) in `packages/pipekit-ops/src/pipekit_ops/saving/_hashing.py`

## Other notations

```tex
k = H(\text{inputs}, \text{code}, \text{settings})
r = \op{store}[k] \text{ if } k \in \op{store}, \text{ else } \op{compute}()
```

```python
key = hashlib.sha256(repr((inputs, code_version, settings)).encode()).hexdigest()
```
