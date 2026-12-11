# radix_sort

Taught in: algorithms (chapter 4).

Lives: in memory.

Verb: `ordering`.
Rung: algorithm.
Layer: general.

Put integer keys in order by sorting on one digit at a time, never comparing two keys.

## What the name hides

That the keys must be integers, or map to integers in a way that keeps their order: floats, negative numbers and strings each need their own mapping.
And that the work grows with the number of digits, so wide keys lose the advantage.

## In maths

```text
π = the stable sort on digit 1, then on digit 2, …, then on digit d
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `keys` | ({element}) | `1` |
| output | `order` | ({element}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `ordered_list` | `ascending_by_key` | `integer_keys` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `11.3*n` | measured, `numpy` notation, in `geobench/costs/first_batch.json` |
| memory | `3.25*n` | measured, `numpy` notation, in `geobench/costs/first_batch.json` |
| accuracy | `0.0` | derived: a sort moves the keys and computes nothing from them, so the order it returns is the exact order |

## Where it is used

- `find_dominant_tides`, clause `rank_tide_frequencies`: wrong answer (asked for largest_k; it gives ascending_by_key).
- `find_dominant_tides`, clause `rank_tides`: wrong answer (asked for largest_k; it gives ascending_by_key).
- `find_scenes_over_site`, clause `order_scenes_newest_first`: wrong answer (asked for descending_by_key; it gives ascending_by_key).
- `order_an_archive_along_a_curve`, clause `sort_scenes_by_key`: admitted. It is in the plan selection chose.
- `percentile_of_european_daily_maxima`, clause `percentile_of_daily_maxima`: wrong answer (asked for order_statistic; it gives ascending_by_key).
- `rank_facilities_by_unreported_methane`, clause `rank_facilities`: wrong answer (asked for descending_by_key; it gives ascending_by_key).
- `rerun_after_an_input_changes`, clause `order_stale_steps`: wrong answer (asked for dependencies_first; it gives ascending_by_key).
- `serve_the_most_urgent_scene`, clause `serve_next_scene`: wrong answer (asked for smallest_next; it gives ascending_by_key).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: radix, sort.
Pipekit's SortBy is the comparison sort of sort_by_key.

## Other notations

```tex
\pi_j = S_j(\pi_{j-1}), \text{ for } j = 1, \ldots, d
\pi = \pi_d
```

```numpy
np.argsort(keys.astype(np.uint16), kind='stable')
```
