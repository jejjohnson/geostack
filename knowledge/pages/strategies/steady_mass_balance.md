# steady_mass_balance

Verb: `quantify_source`, a kind of `inversion`.
Rung: primitive.
Layer: general.

Rate of a steady source from the mass found per unit length downstream and the speed that carries it away.

## What the name hides

That the mass and the length must cover the same stretch of plume.
A steady plume holds Q / U of mass per metre everywhere along itself, so over the full length of the mask the estimate is the true rate times the fraction of the plume's mass that the mask holds.

## In maths

```text
Q = U λ,  λ = m / L
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `mass` | scalar | `kg` |
| input | `length` | scalar | `m` |
| input | `speed` | scalar | `m s-1` |
| output | `rate` | scalar | `kg s-1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `best_estimate` | none |
| `distribution` | `calibrated_interval` | `wind_uncertainty_declared` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | illustrative |
| memory | `1` | illustrative |
| accuracy | `data_dependent` |  |

## Where it is used

A step of [`cross_sectional_flux`](cross_sectional_flux.md), [`ime_flux`](ime_flux.md).

- `estimate_methane_flux`, clause `quantify_flux`: unbound (no binding from the clause's nouns to its contract).
- `invert_basin_emissions`, clause `invert_emissions_analytically`: wrong answer (asked for calibrated_interval_per_cell; it gives best_estimate, calibrated_interval).

## In GeoStack

**jejjohnson/plumax** (GeoModels), read.
- [`IMEEstimate`](https://github.com/jejjohnson/plumax/blob/2a337fc68a48c6e2b15ed0570c6f9c4aafc48276/src/plumax/geo/_src/plume.py#L802) in `src/plumax/geo/_src/plume.py`
- [`CrossSectionalFlux`](https://github.com/jejjohnson/plumax/blob/2a337fc68a48c6e2b15ed0570c6f9c4aafc48276/src/plumax/geo/_src/plume.py#L926) in `src/plumax/geo/_src/plume.py`

How the code differs from this entry:
The balance is written twice, once inside each operator, and is not a function of its own.
The knowledge base says the two methods share this step; the code does not share it.

## Other notations

```tex
\lambda = \frac{m}{L}
Q = U \lambda
```

```numpy
speed * mass / length
```

## Principles it rests on

- `error_propagation`: The error of a product is dominated by its least certain factor.
- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.
