# hillshade

Taught in: visualisation (chapter 3).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `transformation`.
Rung: primitive.
Layer: general.

Shade a terrain as if lit from one side, from the slope and aspect of each cell.

## What the name hides

The direction of the light, by convention from the upper left, which is where no sun stands in the northern hemisphere; lit from below, valleys read as ridges.
And the vertical exaggeration, which is rarely stated.

## In maths

```text
shade = cos θ_s cos β + sin θ_s sin β cos(φ_s − α), for slope β and aspect α
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `elevation` | (cell) | `m` |
| output | `shade` | (cell) | `1` |

Settings: `azimuth` = `315.0`, `altitude` = `45.0`.

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `illumination_per_cell` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `12*P` | illustrative |
| memory | `3*P` | illustrative |
| accuracy | `0.0` | illustrative |

## Other notations

```tex
['I = \\cos \\theta_s \\cos \\beta + \\sin \\theta_s \\sin \\beta \\cos(\\phi_s - \\alpha)']
```

```matplotlib
shade = LightSource(azdeg=315, altdeg=45).hillshade(elevation, vert_exag=1, dx=cell, dy=cell)
```
