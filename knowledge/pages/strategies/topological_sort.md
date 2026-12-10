# topological_sort

Taught in: orchestration (chapter 12).

A seed: a course teaches it, and no sentence uses it yet.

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
