# cross_sectional_flux

Taught in: modelling (chapter 19).

Verb: `quantify_source`, a kind of `inversion`.
Rung: algorithm.
Layer: domain.

A name for two steps: integrate the column mass along lines across the plume, then turn the mean mass per length into a source rate with the wind speed.

## What the name hides

The same steady-plume assumption as the mass-enhancement method, with which it shares its last step.
It needs no plume length, and it needs the wind direction to place the lines.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`transect_integrals`](transect_integrals.md) | `integrate` | Integral of a field along each of several lines drawn across a direction. |
| 2 | [`steady_mass_balance`](steady_mass_balance.md) | `quantify_source` | Rate of a steady source from the mass found per unit length downstream and the speed that carries it away. |

## In maths

```text
λ_k = ∫ Ω(x_k, y) dy;  Q = U · mean_k λ_k
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `column_mass` | (cell) | `kg m-2` |
| input | `mask` | (cell) | `1` |
| input | `wind_speed` | scalar | `m s-1` |
| input | `wind_direction` | scalar | `degree` |
| output | `flux` | scalar | `kg s-1` |

Settings: `transects` = `10`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `best_estimate` | `wind_direction_known` = True |
| `distribution` | `calibrated_interval` | `wind_direction_known` = True, `wind_uncertainty_declared` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `10*P` | illustrative |
| memory | `2.14*P` | measured, `numpy` notation, in `geobench/costs/second_batch.json` |
| accuracy | `0.20` | illustrative |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `permian_point_source_v1` | referee | matched_filter → scale_by_constant → threshold_mask → cross_sectional_flux | relative error -0.18 to -0.06 over 8 seeds | `evidence/geobench/permian_point_source_v1.json` |

## Where it is used

- `estimate_methane_flux`, clause `quantify_flux`: admitted. It is in the plan selection chose.
- `invert_basin_emissions`, clause `invert_emissions_analytically`: wrong answer (asked for calibrated_interval_per_cell; it gives best_estimate, calibrated_interval).

## In GeoStack

**jejjohnson/plumax** (GeoModels), run.
- [`CrossSectionalFlux`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/geo/_src/plume.py#L926) in `src/plumax/geo/_src/plume.py`
- [`cross_plume_transects`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/geo/_src/transects.py#L90) in `src/plumax/geo/_src/transects.py`
- [`transect_moments`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/geo/_src/transects.py#L224) in `src/plumax/geo/_src/transects.py`

Run by the bench on `permian_point_source_v1` (referee rung), calling CrossSectionalFlux; what it found is in `evidence/geobench/geostack/permian_point_source_v1.json`.

How the code differs from this entry:
The code reads the column along each line by interpolation, so the result does not depend on how the wind is oriented to the pixel grid.
It returns one flux per transect, and leaves the mean to the caller: a flat profile of flux against distance is its check that the plume is steady.

## Other notations

```tex
\lambda_k = \int \Omega(x_k, y) \mathrm{d}y
Q = \frac{U}{K} \sum_{k=1}^{K} \lambda_k
```

```numpy
line_density = (column_mass * mask).sum(axis=1) * cell_size
flux = wind_speed * line_density.mean()
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
- `error_propagation`: The error of a product is dominated by its least certain factor.
- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## Sources

- Varon et al. (2018), Atmos. Meas. Tech. 11, 5673–5686
