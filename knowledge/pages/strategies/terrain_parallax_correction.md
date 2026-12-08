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

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `ground_position` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `20*P` | illustrative |
| memory | `2*P` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Other notations

```tex
['\\Delta = h \\tan \\theta_v']
```

```numpy
shift = height * np.tan(np.deg2rad(view_zenith))
```

## Concepts it rests on

- `error_propagation`: The error of a product is dominated by its least certain factor.
