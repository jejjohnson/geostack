# geodesic_distance

Taught in: geospatial (chapter 6).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `combine`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

The length of the shortest path between two points on the ellipsoid, and the direction it leaves in.

## What the name hides

That the sphere formula is wrong by up to half a percent, and the flat formula by far more away from its origin.
That the direction changes along the path, so the bearing there is not the bearing back turned around.

## In maths

```text
s₁₂, α₁ = the inverse geodesic problem on the ellipsoid (a, f) for (λ₁, φ₁) and (λ₂, φ₂)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `first` | ({element}, coord) | `degree` |
| input | `second` | ({element}, coord) | `degree` |
| output | `distance` | ({element}) | `m` |
| output | `azimuth` | ({element}) | `degree` |

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `shortest_path_on_the_ellipsoid` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `200*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Other notations

```pyproj
azimuth, back_azimuth, distance = Geod(ellps='WGS84').inv(lon1, lat1, lon2, lat2)
```

## Sources

- Karney (2013), J. Geod. 87, 43–55
