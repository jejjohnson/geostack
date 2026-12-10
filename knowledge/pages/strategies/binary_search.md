# binary_search

Taught in: algorithms (chapter 4).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `matching`.
Rung: primitive.
Layer: general.

Find where a value belongs in a sorted list by halving the range that can hold it.

## What the name hides

That the list is sorted and stays sorted: on unsorted input it returns a position and no error.
And which end of a run of equal values it lands on.

## In maths

```text
i(q) = min{ i : a_i ≥ q }
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `sorted_values` | ({element}) | `{value}` |
| input | `queries` | ({query}) | `{value}` |
| output | `position` | ({query}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `insertion_position` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*m` | illustrative |
| memory | `m` | illustrative |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: searchsorted, bisect, binary search.
Searchsorted is called inline in 33 files and is nobody's function.

## Other notations

```tex
i(q) = \min \{ i : a_i \ge q \}
```

```numpy
np.searchsorted(sorted_values, queries, side='left')
```
