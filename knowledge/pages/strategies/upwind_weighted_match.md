# upwind_weighted_match

Verb: `matching`.
Rung: algorithm.
Layer: general.

Pair each element with the candidate that best explains it, scoring every nearby candidate by how far it is and how well it lines up with a given direction of travel.

## What the name hides

The score: how fast it falls with distance and with the angle off the direction, and that a direction with a large error makes the score flat and the match a guess.

## Steps

The name stands for these steps, joined by `for_each`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`nearest_observations`](nearest_observations.md) | `select` | The m points of a set that lie closest to a given location. |

## In maths

```text
j(i) = argmax_j w(‖a_i − b_j‖) · v(∠(a_i − b_j, u_i)),  over the b_j within d_max
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `left` | ({left}, coord) | `{length}` |
| input | `right` | ({right}, coord) | `{length}` |
| input | `direction` | ({left}) | `degree` |
| output | `partner` | ({left}) | `1` |

Settings: `max_distance` = `2000.0`, `candidates` = `10`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `one_partner_or_none` | `wind_direction_known` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `100*nl*nr` | illustrative |
| memory | `2*nr` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `align_2022_with_2003`, clause `align_two_heatwaves`: wrong answer (asked for least_total_difference; it gives one_partner_or_none).
- `argo_floats_near_crossovers`, clause `floats_within_radius_of_crossovers`: wrong answer (asked for within_radius; it gives one_partner_or_none).
- `attach_wind_to_detections`, clause `attach_wind_steps`: wrong answer (asked for latest_at_or_before; it gives one_partner_or_none).
- `drought_at_each_heatwave_onset`, clause `drought_in_force_at_onset`: wrong answer (asked for latest_at_or_before; it gives one_partner_or_none).
- `find_facilities_near_soundings`, clause `find_facilities_within_radius`: wrong answer (asked for within_radius; it gives one_partner_or_none).
- `find_maintenance_at_detection`, clause `find_maintenance_covering_detections`: wrong answer (asked for overlaps_the_query; it gives one_partner_or_none).
- `find_scenes_over_site`, clause `keep_scenes_over_site`: wrong answer (asked for boxes_overlap; it gives one_partner_or_none).
- `follow_flooded_areas`, clause `link_flooded_areas`: wrong answer (asked for same_label_for_the_same_feature; it gives one_partner_or_none).
- `gauge_hours_for_altimeter_passes`, clause `gauge_hour_at_each_pass`: wrong answer (asked for latest_at_or_before; it gives one_partner_or_none).
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: admitted. It is in the plan selection chose.
- `reuse_pipeline_results`, clause `reuse_stored_results`: wrong answer (asked for same_inputs_same_result; it gives one_partner_or_none).
- `track_ocean_eddies`, clause `link_eddies_in_time`: wrong answer (asked for same_label_for_the_same_feature; it gives one_partner_or_none).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes of the stack (docs/api/capabilities*.md) for "attribut", "match", "join", "contains" and "within".
Nothing pairs a plume with a source.
The words appear only for histograms, raster windows and quality checks.

## Other notations

```tex
j(i) = \op{argmax}_{j : \Vert \vect{a}_i - \vect{b}_j \Vert \le d_\text{max}} w(\Vert \vect{a}_i - \vect{b}_j \Vert) v(\angle(\vect{a}_i - \vect{b}_j, \vect{u}_i))
```

```numpy
partner = candidates[np.argmax(distance_weight * alignment_weight, axis=1)]
```

## Principles it rests on

- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.
- `error_propagation`: The error of a product is dominated by its least certain factor.
