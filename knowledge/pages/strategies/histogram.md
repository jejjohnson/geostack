# histogram

Taught in: visualisation (chapter 7), maths (chapter 8).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory, at rest, distributed.

Verb: `accumulation`.
Rung: primitive.
Layer: general.

Count how many values fall in each of a set of bins.

## What the name hides

The bins: their width and where they start change the shape, and can make or hide a second peak.
A tail of rare values disappears on a linear count axis.
And counts in bins of unequal width must be divided by the width to be compared.

## In maths

```text
c_b = |{ i : e_b ≤ x_i < e_{b+1} }|
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({element}) | `{value}` |
| output | `counts` | ({bin}) | `1` |

Settings: `bins` = `50`.

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `cardinality` | `count_per_bin` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `20*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Other notations

```tex
['c_b = \\vert \\{ i : e_b \\le x_i < e_{b+1} \\} \\vert']
```

```numpy
counts, edges = np.histogram(values, bins=50)
```

```sql
SELECT width_bucket(value, 0, 100, 50) AS bin, count(*) FROM t GROUP BY bin
```
