# affine_georeference

Also called: geotransform.

Taught in: geospatial (chapter 8).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `transformation`.
Rung: primitive.
Layer: general.

Go between the row and column of a raster cell and its map coordinates with six numbers.

## What the name hides

Whether the numbers point at the corner of a cell or its centre, a half-cell shift that survives every check but an overlay.
That rows usually count downwards, so one of the numbers is negative.
And that six numbers cannot bend: a swath or a rotated-pole grid needs more.

## In maths

```text
x = a·col + b·row + c;  y = d·col + e·row + f
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `rowcol` | ({element}, index) | `1` |
| output | `xy` | ({element}, coord) | `m` |

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `map_coordinates_of_a_cell` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `4*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Other notations

```tex
['x = a c + b r + x_0', 'y = d c + e r + y_0']
```

```rasterio
x, y = rasterio.transform.xy(transform, rows, cols, offset='center')
```
