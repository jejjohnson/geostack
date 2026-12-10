# elementwise_difference

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Subtract one collection from another, element by element.

## What the name hides

That the two are aligned on the same elements and in the same units.

## In maths

```text
d_i = a_i − b_i
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `minuend` | ({element}) | `{value}` |
| input | `subtrahend` | ({element}) | `{value}` |
| output | `difference` | ({element}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `difference_per_element` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `rank_facilities_by_unreported_methane`, clause `compute_excess_over_reported`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: Not searched for as a function: it is the subtraction of two arrays, which NumPy, JAX and xarray provide and no library of the stack wraps.

## Other notations

```tex
d_i = a_i - b_i
```

```numpy
minuend - subtrahend
```

## Principles it rests on

- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.
