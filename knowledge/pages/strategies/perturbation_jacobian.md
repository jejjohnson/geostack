# perturbation_jacobian

Also called: Jacobian by finite perturbation, emission sensitivity matrix.

Verb: `observe`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Build the matrix of how each observation responds to each unknown by running the forward model once with each unknown raised by a unit, and once without.

## What the name hides

One forward run per unknown, which sets the cost and so the number of unknowns.
That the response is linear, so one perturbation per unknown is the whole Jacobian; for methane over weeks it is.
The forward model's own transport error, which stays in every column.

## In maths

```text
K_ij = ∂y_i/∂x_j ≈ (F(x + δ e_j)_i − F(x)_i) / δ
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `locations` | (obs, coord) | `{length}` |
| output | `jacobian` | (obs, {unknown}) | `{signal} / ({rate})` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `linear_response_matrix` | `forward_model_available` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `E*R` | derived: one forward run of R operations for each of the E perturbed state elements; the run at the prior is left out |
| memory | `M*E` | derived: the M by E Jacobian |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `blur_a_simulated_scene`, clause `blur_by_point_spread`: wrong answer (asked for same_weights_everywhere; it gives linear_response_matrix).
- `footprints_for_a_week_at_a_tower`, clause `compute_tower_footprints`: infeasible (declared time 100000 s is over the budget on its own).
- `footprints_for_a_year_at_four_towers`, clause `compute_tower_footprints`: infeasible (declared time 100000 s is over the budget on its own).
- `invert_basin_emissions`, clause `build_transport_jacobian`: admitted. It is in the plan selection chose.
- `model_heights_at_the_tracks`, clause `sample_model_at_tracks`: wrong answer (asked for exact_product; it gives linear_response_matrix).
- `plume_from_unit_sources`, clause `superpose_unit_plumes`: wrong answer (asked for sum_of_unit_responses; it gives linear_response_matrix).
- `radiance_at_instrument_resolution`, clause `convolve_with_line_shape`: wrong answer (asked for same_weights_everywhere; it gives linear_response_matrix).
- `smooth_an_sst_map`, clause `smooth_sst_map`: wrong answer (asked for same_weights_everywhere; it gives linear_response_matrix).

## In GeoStack

Searched for and not found.
Searched: plumax and radtrax, for "jacobian". plumax's coupled fit takes the Jacobian of its stacked prediction by forward-mode differentiation (a private helper of fit_diagnostics), and radtrax's instruments have Jacobian methods; no transport model is run once per unknown.

## Other notations

```tex
K_{ij} = \frac{\partial y_i}{\partial x_j} \approx \frac{F(\vect{x} + \delta \vect{e}_j)_i - F(\vect{x})_i}{\delta}
```

```numpy
jacobian = np.stack([(forward(prior + delta * unit[j]) - forward(prior)) / delta for j in range(n_state)], axis=1)
```

## Principles it rests on

- `linearisation`: A linear model of a nonlinear measurement holds only while the signal is small.

## Sources

- Varon et al. (2022), Geosci. Model Dev. 15, 5787–5805
