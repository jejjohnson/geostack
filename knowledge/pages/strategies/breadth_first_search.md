# breadth_first_search

Also called: recursive query, transitive closure.

Taught in: algorithms (chapter 7), databases (chapter 10).

Lives: in memory, at rest.

Verb: `traversal`.
Rung: primitive.
Layer: general.

Visit the nodes of a graph in order of how many edges they are from the start; on a table of links it is a recursive query that finds everything reachable.

## What the name hides

That every edge counts the same: it finds the fewest hops, not the shortest length.
And that it holds the whole current frontier in memory, which can be most of the graph.
At rest, a loop in the links makes the query run for ever unless the rows already visited are remembered.

## In maths

```text
d(v) = the fewest edges on a path from s to v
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
| `ordered_list` | `by_hops_from_start` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4*N + 4*M` | illustrative |
| memory | `2*N` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `find_heatwave_events`, clause `join_into_heatwaves`: wrong answer (asked for one_group_per_connected_region; it gives by_hops_from_start).
- `how_far_from_the_flood`, clause `distance_to_nearest_water`: wrong answer (asked for distance_to_nearest; it gives by_hops_from_start).
- `list_upstream_facilities`, clause `list_upstream_by_hops`: admitted. It is in the plan selection chose.
- `reaches_below_a_dam`, clause `list_reaches_below_the_dam`: admitted. It is in the plan selection chose.
- `rerun_after_an_input_changes`, clause `find_stale_steps`: wrong answer (asked for downstream_of_a_change; it gives by_hops_from_start).
- `track_ocean_eddies`, clause `label_eddies_each_day`: wrong answer (asked for one_group_per_connected_region; it gives by_hops_from_start).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: breadth first, bfs.

## Other notations

```tex
d(v) = \min \{ k : \text{a path of } k \text{ edges joins } s \text{ to } v \}
```

```scipy
order, parent = sparse.csgraph.breadth_first_order(graph, start)
```

```sql
WITH RECURSIVE up(id) AS (SELECT :start UNION SELECT r.upstream FROM reaches r JOIN up ON r.id = up.id) SELECT id FROM up
```
