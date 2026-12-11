# density_clustering

Also called: DBSCAN.

Taught in: algorithms (chapter 9).

Lives: in memory.

Verb: `cluster`, a kind of `classification`.
Rung: algorithm.
Layer: general.

Group the points that lie in crowded regions, and leave the points in sparse regions without a label.

## What the name hides

Two numbers, the radius and how many neighbours make a crowd, which together define what a cluster is.
One radius for the whole set, so groups of different density cannot both be found.
A point on a border goes to whichever group reaches it first.

## In maths

```text
x_i is a core point when |{ j : ‖x_i − x_j‖ ≤ ε }| ≥ m; a cluster is a set of connected core points and their neighbours
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `points` | ({element}, coord) | `{length}` |
| output | `label` | ({element}) | `1` |

Settings: `radius` = `500.0`, `min_neighbours` = `5`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `density_connected` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `40*n` | illustrative |
| memory | `4*n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `climate_regions_of_stations`, clause `cluster_stations_by_climate`: wrong answer (asked for nearest_centre; it gives density_connected).
- `group_detections_into_sources`, clause `cluster_plumes_into_sources`: admitted. It is in the plan selection chose.
- `group_facilities_into_networks`, clause `group_by_pipelines`: wrong answer (asked for same_group; it gives density_connected).
- `river_systems_of_a_basin`, clause `group_reaches_into_systems`: wrong answer (asked for same_group; it gives density_connected).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: dbscan, density based.
Geoproducts reads Carbon Mapper sources that were clustered this way, and does not cluster.

## Other notations

```tex
\vert \{ j : \Vert \vect{x}_i - \vect{x}_j \Vert_2 \le \varepsilon \} \vert \ge m
```

```sklearn
label = DBSCAN(eps=radius, min_samples=min_neighbours).fit_predict(points)
```

## Sources

- Ester et al. (1996), Proc. KDD-96, 226–231
