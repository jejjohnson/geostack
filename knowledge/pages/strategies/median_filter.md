# median_filter

Taught in: algorithms (chapter 6).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `estimation`.
Rung: algorithm.
Layer: general.

Replace each cell by the middle value of its neighbourhood.

## What the name hides

The window size.
That it is not linear: the median of a sum is not the sum of the medians, so it cannot be swapped with an average or undone.
It keeps edges, and it removes anything narrower than half the window, signal included.

## In maths

```text
y_i = median{ x_j : j ∈ N(i) }
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{value}` |
| output | `smoothed` | (cell) | `{value}` |

Settings: `size` = `5`.

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `robust_local_value` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `60*P` | illustrative |
| memory | `2*P` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Other notations

```tex
['y_i = \\op{median} \\{ x_j : j \\in \\mathcal{N}(i) \\}']
```

```scipy
ndimage.median_filter(field, size=5)
```
