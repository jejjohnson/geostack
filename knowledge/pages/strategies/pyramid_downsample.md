# pyramid_downsample

Taught in: data structures (chapter 18), operators (chapter 10).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `accumulation`.
Rung: algorithm.
Layer: general.

Build coarser copies of a grid by averaging blocks of cells, each level at half the resolution of the one below.

## What the name hides

What is done with a block that is partly missing or partly masked, which decides whether coasts and cloud edges bleed.
And that the average of a quantity is not the quantity of the average: a threshold or a ratio taken after coarsening differs from one taken before.

## In maths

```text
c^(ℓ+1)_{i,j} = ¼ (c^(ℓ)_{2i,2j} + c^(ℓ)_{2i+1,2j} + c^(ℓ)_{2i,2j+1} + c^(ℓ)_{2i+1,2j+1})
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{value}` |
| output | `coarse` | ({coarse_cell}) | `{value}` |

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `block_mean` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `2*P` | illustrative |
| memory | `2*P` | illustrative |
| accuracy | `0.0` | illustrative |

## Other notations

```tex
['c^{(\\ell+1)}_{i,j} = \\frac{1}{4} \\sum_{a, b \\in \\{0, 1\\}} c^{(\\ell)}_{2i+a, 2j+b}']
```

```xarray
coarse = field.coarsen(x=2, y=2, boundary='trim').mean()
```

## Concepts it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
