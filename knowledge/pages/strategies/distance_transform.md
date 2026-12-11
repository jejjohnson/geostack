# distance_transform

Taught in: algorithms (chapter 6).

Lives: in memory.

Verb: `traversal`.
Rung: algorithm.
Layer: general.

For every cell, the distance to the nearest cell of a mask.

## What the name hides

Which distance.
Counting steps to neighbours gives diamonds or squares, not circles; the exact straight-line version is a different algorithm.
And cell distances are metres only on a grid of equal cells.

## In maths

```text
d_i = min_{j ∈ mask} ‖s_i − s_j‖
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `mask` | (cell) | `1` |
| output | `distance` | (cell) | `{length}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `distance_to_nearest` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `10*P` | illustrative |
| memory | `3*P` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `find_heatwave_events`, clause `join_into_heatwaves`: wrong answer (asked for one_group_per_connected_region; it gives distance_to_nearest).
- `how_far_from_the_flood`, clause `distance_to_nearest_water`: admitted. It is in the plan selection chose.
- `list_upstream_facilities`, clause `list_upstream_by_hops`: wrong answer (asked for by_hops_from_start; it gives distance_to_nearest).
- `reaches_below_a_dam`, clause `list_reaches_below_the_dam`: wrong answer (asked for by_hops_from_start; it gives distance_to_nearest).
- `rerun_after_an_input_changes`, clause `find_stale_steps`: wrong answer (asked for downstream_of_a_change; it gives distance_to_nearest).
- `track_ocean_eddies`, clause `label_eddies_each_day`: wrong answer (asked for one_group_per_connected_region; it gives distance_to_nearest).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: distance_transform, distance to.
Scipy's is called inline in geoops (qa, sar) and is nobody's function.

## Other notations

```tex
d_i = \min_{j \in \text{mask}} \Vert \vect{s}_i - \vect{s}_j \Vert_2
```

```scipy
ndimage.distance_transform_edt(~mask) * cell_size
```
