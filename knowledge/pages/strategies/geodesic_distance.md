# geodesic_distance

Taught in: geospatial (chapter 6).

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

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `shortest_path_on_the_ellipsoid` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `200*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `drifters_from_their_eddy_centres`, clause `drifter_to_eddy_geodesics`: admitted. It is in the plan selection chose.
- `estimate_detection_probability`, clause `scale_rates_by_wind`: wrong answer (asked for ratio_per_element; it gives shortest_path_on_the_ellipsoid).
- `forecast_sea_level_anomaly`, clause `score_against_persistence`: wrong answer (asked for beats_reference; it gives shortest_path_on_the_ellipsoid).
- `map_flood_extent`, clause `difference_backscatter`: wrong answer (asked for difference_per_element; it gives shortest_path_on_the_ellipsoid).
- `rank_facilities_by_unreported_methane`, clause `compute_excess_over_reported`: wrong answer (asked for difference_per_element; it gives shortest_path_on_the_ellipsoid).
- `score_an_ssh_ensemble_forecast`, clause `score_ssh_ensemble`: wrong answer (asked for proper_score; it gives shortest_path_on_the_ellipsoid).

## In GeoStack

**jejjohnson/functax** (Core), read.
- [`geodesic_distance`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/geometry/_sphere.py#L245) in `src/functax/_src/geometry/_sphere.py`

How the code differs from this entry:
A great-circle distance on a sphere, which the entry says is wrong by up to half a percent; the problem on the ellipsoid is not solved.

**jejjohnson/geophysix** (GeoNumerics), read.
- [`great_circle_distance`](https://github.com/jejjohnson/geophysix/blob/fd978d0b1c163fe0af0cac6cad4f3ae6cb8cbeda/src/geophysix/_src/earth/distance.py#L20) in `src/geophysix/_src/earth/distance.py`

How the code differs from this entry:
A great-circle distance on a sphere, which the entry says is wrong by up to half a percent; the problem on the ellipsoid is not solved.

## Other notations

```tex
(s_{12}, \alpha_1) = \op{inverse}_{a, f}(\lambda_1, \varphi_1, \lambda_2, \varphi_2)
```

```pyproj
azimuth, back_azimuth, distance = Geod(ellps='WGS84').inv(lon1, lat1, lon2, lat2)
```

## Sources

- Karney (2013), J. Geod. 87, 43–55
