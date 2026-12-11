# topological_sort

Taught in: orchestration (chapter 12).

Lives: in memory.

Verb: `ordering`.
Rung: algorithm.
Layer: general.

Put the tasks of a workflow in an order in which every task comes after the tasks it needs.

## What the name hides

That there is usually more than one valid order, and which comes out is an accident of storage unless ties are broken on purpose.
And that an order exists only when nothing depends on itself: a cycle is an error to report, not to resolve.

## In maths

```text
an order π with π(u) < π(v) for every edge u → v
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `depends_on` | ({edge}, end) | `1` |
| output | `order` | ({node}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `ordered_list` | `dependencies_first` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4*N + 4*M` | illustrative |
| memory | `2*N` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `find_dominant_tides`, clause `rank_tide_frequencies`: wrong answer (asked for largest_k; it gives dependencies_first).
- `find_dominant_tides`, clause `rank_tides`: wrong answer (asked for largest_k; it gives dependencies_first).
- `find_scenes_over_site`, clause `order_scenes_newest_first`: wrong answer (asked for descending_by_key; it gives dependencies_first).
- `order_an_archive_along_a_curve`, clause `sort_scenes_by_key`: wrong answer (asked for ascending_by_key; it gives dependencies_first).
- `percentile_of_european_daily_maxima`, clause `percentile_of_daily_maxima`: wrong answer (asked for order_statistic; it gives dependencies_first).
- `rank_facilities_by_unreported_methane`, clause `rank_facilities`: wrong answer (asked for descending_by_key; it gives dependencies_first).
- `rerun_after_an_input_changes`, clause `order_stale_steps`: admitted. It is in the plan selection chose.
- `serve_the_most_urgent_scene`, clause `serve_next_scene`: wrong answer (asked for smallest_next; it gives dependencies_first).

## In GeoStack

**jejjohnson/pipekit** (Core), read.
- [`_topological_sort`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/core/_graph.py#L170) in `packages/pipekit-ops/src/pipekit_ops/core/_graph.py`

How the code differs from this entry:
It is a private method of the pipeline graph, used to order its nodes before running them, not a public function.

## Other notations

```tex
\pi(u) < \pi(v) \text{ for every edge } u \to v
```

```python
order = list(graphlib.TopologicalSorter(depends_on).static_order())
```
