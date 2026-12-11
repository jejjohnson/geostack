# bit_packed_mask

Also called: bitmap, bit array.

Taught in: data structures (chapter 1).

Lives: in memory.

Verb: `encode`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Store a yes-or-no mask as one bit per cell, eight cells to a byte.

## What the name hides

That its size is fixed by the number of cells, however few of them are set: a mask with one small plume costs as much as one that is half water.
And that it holds two values only, so a mask with several labels needs a plane of bits for each.

## In maths

```text
byte_j = Σ_{b=0}^{7} 2^b x_{8j+b}
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({element}) | `1` |
| output | `packed` | ({byte}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `lossless_recoding` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `0.165*n` | measured, `numpy` notation, in `geobench/costs/first_batch.json` |
| memory | `0.266*n` | measured, `numpy` notation, in `geobench/costs/first_batch.json` |
| accuracy | `0.0` | derived: lossless: one bit per boolean gives back every element |
| storage | `n/8` | derived: np.packbits keeps one bit per element: n/8 bytes, rounded up |

## Where it is used

- `keep_a_speckled_flood_mask`, clause `encode_scene_flood_mask`: admitted. It is in the plan selection chose.
- `order_an_archive_along_a_curve`, clause `key_scenes_along_a_curve`: wrong answer (asked for mostly_order_keeping; it gives lossless_recoding).
- `store_a_label_mask_as_runs`, clause `encode_mask_as_runs`: infeasible (declared storage 1.25e+05 bytes over 5e+04 bytes on its own).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: packbits, bit pack, bitmap.
Geotoolz's quality-flag counts read bits out of packed flags with a lookup table, but nothing stores a mask packed.

## Other notations

```tex
b_j = \sum_{k=0}^{7} 2^k x_{8j+k}
```

```numpy
packed = np.packbits(values.astype(bool))
```
