# sort_by_key

Taught in: algorithms (chapter 4).

Verb: `ordering`.
Rung: primitive.
Layer: general.

Put the elements of a collection in order of a value each one carries, largest first.

## What the name hides

What happens to ties, and that an order says nothing about how far apart two neighbours are.

## In maths

```text
π = a permutation with k_π(1) ≥ k_π(2) ≥ … ≥ k_π(n)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `keys` | ({element}) | `{value}` |
| output | `order` | ({element}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `ordered_list` | `descending_by_key` | none |
| `ordered_list` | `ascending_by_key` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n` | illustrative |
| memory | `3.5*n` | measured, `numpy` notation, in `geobench/costs/first_batch.json` |
| accuracy | `0.0` | derived: a sort moves the keys and computes nothing from them, so the order it returns is the exact order |

## Where it is used

- `find_dominant_tides`, clause `rank_tide_frequencies`: wrong answer (asked for largest_k; it gives descending_by_key, ascending_by_key).
- `find_dominant_tides`, clause `rank_tides`: wrong answer (asked for largest_k; it gives descending_by_key, ascending_by_key).
- `find_scenes_over_site`, clause `order_scenes_newest_first`: admitted. It is in the plan selection chose.
- `order_an_archive_along_a_curve`, clause `sort_scenes_by_key`: admitted. A feasible plan uses it, but a faster one was chosen.
- `percentile_of_european_daily_maxima`, clause `percentile_of_daily_maxima`: wrong answer (asked for order_statistic; it gives descending_by_key, ascending_by_key).
- `rank_facilities_by_unreported_methane`, clause `rank_facilities`: admitted. It is in the plan selection chose.
- `rerun_after_an_input_changes`, clause `order_stale_steps`: wrong answer (asked for dependencies_first; it gives descending_by_key, ascending_by_key).
- `serve_the_most_urgent_scene`, clause `serve_next_scene`: wrong answer (asked for smallest_next; it gives descending_by_key, ascending_by_key).

## In GeoStack

**jejjohnson/pipekit** (Core), read.
- [`SortBy`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/operators/_seq.py#L419) in `packages/pipekit-ops/src/pipekit_ops/operators/_seq.py`

How the code differs from this entry:
It sorts a list of items by a key read from each item, ascending unless asked, and returns the items, not their order.

## Other notations

```tex
k_{\pi(i)} \ge k_{\pi(i+1)}, \text{ for } i = 1, \ldots, n - 1
```

```numpy
np.argsort(-keys, kind='stable')
```

```sql
SELECT id FROM t ORDER BY key DESC
```
