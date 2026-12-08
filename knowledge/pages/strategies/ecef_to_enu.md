# ecef_to_enu

Taught in: geospatial (chapter 7).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `transformation`.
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

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `local_tangent_coordinates` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `12*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Other notations

```tex
['\\vect{e} = \\mat{R}(\\lambda_0, \\varphi_0) (\\vect{x} - \\vect{x}_0)']
```

```numpy
enu = (position - origin) @ rotation.T
```
