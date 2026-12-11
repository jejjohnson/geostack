# hillshade

Taught in: visualisation (chapter 3).

Lives: in memory.

Verb: `visualise`, a kind of `transformation`.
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

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `illumination_per_cell` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `12*P` | illustrative |
| memory | `3*P` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `colour_a_column_for_the_viewer`, clause `colour_the_column`: wrong answer (asked for colour_per_value; it gives illumination_per_cell).
- `contours_of_the_gulf_stream`, clause `contour_ssh_every_10_cm`: wrong answer (asked for where_the_field_equals_the_level; it gives illumination_per_cell).
- `hillshade_under_the_flood_map`, clause `shade_the_basin`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`hillshade`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/viz/_src/array.py#L246) in `packages/geotoolz-ops/src/geoops/viz/_src/array.py`
- [`Hillshade`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/viz/_src/operators.py#L634) in `packages/geotoolz-ops/src/geoops/viz/_src/operators.py`

## Other notations

```tex
I = \cos \theta_s \cos \beta + \sin \theta_s \sin \beta \cos(\phi_s - \alpha)
```

```matplotlib
shade = LightSource(azdeg=315, altdeg=45).hillshade(elevation, vert_exag=1, dx=cell, dy=cell)
```
