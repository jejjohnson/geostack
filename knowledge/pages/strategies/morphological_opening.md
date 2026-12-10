# morphological_opening

Taught in: algorithms (chapter 6).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `filtering`.
Rung: algorithm.
Layer: general.

Remove from a mask every piece too small to hold a given shape, by eroding it and then dilating what is left.

## What the name hides

The shape and its size, which decide what counts as noise.
And that it also rounds the corners and cuts the thin bridges of what it keeps.

## In maths

```text
A ∘ B = (A ⊖ B) ⊕ B
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `mask` | (cell) | `1` |
| output | `opened` | (cell) | `1` |

Settings: `shape` = `3x3`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `pieces_that_hold_the_shape` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `18*P` | illustrative |
| memory | `2*P` | illustrative |
| accuracy | `0.0` | illustrative |

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`OpenMask`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/mask/_src/operators.py#L552) in `packages/geotoolz-ops/src/geoops/mask/_src/operators.py`

How the code differs from this entry:
It is an operator on a GeoArray mask and applies over the trailing spatial axes; the shape is a square of a given size.

## Other notations

```tex
A \circ B = (A \ominus B) \oplus B
```

```scipy
ndimage.binary_opening(mask, structure=np.ones((3, 3)))
```
