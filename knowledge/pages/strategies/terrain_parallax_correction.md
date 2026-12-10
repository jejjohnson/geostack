# terrain_parallax_correction

Also called: orthorectification shift.

Taught in: geospatial (chapter 10).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `transformation`.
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
