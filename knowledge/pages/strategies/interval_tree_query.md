# interval_tree_query

Taught in: data structures (chapter 13).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `matching`.
Rung: algorithm.
Layer: general.

Find every stored interval that overlaps a given one, without checking them all.

## What the name hides

Whether the ends are included, which decides if two intervals that only touch overlap.
And that the saving comes from the answer being small: a query that overlaps most intervals costs as much as a scan.

## In maths

```text
{ i : a_i ≤ q_hi and b_i ≥ q_lo }
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `start` | ({element}) | `{time}` |
| input | `end` | ({element}) | `{time}` |
| output | `overlapping` | ({hit}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `overlaps_the_query` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n + 20*m` | illustrative |
| memory | `3*n` | illustrative |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: interval, overlaps.

## Other notations

```tex
\{ i : a_i \le q_\text{hi} \text{ and } b_i \ge q_\text{lo} \}
```

```pandas
pd.IntervalIndex.from_arrays(start, end, closed='both').overlaps(pd.Interval(lo, hi, closed='both'))
```
