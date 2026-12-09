# count_distinct_sketch

Also called: HyperLogLog.

Taught in: algorithms (chapter 23).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory, distributed.

Verb: `accumulation`.
Rung: algorithm.
Layer: general.

Estimate how many different values a stream holds, in a few kilobytes, from the longest run of leading zeros seen among their hashes.

## What the name hides

That the count is an estimate, good to a few percent set by the memory given.
That two sketches can be merged, which is why it is used.
And that it counts distinct values only: it cannot say which, or how often each came.

## In maths

```text
n̂ = α_m m² / Σ_j 2^(−M_j), with M_j the longest run seen in register j of m
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({element}) | `1` |
| output | `distinct` | scalar | `1` |

Settings: `registers` = `4096`.

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `cardinality` | `approximate_count` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `5*n` | illustrative |
| memory | `4096` | illustrative |
| accuracy | `0.02` | illustrative |

## Other notations

```tex
['\\hat{n} = \\alpha_m m^2 \\left( \\sum_{j=1}^{m} 2^{-M_j} \\right)^{-1}']
```

```sql
SELECT approx_count_distinct(id) FROM events
```

## Sources

- Flajolet et al. (2007), Proc. AofA, 137–156
