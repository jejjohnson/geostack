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

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `one_row_per_key` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n` | illustrative |
| memory | `2*n` | illustrative |
| accuracy | `0.0` | illustrative |

## In GeoStack

**jejjohnson/pipekit** (Core), read.
- [`Unique`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/operators/_seq.py#L357) in `packages/pipekit-ops/src/pipekit_ops/operators/_seq.py`

How the code differs from this entry:
It keeps the first occurrence of each key, in the order given; choosing the latest means sorting first.

## Other notations

```tex
i(g) = \mathrm{argmax}_{i : k_i = g} t_i
```

```sql
SELECT DISTINCT ON (key) * FROM t ORDER BY key, updated DESC
```

```pandas
t.sort_values('updated').drop_duplicates('key', keep='last')
```
