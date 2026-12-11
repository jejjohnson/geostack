# top_k_selection

Taught in: algorithms (chapter 4).

Verb: `ordering`.
Rung: primitive.
Layer: general.

The k elements of a collection with the largest value, in order.

## What the name hides

That ties at the k-th place are broken by an order nobody chose, and that the k kept say nothing about how far they stand above the next one.

## In maths

```text
the first k of a permutation with k_π(1) ≥ k_π(2) ≥ …
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `keys` | ({element}) | `{value}` |
| output | `order` | ({kept}) | `1` |

Settings: `k` = `10`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `ordered_list` | `largest_k` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `3*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `find_dominant_tides`, clause `rank_tide_frequencies`: admitted. It is in the plan selection chose.
- `find_dominant_tides`, clause `rank_tides`: admitted. It is in the plan selection chose.
- `find_scenes_over_site`, clause `order_scenes_newest_first`: wrong answer (asked for descending_by_key; it gives largest_k).
- `order_an_archive_along_a_curve`, clause `sort_scenes_by_key`: wrong answer (asked for ascending_by_key; it gives largest_k).
- `percentile_of_european_daily_maxima`, clause `percentile_of_daily_maxima`: wrong answer (asked for order_statistic; it gives largest_k).
- `rank_facilities_by_unreported_methane`, clause `rank_facilities`: wrong answer (asked for descending_by_key; it gives largest_k).
- `rerun_after_an_input_changes`, clause `order_stale_steps`: wrong answer (asked for dependencies_first; it gives largest_k).
- `serve_the_most_urgent_scene`, clause `serve_next_scene`: wrong answer (asked for smallest_next; it gives largest_k).

## In GeoStack

**jejjohnson/pipekit** (Core), read.
- [`SortBy`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/operators/_seq.py#L419) in `packages/pipekit-ops/src/pipekit_ops/operators/_seq.py`
- [`Take`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/operators/_seq.py#L392) in `packages/pipekit-ops/src/pipekit_ops/operators/_seq.py`

How the code differs from this entry:
It is a full sort followed by taking the first k, on a list of items; there is no partial sort.

## Other notations

```tex
k_{\pi(i)} \ge k_{\pi(i+1)}, \text{ for } i = 1, \ldots, n - 1
\text{keep } \pi(1), \ldots, \pi(k)
```

```numpy
np.argpartition(-keys, k)[:k]
```

```sql
SELECT id FROM t ORDER BY key DESC LIMIT 10
```
