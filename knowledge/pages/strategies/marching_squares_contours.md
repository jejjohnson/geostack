# marching_squares_contours

Also called: contour lines, isolines.

Taught in: visualisation (chapter 3).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `transformation`.
Rung: algorithm.
Layer: general.

Draw the lines along which a gridded field equals a given value, by finding where each cell edge crosses it.

## What the name hides

That the crossing is placed by a straight line between two cell values, so the line is no finer than the grid.
Cells whose corners alternate have two valid drawings.
And the levels, which decide what the map seems to say.

## In maths

```text
{ s : f(s) = c }, with f linear along each cell edge
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{value}` |
| output | `lines` | ({vertex}, coord) | `{length}` |

Settings: `level` = `0.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `where_the_field_equals_the_level` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `8*P` | illustrative |
| memory | `2*P` | illustrative |
| accuracy | `0.0` | illustrative |

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`FindContours`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/measure/_src/operators.py#L204) in `packages/geotoolz-ops/src/geoops/measure/_src/operators.py`

## Other notations

```tex
\{ \vect{s} : f(\vect{s}) = c \}
```

```skimage
lines = measure.find_contours(field, level)
```
