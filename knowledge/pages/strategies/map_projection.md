# map_projection

Taught in: geospatial (chapter 5).

Lives: in memory.

Verb: `transform_coordinates`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Turn longitude and latitude on the ellipsoid into flat coordinates in metres.

## What the name hides

What it keeps: angles or areas, never both, and distances only along chosen lines.
That each projection is good in a zone and wrong outside it, with no error raised.
And the axis order of the input, longitude first or latitude first, which libraries and standards disagree on.

## In maths

```text
(x, y) = P(λ, φ); for a conformal P the scale factor k(λ, φ) is the same in every direction
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `lonlat` | ({element}, coord) | `degree` |
| output | `xy` | ({element}, coord) | `m` |

Settings: `crs` = `EPSG:32630`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `planar_coordinates` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `60*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `benchmarks_in_itrf`, clause `shift_benchmarks_to_itrf`: wrong answer (asked for same_point_in_the_other_datum; it gives planar_coordinates).
- `gnss_motion_by_a_tide_gauge`, clause `gnss_to_earth_centred`: wrong answer (asked for earth_centred_coordinates; it gives planar_coordinates).
- `gnss_motion_by_a_tide_gauge`, clause `gnss_to_east_north_up`: wrong answer (asked for local_tangent_coordinates; it gives planar_coordinates).
- `parallax_of_an_oblique_scene`, clause `correct_oblique_parallax`: wrong answer (asked for ground_position; it gives planar_coordinates).
- `plume_pixels_on_the_map`, clause `map_coordinates_of_plume_pixels`: wrong answer (asked for map_coordinates_of_a_cell; it gives planar_coordinates).
- `solar_zenith_of_soundings`, clause `sun_angles_of_soundings`: wrong answer (asked for sun_angles; it gives planar_coordinates).
- `soundings_in_utm_metres`, clause `project_soundings_to_utm`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`lonlat_to_xy`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/geom/_src/crs.py#L135) in `packages/xrtoolz-ops/src/xrops/geom/_src/crs.py`
- [`xy_to_lonlat`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/geom/_src/crs.py#L146) in `packages/xrtoolz-ops/src/xrops/geom/_src/crs.py`

## Other notations

```tex
(x, y) = P(\lambda, \varphi)
k(\lambda, \varphi, \alpha) = k(\lambda, \varphi) \text{ for every direction } \alpha, \text{ when } P \text{ is conformal}
```

```pyproj
x, y = Transformer.from_crs('EPSG:4326', 'EPSG:32630', always_xy=True).transform(lon, lat)
```

## Principles it rests on

- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.
