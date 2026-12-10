# sort_merge_join

Taught in: databases (chapter 11).

A seed: a course teaches it, and no sentence uses it yet.

Lives: at rest.

Verb: `matching`.
Rung: algorithm.
Layer: general.

Pair the rows of two tables that share a key, by sorting both on the key and walking down them together.

## What the name hides

That it pays when the inputs are already sorted or the result must be; otherwise the two sorts are the cost.
Unlike a hash join it also serves ranges, which is how as-of and interval joins are built.

## In maths

```text
A ⋈ B = { (a, b) : a.k = b.k }, read off two sorted lists in one pass
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `left_key` | ({left}) | `1` |
| input | `right_key` | ({right}) | `1` |
| output | `partner` | ({left}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `equal_keys` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*nl + 20*nr` | illustrative |
| memory | `nl + nr` | illustrative |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: merge join, merge_ordered.

## Other notations

```tex
A \bowtie B = \{ (a, b) : a.k = b.k \}
```

```pandas
pd.merge_ordered(a, b, on='key', how='inner')
```

```sql
SELECT * FROM a JOIN b ON a.key = b.key ORDER BY a.key
```
