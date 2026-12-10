# sparse_matvec

Taught in: data structures (chapter 7).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `transformation`.
Rung: primitive.
Layer: general.

Multiply a mostly-zero matrix by a vector, touching only the entries that are stored.

## What the name hides

The storage format, which decides what is fast: rows are quick in one, columns in another, and changing entries is slow in both.
And that an entry stored twice is added to itself.

## In maths

```text
y_i = Σ_{j ∈ nz(i)} A_ij x_j
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `vector` | ({column}) | `{value}` |
| output | `product` | ({row}) | `{signal}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `exact_product` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*Z` | illustrative |
| memory | `2*Z` | illustrative |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: sparse, bcoo, csr, spmv.
Sparse arrays are used inline in gridax's multigrid and xrops' regridding, and no function is the product.

## Other notations

```tex
y_i = \sum_{j \in \text{nz}(i)} A_{ij} x_j
```

```scipy
product = matrix @ vector  # matrix: sparse.csr_array
```
