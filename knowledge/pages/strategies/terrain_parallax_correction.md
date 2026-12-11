# terrain_parallax_correction

Also called: orthorectification shift.

Taught in: geospatial (chapter 10).

Lives: in memory.

Verb: `transform_coordinates`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Move each pixel of a slant view to where its ground point really is, using the height of the terrain or of the cloud it shows.

## What the name hides

The height model and its datum: an error of thirty metres in height at thirty degrees off nadir is seventeen metres on the ground.
That for a plume or a cloud the height is not the terrain's, and is usually not known.

## In maths

```text
Δ = h tan θ_v, along the direction to the sensor
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `height` | (cell) | `m` |
| input | `view_zenith` | (cell) | `degree` |
| output | `shift` | (cell) | `m` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `ground_position` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*P` | illustrative |
| memory | `2*P` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `benchmarks_in_itrf`, clause `shift_benchmarks_to_itrf`: wrong answer (asked for same_point_in_the_other_datum; it gives ground_position).
- `gnss_motion_by_a_tide_gauge`, clause `gnss_to_earth_centred`: wrong answer (asked for earth_centred_coordinates; it gives ground_position).
- `gnss_motion_by_a_tide_gauge`, clause `gnss_to_east_north_up`: wrong answer (asked for local_tangent_coordinates; it gives ground_position).
- `parallax_of_an_oblique_scene`, clause `correct_oblique_parallax`: admitted. It is in the plan selection chose.
- `plume_pixels_on_the_map`, clause `map_coordinates_of_plume_pixels`: wrong answer (asked for map_coordinates_of_a_cell; it gives ground_position).
- `solar_zenith_of_soundings`, clause `sun_angles_of_soundings`: wrong answer (asked for sun_angles; it gives ground_position).
- `soundings_in_utm_metres`, clause `project_soundings_to_utm`: wrong answer (asked for planar_coordinates; it gives ground_position).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`GeostationaryParallaxCorrect`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/geom/_src/operators.py#L1878) in `packages/geotoolz-ops/src/geoops/geom/_src/operators.py`

How the code differs from this entry:
It is written for a geostationary view and a cloud-top height, not for a slant view from low orbit over terrain.

## Other notations

```tex
\Delta = h \tan \theta_v
```

```numpy
shift = height * np.tan(np.deg2rad(view_zenith))
```

## Principles it rests on

- `error_propagation`: The error of a product is dominated by its least certain factor.
