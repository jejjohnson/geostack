# deduplicate_by_key

Taught in: databases (chapter 19).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory, at rest.

Verb: `select`, a kind of `filtering`.
Rung: primitive.
Layer: general.

Keep one row for each key and drop the repeats.

## What the name hides

Which one is kept, the first, the last or the best by some column.
Rows equal on the key can differ elsewhere, so dropping is a decision about which to believe.
Keys that differ by rounding or spelling are not repeats to it.

## In maths

```text
for each key g, keep argmax_{i : k_i = g} t_i
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `key` | ({element}) | `1` |
| input | `updated` | ({element}) | `{time}` |
| output | `kept` | ({group}) | `1` |

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `one_row_per_key` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `20*n` | illustrative |
| memory | `2*n` | illustrative |
| accuracy | `0.0` | illustrative |

## Other notations

```tex
['i(g) = \\mathrm{argmax}_{i : k_i = g} t_i']
```

```sql
SELECT DISTINCT ON (key) * FROM t ORDER BY key, updated DESC
```

```pandas
t.sort_values('updated').drop_duplicates('key', keep='last')
```
