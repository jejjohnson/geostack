# hash_lookup

Also called: hash join, dictionary lookup.

Taught in: data structures (chapter 12), databases (chapter 11).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory, at rest.

Verb: `matching`.
Rung: primitive.
Layer: general.

Find the record stored under a key by computing where it must be; done for every row of one table against another, it is a join on equal keys.

## What the name hides

That equal keys must hash equally: two floats that print the same, or two strings that differ in case, are different keys.
That the order of what comes back means nothing.
And that the constant time is an average, which a poor hash destroys.
As a join it matches on equality only, a missing key matches nothing, and the table that is hashed must fit in memory.

## In maths

```text
slot(k) = h(k) mod m
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `keys` | ({element}) | `1` |
| input | `queries` | ({query}) | `1` |
| output | `partner` | ({query}) | `1` |

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `exact_key_match` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `2*n + 2*m` | illustrative |
| memory | `3*n` | illustrative |
| accuracy | `0.0` | illustrative |

## Other notations

```tex
['i = h(k) \\bmod m', 'A \\bowtie B = \\{ (a, b) : a.k = b.k \\}']
```

```python
table = {key: row for row, key in enumerate(keys)}; partner = [table.get(q) for q in queries]
```

```sql
SELECT * FROM a JOIN b USING (key)
```

```pandas
a.merge(b, on='key', how='inner')
```
