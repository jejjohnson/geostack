# union_find

Also called: disjoint sets.

Taught in: data structures (chapter 16).

Lives: in memory.

Verb: `cluster`, a kind of `classification`.
Rung: algorithm.
Layer: general.

Keep track of which elements belong together as pairs are joined one at a time, and say whether two are in the same group.

## What the name hides

That groups can only merge: there is no way to cut one.
And that the label of a group is whichever member happens to be its root, which means nothing and changes as groups merge.

## In maths

```text
find(a) = find(b) exactly when a and b have been joined, directly or through others
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `pairs` | ({pair}, end) | `1` |
| output | `group` | ({element}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `same_group` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `5*n + 5*M` | illustrative |
| memory | `2*n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `climate_regions_of_stations`, clause `cluster_stations_by_climate`: wrong answer (asked for nearest_centre; it gives same_group).
- `group_detections_into_sources`, clause `cluster_plumes_into_sources`: wrong answer (asked for density_connected; it gives same_group).
- `group_facilities_into_networks`, clause `group_by_pipelines`: admitted. It is in the plan selection chose.
- `river_systems_of_a_basin`, clause `group_reaches_into_systems`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: union find, disjoint set.

## Other notations

```tex
\op{find}(a) = \op{find}(b) \iff a \text{ and } b \text{ have been joined}
```

```scipy
count, group = sparse.csgraph.connected_components(graph_of_pairs, directed=False)
```
