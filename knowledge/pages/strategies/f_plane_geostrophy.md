# f_plane_geostrophy

Also called: geostrophic currents.

Verb: `differentiate`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Turn the slope of the sea surface into the surface current that balances it, with gravity and the Coriolis parameter at each latitude, and carry the error of the height through the same slope.

## What the name hides

That the flow is steady and the Coriolis force balances the pressure gradient, which leaves out the wind-driven part and anything faster than a few days.
The Coriolis parameter goes to zero at the equator, so the current blows up there.
The error of a slope is the error of two heights over the spacing, so a smooth map with a small error still has noisy currents.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`finite_difference_derivative`](finite_difference_derivative.md) | `differentiate` | Estimate a derivative on a grid from the difference between neighbouring values. |

## In maths

```text
u = −(g/f) ∂η/∂y,  v = (g/f) ∂η/∂x,  f = 2Ω sin φ;  σ²_u ≈ (g/f)² 2σ²_η / (2h)²
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `height` | (cell) | `{height}` |
| input | `height_variance` | (cell) | `{height}2` |
| output | `velocity` | (cell, axis) | `{speed}` |
| output | `velocity_variance` | (cell, axis) | `{speed}2` |

Settings: `gravity` = `9.81`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `calibrated_interval_per_cell` | `away_from_equator` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `10*N` | illustrative |
| memory | `5*N` | measured, `numpy` notation, in `geobench/costs/second_batch.json` |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `conservative_plume_tendency`, clause `conservative_advection_tendency`: wrong answer (asked for conserves_the_total; it gives calibrated_interval_per_cell).
- `derive_geostrophic_currents`, clause `derive_currents_from_sla`: admitted. It is in the plan selection chose.
- `tracer_gradient_spectrally`, clause `tracer_gradient_on_periodic_channel`: wrong answer (asked for derivative_per_cell; it gives calibrated_interval_per_cell).
- `tune_an_analysis_by_its_hypergradient`, clause `hypergradient_of_the_analysis`: wrong answer (asked for gradient_through_a_minimiser; it gives calibrated_interval_per_cell).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`geostrophic_velocities`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/ocn/_src/kinematics.py#L164) in `packages/xrtoolz-ops/src/xrops/ocn/_src/kinematics.py`

How the code differs from this entry:
No error is carried from the height to the current.
The Coriolis parameter is used wherever it is given, so nothing stops the division near the equator; an (f₀, β) tuple gives a β-plane f, not the equatorial form.

## Other notations

```tex
u = -\frac{g}{f} \frac{\partial \eta}{\partial y}, v = \frac{g}{f} \frac{\partial \eta}{\partial x}
```

```numpy
slope_y, slope_x = np.gradient(height, spacing_y, spacing_x)
u = -gravity / coriolis * slope_y
v = gravity / coriolis * slope_x
```

## Principles it rests on

- `dynamical_balance`: A diagnostic relation between fields, such as geostrophy, holds only where the terms it drops are small, and fails where its leading term vanishes.
- `error_propagation`: The error of a product is dominated by its least certain factor.

## Sources

- Lagerloef et al. (1999), J. Geophys. Res. 104(C10), 23313–23326
