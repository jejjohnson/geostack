# geodetic_to_ecef

Taught in: geospatial (chapter 7).

Lives: in memory.

Verb: `transform_coordinates`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Turn longitude, latitude and height into Cartesian coordinates with their origin at the Earth's centre.

## What the name hides

Which ellipsoid the latitude and height refer to.
And that the height is above the ellipsoid: a height above sea level put in here is wrong by the geoid's height.

## In maths

```text
x = (N + h) cos φ cos λ;  y = (N + h) cos φ sin λ;  z = (N (1 − e²) + h) sin φ;  N = a / √(1 − e² sin² φ)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `lonlat` | ({element}, coord) | `degree` |
| input | `height` | ({element}) | `m` |
| output | `position` | ({element}, axis) | `m` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `earth_centred_coordinates` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `30*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `benchmarks_in_itrf`, clause `shift_benchmarks_to_itrf`: wrong answer (asked for same_point_in_the_other_datum; it gives earth_centred_coordinates).
- `gnss_motion_by_a_tide_gauge`, clause `gnss_to_earth_centred`: admitted. It is in the plan selection chose.
- `gnss_motion_by_a_tide_gauge`, clause `gnss_to_east_north_up`: wrong answer (asked for local_tangent_coordinates; it gives earth_centred_coordinates). It is in the plan selection chose.
- `parallax_of_an_oblique_scene`, clause `correct_oblique_parallax`: wrong answer (asked for ground_position; it gives earth_centred_coordinates).
- `plume_pixels_on_the_map`, clause `map_coordinates_of_plume_pixels`: wrong answer (asked for map_coordinates_of_a_cell; it gives earth_centred_coordinates).
- `solar_zenith_of_soundings`, clause `sun_angles_of_soundings`: wrong answer (asked for sun_angles; it gives earth_centred_coordinates).
- `soundings_in_utm_metres`, clause `project_soundings_to_utm`: wrong answer (asked for planar_coordinates; it gives earth_centred_coordinates).

## In GeoStack

**jejjohnson/functax** (Core), read.
- [`lonlat_to_ecef`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/geometry/_frames.py#L111) in `src/functax/_src/geometry/_frames.py`

**jejjohnson/geophysix** (GeoNumerics), read.
- [`geodetic_to_ecef`](https://github.com/jejjohnson/geophysix/blob/fd978d0b1c163fe0af0cac6cad4f3ae6cb8cbeda/src/geophysix/_src/earth/geodetic.py#L174) in `src/geophysix/_src/earth/geodetic.py`

## Other notations

```tex
x = (N + h) \cos \varphi \cos \lambda
y = (N + h) \cos \varphi \sin \lambda
z = (N (1 - e^2) + h) \sin \varphi
N = \frac{a}{\sqrt{1 - e^2 \sin^2 \varphi}}
```

```pyproj
x, y, z = Transformer.from_crs('EPSG:4979', 'EPSG:4978', always_xy=True).transform(lon, lat, height)
```
