# depth_first_search

Taught in: algorithms (chapter 7).

Lives: in memory.

Verb: `traversal`.
Rung: primitive.
Layer: general.

Visit the nodes of a graph by following one path as far as it goes before backing up.

## What the name hides

That the order depends on which neighbour is taken first, so the same graph stored in another order gives another answer.
And that the path it finds to a node is not a short one.

## In maths

```text
visit(v): mark v, then visit each unmarked neighbour of v in turn
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `start` | scalar | `1` |
| input | `edges` | ({edge}, end) | `1` |
| output | `order` | ({node}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `ordered_list` | `by_discovery` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4*N + 4*M` | illustrative |
| memory | `2*N` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `find_heatwave_events`, clause `join_into_heatwaves`: wrong answer (asked for one_group_per_connected_region; it gives by_discovery).
- `how_far_from_the_flood`, clause `distance_to_nearest_water`: wrong answer (asked for distance_to_nearest; it gives by_discovery).
- `list_upstream_facilities`, clause `list_upstream_by_hops`: wrong answer (asked for by_hops_from_start; it gives by_discovery).
- `reaches_below_a_dam`, clause `list_reaches_below_the_dam`: wrong answer (asked for by_hops_from_start; it gives by_discovery).
- `rerun_after_an_input_changes`, clause `find_stale_steps`: wrong answer (asked for downstream_of_a_change; it gives by_discovery).
- `track_ocean_eddies`, clause `label_eddies_each_day`: wrong answer (asked for one_group_per_connected_region; it gives by_discovery).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: depth first, dfs.

## Other notations

```tex
\op{visit}(v) = \op{mark}(v), \text{ then } \op{visit}(w) \text{ for each unmarked } w \in \mathcal{N}(v)
```

```scipy
order, parent = sparse.csgraph.depth_first_order(graph, start)
```
