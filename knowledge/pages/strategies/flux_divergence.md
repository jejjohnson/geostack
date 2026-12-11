# flux_divergence

Also called: finite-volume tendency.

Taught in: numerical methods (chapter 13), operators (chapter 2).

Lives: in memory.

Verb: `differentiate`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Change each cell by what crosses its faces, using one flux per face for the two cells that share it.

## What the name hides

That the total is kept to rounding whatever the scheme.
How the value at a face is found from the cells around it, which sets the order and whether the field stays positive: no linear rule does both beyond first order.
And the faces on the boundary.

## In maths

```text
∂c_i/∂t = −(1 / V_i) Σ_{faces f of i} F_f A_f
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{value}` |
| input | `velocity` | (face) | `m s-1` |
| output | `tendency` | (cell) | `{value} s-1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `conserves_the_total` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `10*P` | illustrative |
| memory | `3*P` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `conservative_plume_tendency`, clause `conservative_advection_tendency`: admitted. It is in the plan selection chose.
- `derive_geostrophic_currents`, clause `derive_currents_from_sla`: wrong answer (asked for calibrated_interval_per_cell; it gives conserves_the_total).
- `tracer_gradient_spectrally`, clause `tracer_gradient_on_periodic_channel`: wrong answer (asked for derivative_per_cell; it gives conserves_the_total).
- `tune_an_analysis_by_its_hypergradient`, clause `hypergradient_of_the_analysis`: wrong answer (asked for gradient_through_a_minimiser; it gives conserves_the_total).

## In GeoStack

**jejjohnson/gridax** (GeoNumerics), read.
- [`advect`](https://github.com/jejjohnson/gridax/blob/2cf8a41614a919467a82dcadf4097eed6cdce7ea/packages/gridax/src/gridax/_src/advection/advect.py#L46) in `packages/gridax/src/gridax/_src/advection/advect.py`

How the code differs from this entry:
Run in the operators course, chapter 2, at gridax 0.3.4, an earlier revision than this one.

**jejjohnson/plumax** (GeoModels), read.
- [`advection_tendency`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/les_fvm/_src/advection.py#L55) in `src/plumax/les_fvm/_src/advection.py`

## Other notations

```tex
\frac{\partial c_i}{\partial t} = -\frac{1}{V_i} \sum_{f \in \partial i} F_f A_f
```

```gridax
tendency = gridax.advect(field, u, v, grid, scheme=Upwind(1), bc=boundary)
```
