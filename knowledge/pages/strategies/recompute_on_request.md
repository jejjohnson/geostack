# recompute_on_request

Taught in: orchestration (chapter 13).

Lives: in memory.

Verb: `matching`.
Rung: primitive.
Layer: general.

Run the step again for every request, and keep nothing.

## What the name hides

That the same inputs give the same result only if the step is deterministic: a random seed left unset, or a library that changed underneath, and two requests for the same thing get different answers.
A cache hides the same fault the other way round, by returning the first answer for ever.

## In maths

```text
result = step(inputs) for every request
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
| time | `c*m` | derived: the step's own cost c, paid again for each of the m requests |
| memory | `m` | illustrative |
| accuracy | `0.0` | derived: it runs the step again on the same inputs, so it returns what the step returns |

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
- `reuse_pipeline_results`, clause `reuse_stored_results`: admitted. A feasible plan uses it, but a faster one was chosen. On `cluster_32_nodes` it is in the plan selection chose.
- `track_ocean_eddies`, clause `link_eddies_in_time`: wrong answer (asked for same_label_for_the_same_feature; it gives same_inputs_same_result).

## In GeoStack

**jejjohnson/pipekit** (Core), read.
- [`Operator`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/core/_operator.py#L124) in `packages/pipekit-ops/src/pipekit_ops/core/_operator.py`

How the code differs from this entry:
Running again is calling the step itself, the operator a Cache would wrap; nothing chooses between the two by what a lookup costs.

## Other notations

```tex
r_q = \op{step}(\vect{x}_q)
```

```python
result = step(inputs)
```
