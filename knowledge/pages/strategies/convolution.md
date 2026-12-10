# convolution

Taught in: operators (chapter 3).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `transformation`.
Rung: primitive.
Layer: general.

Replace each value by a weighted sum of its neighbourhood, with the same weights everywhere.

## What the name hides

That the weights do not change with place: an instrument whose blur varies across the swath is not a convolution.
What happens at the edges, where the neighbourhood runs out.
And whether the kernel is flipped, which separates it from a correlation.

## In maths

```text
y_i = Σ_j k_j x_{i−j}
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{value}` |
| input | `kernel` | ({tap}) | `1` |
| output | `smoothed` | (cell) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `same_weights_everywhere` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `P*K` | illustrative |
| memory | `2*P` | illustrative |
| accuracy | `0.0` | illustrative |

## In GeoStack

**jejjohnson/functax** (Core), read.
- [`gaussian_filter`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/filter/_separable.py#L237) in `src/functax/_src/filter/_separable.py`

**jejjohnson/integrix** (Core), read.
- [`convolution`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/operator/_integral.py#L460) in `src/integrix/_src/operator/_integral.py`

## Other notations

```tex
y_i = \sum_j k_j x_{i-j}
```

```scipy
smoothed = ndimage.convolve(field, kernel, mode='nearest')
```
