# dijkstra_shortest_path

Taught in: algorithms (chapter 7).

A seed: a course teaches it, and no sentence uses it yet.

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
