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

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `total_so_far` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## In GeoStack

**jejjohnson/integrix** (Core), read.
- [`cumulative`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/scan/_cumulative.py#L27) in `src/integrix/_src/scan/_cumulative.py`

How the code differs from this entry:
It is the running trapezoid integral, not the plain sum.

**jejjohnson/pipekit** (Core), read.
- [`cumreduce`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-array/src/pipekit_array/named/_reduce.py#L140) in `packages/pipekit-array/src/pipekit_array/named/_reduce.py`

How the code differs from this entry:
It takes any cumulative function by name, along a named dim.

## Other notations

```tex
S_i = \sum_{j \le i} x_j
```

```numpy
np.cumsum(values)
```

```sql
SELECT sum(value) OVER (ORDER BY t) FROM series
```
