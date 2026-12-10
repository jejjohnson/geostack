# window_aggregate

Taught in: databases (chapter 13).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory, at rest.

Verb: `accumulation`.
Rung: primitive.
Layer: general.

For each row, reduce the rows near it in some order, and keep every row.

## What the name hides

The frame: which rows count as near, by number of rows or by distance in the key, and whether the current row is among them.
Where the series has gaps, a frame of seven rows is not seven days.

## In maths

```text
y_i = ⊕_{j ∈ W(i)} x_j, for the frame W(i) around row i
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({element}) | `{value}` |
| output | `reduced` | ({element}) | `{value}` |

Settings: `frame` = `7 days`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `one_value_per_row` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## In GeoStack

**jejjohnson/pipekit** (Core), read.
- [`window`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-array/src/pipekit_array/named/_window.py#L34) in `packages/pipekit-array/src/pipekit_array/named/_window.py`

How the code differs from this entry:
It builds the windows as a new last dim; the reduction over that dim is a second step.
Windows are counted in elements, not in key distance.

## Other notations

```tex
y_i = \bigoplus_{j \in W(i)} x_j
```

```pandas
series.rolling('7D').mean()
```

```sql
SELECT avg(value) OVER (PARTITION BY site ORDER BY t RANGE BETWEEN INTERVAL '6 days' PRECEDING AND CURRENT ROW) FROM series
```
