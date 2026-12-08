# flux_divergence

Also called: finite-volume tendency.

Taught in: numerical methods (chapter 13), operators (chapter 2).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `transformation`.
Rung: algorithm.
Layer: general.

Change each cell by what crosses its faces, using one flux per face for the two cells that share it.

## What the name hides

That the total is kept to rounding whatever the scheme.
How the value at a face is found from the cells around it, which sets the order and whether the field stays positive: no linear rule does both beyond first order.
And the faces on the boundary.

## In maths

```text
∂c_i/∂t = −(1 / V_i) Σ_{faces f of i} F_f A_f
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{value}` |
| input | `velocity` | (face) | `m s-1` |
| output | `tendency` | (cell) | `{value} s-1` |

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `conserves_the_total` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `10*P` | illustrative |
| memory | `3*P` | illustrative |
| accuracy | `0.0` | illustrative |

## Other notations

```tex
['\\frac{\\partial c_i}{\\partial t} = -\\frac{1}{V_i} \\sum_{f \\in \\partial i} F_f A_f']
```

```gridax
tendency = gridax.advect(field, u, v, grid, scheme=Upwind(1), bc=boundary)
```
