# ecef_to_enu

Taught in: geospatial (chapter 7).

Lives: in memory.

Verb: `transform_coordinates`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Express a position as east, north and up from a reference point, by a shift and a rotation.

## What the name hides

That the frame is flat and the Earth is not: ten kilometres from the origin, up is already eight metres off the ground.
And that east and north at the origin are not east and north elsewhere.

## In maths

```text
e = R(λ₀, φ₀) (x − x₀), with R the rotation that takes the Earth's axes to east, north and up at the origin
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `position` | ({element}, axis) | `m` |
| input | `origin` | (axis) | `m` |
| output | `enu` | ({element}, axis) | `m` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `local_tangent_coordinates` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `12*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `benchmarks_in_itrf`, clause `shift_benchmarks_to_itrf`: wrong answer (asked for same_point_in_the_other_datum; it gives local_tangent_coordinates).
- `gnss_motion_by_a_tide_gauge`, clause `gnss_to_earth_centred`: wrong answer (asked for earth_centred_coordinates; it gives local_tangent_coordinates). It is in the plan selection chose.
- `gnss_motion_by_a_tide_gauge`, clause `gnss_to_east_north_up`: admitted. It is in the plan selection chose.
- `parallax_of_an_oblique_scene`, clause `correct_oblique_parallax`: wrong answer (asked for ground_position; it gives local_tangent_coordinates).
- `plume_pixels_on_the_map`, clause `map_coordinates_of_plume_pixels`: wrong answer (asked for map_coordinates_of_a_cell; it gives local_tangent_coordinates).
- `solar_zenith_of_soundings`, clause `sun_angles_of_soundings`: wrong answer (asked for sun_angles; it gives local_tangent_coordinates).
- `soundings_in_utm_metres`, clause `project_soundings_to_utm`: wrong answer (asked for planar_coordinates; it gives local_tangent_coordinates).

## In GeoStack

**jejjohnson/functax** (Core), read.
- [`enu_basis`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/geometry/_frames.py#L297) in `src/functax/_src/geometry/_frames.py`
- [`local_tangent_plane`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/geometry/_frames.py#L430) in `src/functax/_src/geometry/_frames.py`

## Other notations

```tex
\vect{e} = \mat{R}(\lambda_0, \varphi_0) (\vect{x} - \vect{x}_0)
```

```numpy
enu = (position - origin) @ rotation.T
```
