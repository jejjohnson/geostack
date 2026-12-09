# threshold_above_background

Verb: `mask`, a kind of `classification`.
Rung: primitive.
Layer: general.

Mark the cells that stand more than k background standard deviations above the median.

## In maths

```text
b_i = [a_i > median(a) + k σ],  σ = 1.4826 · median(|a − median(a)|)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{amount}` |
| output | `above` | (cell) | `1` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Where it is used

A step of [`connected_excess_test`](connected_excess_test.md), [`threshold_mask`](threshold_mask.md).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`threshold_mask`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/segment/_src/array.py#L153) in `packages/geotoolz-ops/src/geoops/segment/_src/array.py`
- [`resolve_threshold`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/segment/_src/array.py#L114) in `packages/geotoolz-ops/src/geoops/segment/_src/array.py`

How the code differs from this entry:
The threshold is absolute, Otsu's or a percentile; there is no k-sigma rule.
