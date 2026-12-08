# connected_components

Verb: `traversal`.
Rung: primitive.
Layer: general.

Group the marked cells that touch each other, by visiting neighbours from each unvisited cell.

## In maths

```text
labels = components of the graph whose nodes are marked cells and whose edges join neighbours
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `above` | (cell) | `1` |
| output | `labels` | (cell) | `1` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Where it is used

A step of [`connected_excess_test`](connected_excess_test.md), [`threshold_mask`](threshold_mask.md).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`label_components`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/_src/labels.py#L99) in `packages/geotoolz-ops/src/geoops/_src/labels.py`

How the code differs from this entry:
It drops groups below a minimum area; choosing the largest group is left to the caller.
