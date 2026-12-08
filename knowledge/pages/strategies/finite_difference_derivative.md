# finite_difference_derivative

Taught in: numerical methods (chapter 12), maths (chapter 6), operators (chapter 2).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `estimation`.
Rung: primitive.
Layer: general.

Estimate a derivative on a grid from the difference between neighbouring values.

## What the name hides

The order: one-sided differences err in proportion to the spacing and add a diffusion of their own; centred ones err with its square and ripple at sharp edges.
What is done at the boundary.
And that noise is amplified by one over the spacing.

## In maths

```text
∂f/∂x ≈ (f_{i+1} − f_{i−1}) / 2h
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{value}` |
| output | `derivative` | (cell) | `{value} / {length}` |

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `second_order_in_the_spacing` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `3*P` | illustrative |
| memory | `P` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Other notations

```tex
['\\frac{\\partial f}{\\partial x} \\approx \\frac{f_{i+1} - f_{i-1}}{2h}']
```

```numpy
derivative = np.gradient(field, spacing, edge_order=2)
```
