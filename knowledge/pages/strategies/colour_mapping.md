# colour_mapping

Taught in: visualisation (chapter 2).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `transformation`.
Rung: primitive.
Layer: general.

Turn each value of a field into a colour through a scale: limits, a normalisation, and a ramp of colours.

## What the name hides

The limits, which decide what is visible at all, and the ramp: one that is not even to the eye draws edges where the data has none.
A scale with two arms needs its centre on a value that means something.
And about one man in twelve does not tell red from green.

## In maths

```text
colour_i = ramp((x_i − x_min) / (x_max − x_min)), clipped to [0, 1]
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{value}` |
| output | `colour` | (cell, channel) | `1` |

Settings: `ramp` = `viridis`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `colour_per_value` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `10*P` | illustrative |
| memory | `4*P` | illustrative |
| accuracy | `0.0` | illustrative |

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`ApplyColormap`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/viz/_src/operators.py#L517) in `packages/geotoolz-ops/src/geoops/viz/_src/operators.py`

## Other notations

```tex
u_i = \frac{x_i - x_\text{min}}{x_\text{max} - x_\text{min}}
```

```matplotlib
colour = plt.get_cmap('viridis')(Normalize(vmin, vmax)(field))
```
