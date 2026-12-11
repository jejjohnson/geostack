# split_into_patches

Taught in: orchestration (chapter 4).

Lives: in memory, distributed.

Verb: `tile`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Cut a large array into pieces that fit in memory, each with a margin of its neighbours' cells.

## What the name hides

The margin, which must be at least as wide as the reach of whatever is applied to a patch; too narrow and seams appear in the result with no error.
And the last patch on each side, which is short.

## In maths

```text
patch_p = x[i_p − h : i_p + n + h], for a margin of h cells
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{value}` |
| output | `patches` | (patch, {patch_cell}) | `{value}` |

Settings: `size` = `256`, `margin` = `16`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `covering_with_margins` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*P` | illustrative |
| memory | `2*P` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `clean_a_basin_flood_mask`, clause `cut_mask_into_patches`: admitted. It is in the plan selection chose.
- `despeckle_a_basin_mosaic`, clause `cut_mosaic_into_patches`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`SlidingWindow`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/geom/_src/operators.py#L1215) in `packages/geotoolz-ops/src/geoops/geom/_src/operators.py`

**jejjohnson/pipekit** (Core), read.
- [`BatchAlong`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-array/src/pipekit_array/operators/_map.py#L96) in `packages/pipekit-array/src/pipekit_array/operators/_map.py`

## Other notations

```tex
\vect{x}^{(p)} = \vect{x}[i_p - h : i_p + n + h]
```

```numpy
patches = np.lib.stride_tricks.sliding_window_view(field, (size, size))[::step, ::step]
```
