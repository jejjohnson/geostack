# sparse_matvec

Taught in: data structures (chapter 7).

Lives: in memory.

Verb: `observe`, a kind of `transformation`.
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

## Where it is used

- `blur_a_simulated_scene`, clause `blur_by_point_spread`: wrong answer (asked for same_weights_everywhere; it gives exact_product).
- `footprints_for_a_week_at_a_tower`, clause `compute_tower_footprints`: wrong answer (asked for linear_response_matrix; it gives exact_product).
- `footprints_for_a_year_at_four_towers`, clause `compute_tower_footprints`: wrong answer (asked for linear_response_matrix; it gives exact_product).
- `invert_basin_emissions`, clause `build_transport_jacobian`: wrong answer (asked for linear_response_matrix; it gives exact_product).
- `model_heights_at_the_tracks`, clause `sample_model_at_tracks`: admitted. It is in the plan selection chose.
- `plume_from_unit_sources`, clause `superpose_unit_plumes`: wrong answer (asked for sum_of_unit_responses; it gives exact_product).
- `radiance_at_instrument_resolution`, clause `convolve_with_line_shape`: wrong answer (asked for same_weights_everywhere; it gives exact_product).
- `smooth_an_sst_map`, clause `smooth_sst_map`: wrong answer (asked for same_weights_everywhere; it gives exact_product).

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
