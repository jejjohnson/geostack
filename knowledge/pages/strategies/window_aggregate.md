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

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `one_value_per_row` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `4*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Other notations

```tex
['y_i = \\bigoplus_{j \\in W(i)} x_j']
```

```pandas
series.rolling('7D').mean()
```

```sql
SELECT avg(value) OVER (PARTITION BY site ORDER BY t RANGE BETWEEN INTERVAL '6 days' PRECEDING AND CURRENT ROW) FROM series
```
