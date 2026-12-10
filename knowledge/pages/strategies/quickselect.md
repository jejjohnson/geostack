# quickselect

Taught in: algorithms (chapter 4).

A seed: a course teaches it, and no sentence uses it yet.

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
