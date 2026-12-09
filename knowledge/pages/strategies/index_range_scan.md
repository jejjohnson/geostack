# index_range_scan

Also called: B-tree scan.

Taught in: databases (chapter 15).

A seed: a course teaches it, and no sentence uses it yet.

Lives: at rest.

Verb: `select`, a kind of `filtering`.
Rung: algorithm.
Layer: general.

Fetch the rows whose key lies in a range by walking an ordered index, without reading the rest of the table.

## What the name hides

That it helps only when few rows match; past a few percent of the table, reading everything is faster and the planner will do that.
An index on two columns serves the first alone, not the second.
And every index is paid for at every write.

## In maths

```text
{ r : lo ≤ r.k ≤ hi }
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `key` | ({element}) | `{value}` |
| output | `rows` | ({hit}) | `1` |

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `key_in_range` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `20 + 2*H` | illustrative |
| memory | `H` | illustrative |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: range scan, b-tree.

## Other notations

```tex
\{ r : \text{lo} \le r.k \le \text{hi} \}
```

```sql
SELECT * FROM obs WHERE t BETWEEN :start AND :stop
```
