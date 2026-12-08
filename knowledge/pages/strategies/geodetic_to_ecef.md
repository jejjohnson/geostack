# geodetic_to_ecef

Taught in: geospatial (chapter 7).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `transformation`.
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

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `earth_centred_coordinates` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `30*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Other notations

```tex
['x = (N + h) \\cos \\varphi \\cos \\lambda', 'y = (N + h) \\cos \\varphi \\sin \\lambda', 'z = (N (1 - e^2) + h) \\sin \\varphi', 'N = \\frac{a}{\\sqrt{1 - e^2 \\sin^2 \\varphi}}']
```

```pyproj
x, y, z = Transformer.from_crs('EPSG:4979', 'EPSG:4978', always_xy=True).transform(lon, lat, height)
```
