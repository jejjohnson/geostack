# distance_transform

Taught in: algorithms (chapter 6).

A seed: a course teaches it, and no sentence uses it yet.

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
