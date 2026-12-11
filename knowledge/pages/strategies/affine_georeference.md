# affine_georeference

Also called: geotransform.

Taught in: geospatial (chapter 8).

Lives: in memory.

Verb: `transform_coordinates`, a kind of `transformation`.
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

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `map_coordinates_of_a_cell` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `benchmarks_in_itrf`, clause `shift_benchmarks_to_itrf`: wrong answer (asked for same_point_in_the_other_datum; it gives map_coordinates_of_a_cell).
- `gnss_motion_by_a_tide_gauge`, clause `gnss_to_earth_centred`: wrong answer (asked for earth_centred_coordinates; it gives map_coordinates_of_a_cell).
- `gnss_motion_by_a_tide_gauge`, clause `gnss_to_east_north_up`: wrong answer (asked for local_tangent_coordinates; it gives map_coordinates_of_a_cell).
- `parallax_of_an_oblique_scene`, clause `correct_oblique_parallax`: wrong answer (asked for ground_position; it gives map_coordinates_of_a_cell).
- `plume_pixels_on_the_map`, clause `map_coordinates_of_plume_pixels`: admitted. It is in the plan selection chose.
- `solar_zenith_of_soundings`, clause `sun_angles_of_soundings`: wrong answer (asked for sun_angles; it gives map_coordinates_of_a_cell).
- `soundings_in_utm_metres`, clause `project_soundings_to_utm`: wrong answer (asked for planar_coordinates; it gives map_coordinates_of_a_cell).

## In GeoStack

**jejjohnson/functax** (Core), read.
- [`from_pixel`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/geometry/_affine.py#L111) in `src/functax/_src/geometry/_affine.py`
- [`to_pixel`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/geometry/_affine.py#L56) in `src/functax/_src/geometry/_affine.py`
- [`pixel_centres`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/geometry/_affine.py#L258) in `src/functax/_src/geometry/_affine.py`

How the code differs from this entry:
Both settle the convention the entry warns about: whole numbers are pixel centres.

**jejjohnson/geotoolz** (GeoStack), read.
- [`pixel_coords`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-array/src/geoarray/_src/geometry.py#L739) in `packages/geotoolz-array/src/geoarray/_src/geometry.py`

How the code differs from this entry:
Both settle the convention the entry warns about: whole numbers are pixel centres.

## Other notations

```tex
x = a c + b r + x_0
y = d c + e r + y_0
```

```rasterio
x, y = rasterio.transform.xy(transform, rows, cols, offset='center')
```
