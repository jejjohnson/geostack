# datum_shift

Also called: Helmert transformation, seven-parameter shift.

Taught in: geospatial (chapter 3).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `transformation`.
Rung: algorithm.
Layer: general.

Move coordinates from one geodetic datum to another with three shifts, three small rotations and a scale.

## What the name hides

That the seven numbers are a fit over a region, good to metres, and grids of corrections do better.
That plates move, so a datum fixed to a plate and a global one drift apart by centimetres a year, and the date of the coordinates matters.
And the sign convention of the rotations, of which two are in use.

## In maths

```text
x′ = t + (1 + s) R x, with R the rotation by the three small angles
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `position` | ({element}, axis) | `m` |
| output | `shifted` | ({element}, axis) | `m` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `same_point_in_the_other_datum` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: helmert, datum.
Geoops' datum module is the vertical datum only.

## Other notations

```tex
\vect{x}' = \vect{t} + (1 + s) \mat{R} \vect{x}
```

```pyproj
Transformer.from_crs('EPSG:4258', 'EPSG:4326', always_xy=True).transform(lon, lat)
```
