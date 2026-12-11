# geoid_height_correction

Taught in: geospatial (chapter 2).

Lives: in memory.

Verb: `convert_units`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Turn a height above the ellipsoid, as a satellite positioning system gives it, into a height above mean sea level by subtracting the geoid's height there.

## What the name hides

Which geoid model, and that models differ by decimetres to a metre.
That the two kinds of height can differ by up to about a hundred metres, so mixing them is not a small error.

## In maths

```text
H = h − N(λ, φ)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `ellipsoidal_height` | ({element}) | `m` |
| input | `geoid_height` | ({element}) | `m` |
| output | `orthometric_height` | ({element}) | `m` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `height_above_the_geoid` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `altimeter_times_on_tai`, clause `utc_to_tai`: wrong answer (asked for same_instant_on_a_uniform_scale; it gives height_above_the_geoid).
- `dimensionless_numbers_of_the_gulf_stream`, clause `dimensionless_numbers_of_the_stream`: wrong answer (asked for dimensionless_groups; it gives height_above_the_geoid).
- `estimate_methane_flux`, clause `convert_column_units`: wrong answer (asked for physical_units_per_cell; it gives height_above_the_geoid).
- `heights_above_the_geoid`, clause `subtract_geoid`: admitted. It is in the plan selection chose.
- `rank_facilities_by_unreported_methane`, clause `convert_rate_to_annual`: wrong answer (asked for physical_units_per_cell; it gives height_above_the_geoid).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`ToEllipsoidal`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/geom/_src/operators.py#L4143) in `packages/geotoolz-ops/src/geoops/geom/_src/operators.py`
- [`geoid_undulation`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/geom/_src/datum.py#L37) in `packages/geotoolz-ops/src/geoops/geom/_src/datum.py`

How the code differs from this entry:
The operator goes the other way, from a height above the geoid to one above the ellipsoid; geoid_undulation gives the geoid's height for both.

## Other notations

```tex
H = h - N(\lambda, \varphi)
```

```numpy
orthometric_height = ellipsoidal_height - geoid_height
```

## Principles it rests on

- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.
