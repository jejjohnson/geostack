# quickselect

Taught in: algorithms (chapter 4).

Lives: in memory.

Verb: `ordering`.
Rung: algorithm.
Layer: general.

Find the k-th smallest value of a collection without sorting the rest.

## What the name hides

That the pivot is drawn at random, so the linear time is an average and an unlucky run is quadratic.
And that it leaves the values on either side of the answer in no order.

## In maths

```text
x_(k) = the value with k − 1 values at or below it
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({element}) | `{value}` |
| output | `kth` | scalar | `{value}` |

Settings: `k` = `1`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `order_statistic` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `find_dominant_tides`, clause `rank_tide_frequencies`: wrong answer (asked for largest_k; it gives order_statistic).
- `find_dominant_tides`, clause `rank_tides`: wrong answer (asked for largest_k; it gives order_statistic).
- `find_scenes_over_site`, clause `order_scenes_newest_first`: wrong answer (asked for descending_by_key; it gives order_statistic).
- `order_an_archive_along_a_curve`, clause `sort_scenes_by_key`: wrong answer (asked for ascending_by_key; it gives order_statistic).
- `percentile_of_european_daily_maxima`, clause `percentile_of_daily_maxima`: admitted. It is in the plan selection chose.
- `rank_facilities_by_unreported_methane`, clause `rank_facilities`: wrong answer (asked for descending_by_key; it gives order_statistic).
- `rerun_after_an_input_changes`, clause `order_stale_steps`: wrong answer (asked for dependencies_first; it gives order_statistic).
- `serve_the_most_urgent_scene`, clause `serve_next_scene`: wrong answer (asked for smallest_next; it gives order_statistic).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: quickselect, partition, kth, order statistic.

## Other notations

```tex
x_{(k)} = \min \{ x : \vert \{ i : x_i \le x \} \vert \ge k \}
```

```numpy
np.partition(values, k - 1)[k - 1]
```
