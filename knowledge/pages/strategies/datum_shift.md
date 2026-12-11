# datum_shift

Also called: Helmert transformation, seven-parameter shift.

Taught in: geospatial (chapter 3).

Lives: in memory.

Verb: `transform_coordinates`, a kind of `transformation`.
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

## Where it is used

- `benchmarks_in_itrf`, clause `shift_benchmarks_to_itrf`: admitted. It is in the plan selection chose.
- `gnss_motion_by_a_tide_gauge`, clause `gnss_to_earth_centred`: wrong answer (asked for earth_centred_coordinates; it gives same_point_in_the_other_datum).
- `gnss_motion_by_a_tide_gauge`, clause `gnss_to_east_north_up`: wrong answer (asked for local_tangent_coordinates; it gives same_point_in_the_other_datum).
- `parallax_of_an_oblique_scene`, clause `correct_oblique_parallax`: wrong answer (asked for ground_position; it gives same_point_in_the_other_datum).
- `plume_pixels_on_the_map`, clause `map_coordinates_of_plume_pixels`: wrong answer (asked for map_coordinates_of_a_cell; it gives same_point_in_the_other_datum).
- `solar_zenith_of_soundings`, clause `sun_angles_of_soundings`: wrong answer (asked for sun_angles; it gives same_point_in_the_other_datum).
- `soundings_in_utm_metres`, clause `project_soundings_to_utm`: wrong answer (asked for planar_coordinates; it gives same_point_in_the_other_datum).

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
