# incremental_recompute

Taught in: orchestration (chapter 13).

Lives: at rest.

Verb: `traversal`.
Rung: algorithm.
Layer: general.

After a change, rerun only the steps that depend on what changed, and reuse everything else.

## What the name hides

That every dependency is declared.
A step that reads a file or a setting it did not declare is not rerun when that changes, and its old output is kept as current.

## In maths

```text
stale = the changed nodes and every node a path leads to from one of them
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `depends_on` | ({edge}, end) | `1` |
| input | `changed` | ({node}) | `1` |
| output | `stale` | ({node}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `downstream_of_a_change` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4*N + 4*M` | illustrative |
| memory | `2*N` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `find_heatwave_events`, clause `join_into_heatwaves`: wrong answer (asked for one_group_per_connected_region; it gives downstream_of_a_change).
- `how_far_from_the_flood`, clause `distance_to_nearest_water`: wrong answer (asked for distance_to_nearest; it gives downstream_of_a_change).
- `list_upstream_facilities`, clause `list_upstream_by_hops`: wrong answer (asked for by_hops_from_start; it gives downstream_of_a_change).
- `reaches_below_a_dam`, clause `list_reaches_below_the_dam`: wrong answer (asked for by_hops_from_start; it gives downstream_of_a_change).
- `rerun_after_an_input_changes`, clause `find_stale_steps`: admitted. It is in the plan selection chose.
- `track_ocean_eddies`, clause `label_eddies_each_day`: wrong answer (asked for one_group_per_connected_region; it gives downstream_of_a_change).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: incremental, stale, invalidate.
The repository uses DVC for this, outside the stack.

## Other notations

```tex
\text{stale} = \{ v : \text{a path joins a changed node to } v \}
```

```networkx
stale = nx.descendants(graph, changed) | {changed}
```

```dvc
dvc repro
```
