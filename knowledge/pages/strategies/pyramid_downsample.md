# pyramid_downsample

Taught in: data structures (chapter 18), operators (chapter 10).

Lives: in memory.

Verb: `regrid`, a kind of `transformation`.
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

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `block_mean` | none |
| `point_value` | `conserves_the_total` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*P` | illustrative |
| memory | `2*P` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `coarsen_a_plume_to_a_model_grid`, clause `coarsen_to_model_grid`: admitted. It is in the plan selection chose.
- `next_zoom_level_of_a_mosaic`, clause `next_zoom_level`: admitted. It is in the plan selection chose.
- `swir_on_the_visible_grid`, clause `put_swir_on_the_visible_grid`: wrong answer (asked for value_on_the_new_grid; it gives block_mean, conserves_the_total).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`SpatialPool`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/einx/_src/operators.py#L483) in `packages/geotoolz-ops/src/geoops/einx/_src/operators.py`
- [`Coarsen`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/interpolate/operators.py#L565) in `packages/xrtoolz-ops/src/xrops/interpolate/operators.py`

How the code differs from this entry:
It reduces blocks once, by a given factor and with a named reduction; it does not build the whole stack of levels.

**jejjohnson/pipekit** (Core), read.
- [`coarsen`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-array/src/pipekit_array/named/_window.py#L119) in `packages/pipekit-array/src/pipekit_array/named/_window.py`

How the code differs from this entry:
It reduces blocks once, by a given factor and with a named reduction; it does not build the whole stack of levels.

## Other notations

```tex
c^{(\ell+1)}_{i,j} = \frac{1}{4} \sum_{a, b \in \{0, 1\}} c^{(\ell)}_{2i+a, 2j+b}
```

```xarray
coarse = field.coarsen(x=2, y=2, boundary='trim').mean()
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
