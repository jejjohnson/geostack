# connected_components

Taught in: algorithms (chapter 6).

Verb: `traversal`.
Rung: primitive.
Layer: general.

Group the marked elements that touch each other, by visiting neighbours from each unvisited element.

## What the name hides

What "touch" means: along which dims two elements are neighbours, and whether diagonals count.
On a grid over time, a neighbour may be the same cell on the next day.

## In maths

```text
labels = components of the graph whose nodes are marked elements and whose edges join neighbours
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `above` | ({element}) | `1` |
| output | `labels` | ({element}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `one_group_per_connected_region` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `10*n` | illustrative |
| memory | `2*n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

A step of [`connected_excess_test`](connected_excess_test.md), [`threshold_mask`](threshold_mask.md).

- `find_heatwave_events`, clause `join_into_heatwaves`: admitted. It is in the plan selection chose.
- `track_ocean_eddies`, clause `label_eddies_each_day`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`label_components`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/_src/labels.py#L99) in `packages/geotoolz-ops/src/geoops/_src/labels.py`

How the code differs from this entry:
It drops groups below a minimum area; choosing the largest group is left to the caller.
It takes a two-dimensional mask only, so it cannot join cells from one day to the next.

## Other notations

```tex
\ell_i = \ell_j \iff \text{a path of marked neighbours joins } i \text{ and } j
```

```scipy
labels, count = ndimage.label(above)
```
