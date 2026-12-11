# max_flow

Taught in: algorithms (chapter 7).

Lives: in memory.

Verb: `flow`.
Rung: algorithm.
Layer: general.

The most that can be sent from a source to a sink through a network whose edges have capacities.

## What the name hides

That what flows is conserved at every node in between, and capacities are hard limits; a network that leaks or stores is another problem.
The answer equals the capacity of the tightest cut, and the cut is often what was wanted.

## In maths

```text
max Σ_{e out of s} f_e,  with 0 ≤ f_e ≤ c_e and flow in = flow out at every other node
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `edges` | ({edge}, end) | `1` |
| input | `capacity` | ({edge}) | `{rate}` |
| output | `throughput` | scalar | `{rate}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `maximum_throughput` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `M*N` | illustrative |
| memory | `3*M` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `plan_tomorrows_tasking`, clause `assign_slots_to_sites`: wrong answer (asked for least_total_cost; it gives maximum_throughput).
- `send_gliders_to_eddies`, clause `assign_gliders_to_eddies`: wrong answer (asked for least_total_cost; it gives maximum_throughput).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: max flow, min cut, maximum_flow.

## Other notations

```tex
\max \sum_{e \in \delta^+(s)} f_e
0 \le f_e \le c_e
```

```scipy
sparse.csgraph.maximum_flow(capacity, source, sink).flow_value
```
