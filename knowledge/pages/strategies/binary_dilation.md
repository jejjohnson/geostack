# binary_dilation

Taught in: algorithms (chapter 6).

Verb: `transformation`.
Rung: primitive.
Layer: general.

Grow a mask by n cells in every direction.

## What the name hides

That the n cells are counted on the grid and not in metres, so the same setting grows a mask further on a coarse grid than on a fine one, and that the neighbourhood (four or eight neighbours) decides the shape it grows into.

## In maths

```text
m ← m ∪ neighbours(m), n times
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `mask` | (cell) | `1` |
| output | `mask` | (cell) | `1` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Where it is used

A step of [`threshold_mask`](threshold_mask.md).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`dilate_mask`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/mask/_src/array.py#L118) in `packages/geotoolz-ops/src/geoops/mask/_src/array.py`

How the code differs from this entry:
plumax has a second implementation, in JAX, at src/plumax/vetting/_src/morphology.py (dilate, line 51).

## Other notations

```tex
m_{s+1} = m_s \cup \mathcal{N}(m_s)
s = 0, 1, \ldots, n - 1
```

```scipy
mask = ndimage.binary_dilation(mask, iterations=n)
```
