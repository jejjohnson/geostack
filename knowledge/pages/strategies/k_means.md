# k_means

Taught in: algorithms (chapter 9).

Lives: in memory.

Verb: `cluster`, a kind of `classification`.
Rung: algorithm.
Layer: general.

Split points into k groups by moving k centres until each point belongs to its nearest centre.

## What the name hides

The number k, which is given and not found.
The start, which changes the answer.
And the shape it assumes: round groups of similar size in the units of the coordinates, so a variable left unscaled decides the result.

## In maths

```text
min over labels z and centres μ of Σ_i ‖x_i − μ_{z_i}‖²
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `points` | ({element}, feature) | `{value}` |
| output | `label` | ({element}) | `1` |

Settings: `k` = `3`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `nearest_centre` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n*k` | illustrative |
| memory | `2*n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `climate_regions_of_stations`, clause `cluster_stations_by_climate`: admitted. It is in the plan selection chose.
- `group_detections_into_sources`, clause `cluster_plumes_into_sources`: wrong answer (asked for density_connected; it gives nearest_centre).
- `group_facilities_into_networks`, clause `group_by_pipelines`: wrong answer (asked for same_group; it gives nearest_centre).
- `river_systems_of_a_basin`, clause `group_reaches_into_systems`: wrong answer (asked for same_group; it gives nearest_centre).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`PixelwiseKMeans`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/learn/_src/operators.py#L366) in `packages/geotoolz-ops/src/geoops/learn/_src/operators.py`

How the code differs from this entry:
A wrapper that runs scikit-learn's k-means on the pixels of a GeoArray, each pixel a point in band space.

## Other notations

```tex
\min_{z, \gvect{\mu}} \sum_i \Vert \vect{x}_i - \gvect{\mu}_{z_i} \Vert_2^2
```

```scipy
centres, label = cluster.vq.kmeans2(points, k, minit='++', seed=0)
```

## Principles it rests on

- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.
