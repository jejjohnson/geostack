# depth_first_search

Taught in: algorithms (chapter 7).

A seed: a course teaches it, and no sentence uses it yet.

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
