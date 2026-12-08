# split_into_patches

Taught in: orchestration (chapter 4).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory, distributed.

Verb: `transformation`.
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

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `covering_with_margins` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `2*P` | illustrative |
| memory | `2*P` | illustrative |
| accuracy | `0.0` | illustrative |

## Other notations

```numpy
patches = np.lib.stride_tricks.sliding_window_view(field, (size, size))[::step, ::step]
```
