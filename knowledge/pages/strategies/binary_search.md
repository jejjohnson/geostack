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

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `insertion_position` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `20*m` | illustrative |
| memory | `m` | illustrative |
| accuracy | `0.0` | illustrative |

## Other notations

```tex
['i(q) = \\min \\{ i : a_i \\ge q \\}']
```

```numpy
np.searchsorted(sorted_values, queries, side='left')
```
