# finite_difference_derivative

Taught in: numerical methods (chapter 12), maths (chapter 6), operators (chapter 2).

Lives: in memory.

Verb: `differentiate`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Estimate a derivative on a grid from the difference between neighbouring values.

## What the name hides

The order: one-sided differences err in proportion to the spacing and add a diffusion of their own; centred ones err with its square and ripple at sharp edges.
What is done at the boundary.
And that noise is amplified by one over the spacing.

## In maths

```text
∂f/∂x ≈ (f_{i+1} − f_{i−1}) / 2h
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{value}` |
| output | `derivative` | (cell) | `{value} / {length}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `second_order_in_the_spacing` | none |
| `point_value` | `derivative_per_cell` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1.24*P` | measured, `numpy` notation, in `geobench/costs/first_batch.json` |
| memory | `3*P` | measured, `numpy` notation, in `geobench/costs/first_batch.json` |
| accuracy | `data_dependent` | data dependent |

## Where it is used

A step of [`blended_beta_plane_geostrophy`](blended_beta_plane_geostrophy.md), [`f_plane_geostrophy`](f_plane_geostrophy.md).

- `conservative_plume_tendency`, clause `conservative_advection_tendency`: wrong answer (asked for conserves_the_total; it gives second_order_in_the_spacing, derivative_per_cell).
- `derive_geostrophic_currents`, clause `derive_currents_from_sla`: wrong answer (asked for calibrated_interval_per_cell; it gives second_order_in_the_spacing, derivative_per_cell).
- `tracer_gradient_spectrally`, clause `tracer_gradient_on_periodic_channel`: admitted. No plan with it is feasible: error 0.11 over 0.05.
- `tune_an_analysis_by_its_hypergradient`, clause `hypergradient_of_the_analysis`: wrong answer (asked for gradient_through_a_minimiser; it gives second_order_in_the_spacing, derivative_per_cell).

## In GeoStack

**jejjohnson/gridax** (GeoNumerics), read.
- [`gradient`](https://github.com/jejjohnson/gridax/blob/2cf8a41614a919467a82dcadf4097eed6cdce7ea/packages/gridax/src/gridax/_src/operators/calculus.py#L163) in `packages/gridax/src/gridax/_src/operators/calculus.py`
- [`difference`](https://github.com/jejjohnson/gridax/blob/2cf8a41614a919467a82dcadf4097eed6cdce7ea/packages/gridax/src/gridax/_src/operators/moves.py#L77) in `packages/gridax/src/gridax/_src/operators/moves.py`

How the code differs from this entry:
On a staggered grid the difference lands on the faces, so it is second order with a stencil of two cells and no centred stencil is needed.

## Other notations

```tex
\frac{\partial f}{\partial x} \approx \frac{f_{i+1} - f_{i-1}}{2h}
```

```numpy
derivative = np.gradient(field, spacing, edge_order=2)
```

## Sources

- Lagerloef et al. (1999), J. Geophys. Res. 104(C10), 23313–23326: centred differences of altimetric sea level for surface currents
