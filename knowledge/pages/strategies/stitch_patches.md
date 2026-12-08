# stitch_patches

Taught in: orchestration (chapter 6).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory, distributed.

Verb: `accumulation`.
Rung: algorithm.
Layer: general.

Put processed patches back into one array, blending them where they overlap.

## What the name hides

The weights in the overlap: a hard cut gives seams, a plain average gives stripes at the edge of each margin, and a taper needs margins wide enough to fade in.
The blend means something only if both patches gave nearly the same answer there.

## In maths

```text
y_i = Σ_p w_p(i) y_p(i) / Σ_p w_p(i)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `patches` | (patch, {patch_cell}) | `{value}` |
| output | `field` | (cell) | `{value}` |

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `weighted_blend` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `4*P` | illustrative |
| memory | `2*P` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Other notations

```tex
['y_i = \\frac{\\sum_p w_p(i) y_p(i)}{\\sum_p w_p(i)}']
```

```numpy
total[window] += weight * patch; norm[window] += weight
```
