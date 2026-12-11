# heap_select

Also called: priority queue.

Taught in: data structures (chapter 14).

Lives: in memory.

Verb: `ordering`.
Rung: primitive.
Layer: general.

Keep a collection so that its smallest element can always be taken next, while new elements keep arriving.

## What the name hides

That only the smallest is cheap to reach: the rest are in no order.
And that elements of equal priority come out in no promised order unless a counter is added to the key.

## In maths

```text
pop returns min_i k_i; push and pop each move one element along one path of the tree
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `priority` | ({element}) | `{value}` |
| output | `next` | scalar | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `ordered_list` | `smallest_next` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `find_dominant_tides`, clause `rank_tide_frequencies`: wrong answer (asked for largest_k; it gives smallest_next).
- `find_dominant_tides`, clause `rank_tides`: wrong answer (asked for largest_k; it gives smallest_next).
- `find_scenes_over_site`, clause `order_scenes_newest_first`: wrong answer (asked for descending_by_key; it gives smallest_next).
- `order_an_archive_along_a_curve`, clause `sort_scenes_by_key`: wrong answer (asked for ascending_by_key; it gives smallest_next).
- `percentile_of_european_daily_maxima`, clause `percentile_of_daily_maxima`: wrong answer (asked for order_statistic; it gives smallest_next).
- `rank_facilities_by_unreported_methane`, clause `rank_facilities`: wrong answer (asked for descending_by_key; it gives smallest_next).
- `rerun_after_an_input_changes`, clause `order_stale_steps`: wrong answer (asked for dependencies_first; it gives smallest_next).
- `serve_the_most_urgent_scene`, clause `serve_next_scene`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: heap, priority queue.
Heapq is called inline in geoops' labels.

## Other notations

```tex
\op{pop}() = \min_i k_i
\text{cost of a push or a pop} = O(\log n)
```

```python
priority, item = heapq.heappop(heap)  # after heapq.heappush(heap, (priority, item))
```
