# blended_beta_plane_geostrophy

Also called: equatorial geostrophy.

Verb: `differentiate`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Geostrophy that holds across the equator: the f-plane form away from it, a form with the second derivative of height and the latitudinal change of f at it, blended with a weight that falls off over about two degrees.

## What the name hides

The width of the blend, fitted to drifters in the tropical Pacific and taken to hold elsewhere.
The second derivative needs a smoother map than the first, so the equatorial currents are noisier still.
And the wind-driven part is still left out.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`finite_difference_derivative`](finite_difference_derivative.md) | `differentiate` | Estimate a derivative on a grid from the difference between neighbouring values. |

## In maths

```text
u = W(φ) u_β + (1 − W(φ)) u_f,  u_β = −(g/β) ∂²η/∂y²,  W(φ) = exp(−(φ/φ₀)²)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `height` | (cell) | `{height}` |
| input | `height_variance` | (cell) | `{height}2` |
| output | `velocity` | (cell, axis) | `{speed}` |
| output | `velocity_variance` | (cell, axis) | `{speed}2` |

Settings: `gravity` = `9.81`, `blend_width_degrees` = `2.2`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `calibrated_interval_per_cell` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `40*N` | illustrative |
| memory | `6*N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `conservative_plume_tendency`, clause `conservative_advection_tendency`: wrong answer (asked for conserves_the_total; it gives calibrated_interval_per_cell).
- `derive_geostrophic_currents`, clause `derive_currents_from_sla`: admitted. A feasible plan uses it, but a faster one was chosen.
- `tracer_gradient_spectrally`, clause `tracer_gradient_on_periodic_channel`: wrong answer (asked for derivative_per_cell; it gives calibrated_interval_per_cell).
- `tune_an_analysis_by_its_hypergradient`, clause `hypergradient_of_the_analysis`: wrong answer (asked for gradient_through_a_minimiser; it gives calibrated_interval_per_cell).

## In GeoStack

Searched for and not found.
Searched: xrops (geotoolz) at the commit above, for "geostroph", "equator" and "beta". geostrophic_velocities takes a β-plane f but keeps the first-derivative form, which still divides by f; no second-derivative equatorial form and no blend.

## Other notations

```tex
u = W(\phi) u_\beta + (1 - W(\phi)) u_f
u_\beta = -\frac{g}{\beta} \frac{\partial^2 \eta}{\partial y^2}
```

```numpy
weight = np.exp(-(latitude / blend_width) ** 2)
u = weight * u_beta + (1 - weight) * u_f
```

## Principles it rests on

- `dynamical_balance`: A diagnostic relation between fields, such as geostrophy, holds only where the terms it drops are small, and fails where its leading term vanishes.
- `error_propagation`: The error of a product is dominated by its least certain factor.

## Sources

- Lagerloef et al. (1999), J. Geophys. Res. 104(C10), 23313–23326
