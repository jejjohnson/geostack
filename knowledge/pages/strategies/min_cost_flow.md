# min_cost_flow

Taught in: algorithms (chapter 7).

Lives: in memory.

Verb: `flow`.
Rung: algorithm.
Layer: general.

Send a required amount through a network at the least total cost, within the capacity of each edge.

## What the name hides

That the cost of an edge is proportional to what flows on it.
A fixed cost for using an edge, or a cost that falls with volume, makes it a much harder problem.

## In maths

```text
min Σ_e c_e f_e,  with 0 ≤ f_e ≤ u_e and supply met at every node
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `edges` | ({edge}, end) | `1` |
| input | `capacity` | ({edge}) | `{rate}` |
| input | `unit_cost` | ({edge}) | `{cost}` |
| input | `supply` | ({node}) | `{rate}` |
| output | `flow` | ({edge}) | `{rate}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `plan` | `least_total_cost` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `M*N*20` | illustrative |
| memory | `4*M` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `plan_tomorrows_tasking`, clause `assign_slots_to_sites`: admitted. It is in the plan selection chose.
- `send_gliders_to_eddies`, clause `assign_gliders_to_eddies`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: min cost flow, transport plan, optimal transport.

## Other notations

```tex
\min \sum_e c_e f_e
0 \le f_e \le u_e
```

```networkx
flow = nx.min_cost_flow(graph)
```
