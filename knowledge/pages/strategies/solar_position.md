# solar_position

Taught in: geospatial (chapter 13).

Lives: in memory.

Verb: `transform_coordinates`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

The Sun's zenith and azimuth angles at a place and an instant.

## What the name hides

That local solar time is not clock time: it differs by the longitude within the time zone and by the equation of time, up to sixteen minutes.
Near the horizon, refraction lifts the Sun by half a degree, and whether that is included is a setting.

## In maths

```text
cos θ_s = sin φ sin δ + cos φ cos δ cos h, with δ the Sun's declination and h its hour angle
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `lonlat` | ({element}, coord) | `degree` |
| input | `time` | ({element}) | `s` |
| output | `zenith` | ({element}) | `degree` |
| output | `azimuth` | ({element}) | `degree` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `sun_angles` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `200*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `benchmarks_in_itrf`, clause `shift_benchmarks_to_itrf`: wrong answer (asked for same_point_in_the_other_datum; it gives sun_angles).
- `gnss_motion_by_a_tide_gauge`, clause `gnss_to_earth_centred`: wrong answer (asked for earth_centred_coordinates; it gives sun_angles).
- `gnss_motion_by_a_tide_gauge`, clause `gnss_to_east_north_up`: wrong answer (asked for local_tangent_coordinates; it gives sun_angles).
- `parallax_of_an_oblique_scene`, clause `correct_oblique_parallax`: wrong answer (asked for ground_position; it gives sun_angles).
- `plume_pixels_on_the_map`, clause `map_coordinates_of_plume_pixels`: wrong answer (asked for map_coordinates_of_a_cell; it gives sun_angles).
- `solar_zenith_of_soundings`, clause `sun_angles_of_soundings`: admitted. It is in the plan selection chose.
- `soundings_in_utm_metres`, clause `project_soundings_to_utm`: wrong answer (asked for planar_coordinates; it gives sun_angles).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`compute_sza`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/radiometry/_src/solar.py#L46) in `packages/geotoolz-ops/src/geoops/radiometry/_src/solar.py`
- [`ComputeSZA`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/radiometry/_src/operators.py#L636) in `packages/geotoolz-ops/src/geoops/radiometry/_src/operators.py`

How the code differs from this entry:
Only the zenith angle is computed, not the azimuth.

## Other notations

```tex
\cos \theta_s = \sin \varphi \sin \delta + \cos \varphi \cos \delta \cos h
```

```numpy
cos_zenith = np.sin(lat) * np.sin(declination) + np.cos(lat) * np.cos(declination) * np.cos(hour_angle)
```
