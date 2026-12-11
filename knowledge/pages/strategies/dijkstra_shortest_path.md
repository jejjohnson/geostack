# dijkstra_shortest_path

Taught in: algorithms (chapter 7).

Lives: in memory.

Verb: `traversal`.
Rung: algorithm.
Layer: general.

The cheapest route from one node to every other, when no edge has a negative cost.

## What the name hides

That no cost is negative; with one, the answer is wrong and nothing says so.
And what the cost is: length, time and resistance give different routes, and the route is only as good as the cost.

## In maths

```text
d(v) = min over paths from s to v of Σ_e w_e
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `edges` | ({edge}, end) | `1` |
| input | `cost` | ({edge}) | `{cost}` |
| output | `least_cost` | ({node}) | `{cost}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `least_total_cost` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*M + 20*N` | illustrative |
| memory | `3*N` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `find_heatwave_events`, clause `join_into_heatwaves`: wrong answer (asked for one_group_per_connected_region; it gives least_total_cost).
- `how_far_from_the_flood`, clause `distance_to_nearest_water`: wrong answer (asked for distance_to_nearest; it gives least_total_cost).
- `list_upstream_facilities`, clause `list_upstream_by_hops`: wrong answer (asked for by_hops_from_start; it gives least_total_cost).
- `reaches_below_a_dam`, clause `list_reaches_below_the_dam`: wrong answer (asked for by_hops_from_start; it gives least_total_cost).
- `rerun_after_an_input_changes`, clause `find_stale_steps`: wrong answer (asked for downstream_of_a_change; it gives least_total_cost).
- `track_ocean_eddies`, clause `label_eddies_each_day`: wrong answer (asked for one_group_per_connected_region; it gives least_total_cost).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: dijkstra, shortest path, least cost.
Scipy's shortest_path is called inside manipy's Isomap.

## Other notations

```tex
d(v) = \min_{\text{paths } s \to v} \sum_{e \in \text{path}} w_e
```

```scipy
cost = sparse.csgraph.dijkstra(graph, indices=start)
```

## Sources

- Dijkstra (1959), Numerische Mathematik 1, 269–271
