# radix_sort

Taught in: algorithms (chapter 4).

A seed: a course teaches it, and no sentence uses it yet.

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

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `ordered_list` | `ascending_by_key` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `8*n` | illustrative |
| memory | `2*n` | illustrative |
| accuracy | `0.0` | illustrative |

## Other notations

```numpy
np.argsort(keys.astype(np.uint16), kind='stable')
```
