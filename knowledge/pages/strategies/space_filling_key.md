# space_filling_key

Also called: Morton code, Z-order, geohash, quadkey.

Taught in: data structures (chapter 15), geospatial (chapter 15), geo apps (chapter 7).

Lives: in memory.

Verb: `encode`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Turn a position in two or more dimensions into one number, so that places close together mostly get numbers close together.

## What the name hides

The word mostly: neighbours across some cell edges get numbers far apart, so a range of keys is not a region.
The resolution is fixed when the key is made.
And nearness in the key is nearness in the grid's coordinates, not on the Earth.

## In maths

```text
key = the bits of the cell indices i_x and i_y, interleaved
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `position` | ({element}, coord) | `{length}` |
| output | `key` | ({element}) | `1` |

Settings: `bits_per_axis` = `16`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `mostly_order_keeping` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `40*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `keep_a_speckled_flood_mask`, clause `encode_scene_flood_mask`: wrong answer (asked for lossless_recoding; it gives mostly_order_keeping).
- `order_an_archive_along_a_curve`, clause `key_scenes_along_a_curve`: admitted. It is in the plan selection chose.
- `store_a_label_mask_as_runs`, clause `encode_mask_as_runs`: wrong answer (asked for lossless_recoding; it gives mostly_order_keeping).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: morton, z-order, geohash, quadkey, hilbert.
Functax has a HEALPix grid, which is a grid and not a key.

## Other notations

```tex
\op{key} = \sum_{b=0}^{B-1} (2^{2b} i_{x,b} + 2^{2b+1} i_{y,b})
```

```numpy
key = sum(((ix >> b) & 1) << (2 * b) | ((iy >> b) & 1) << (2 * b + 1) for b in range(16))
```
