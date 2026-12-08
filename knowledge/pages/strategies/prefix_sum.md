# prefix_sum

Also called: cumulative sum, running total.

Taught in: algorithms (chapter 12).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory, at rest.

Verb: `accumulation`.
Rung: primitive.
Layer: general.

The running total of a sequence: each output is the sum of everything up to it.

## What the name hides

That any window total is then one subtraction, which is the reason to build it.
And that the totals grow, so small values added late are lost to rounding in floats.

## In maths

```text
S_i = Σ_{j ≤ i} x_j
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({element}) | `{value}` |
| output | `running_total` | ({element}) | `{value}` |

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `total_so_far` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Other notations

```tex
['S_i = \\sum_{j \\le i} x_j']
```

```numpy
np.cumsum(values)
```

```sql
SELECT sum(value) OVER (ORDER BY t) FROM series
```
