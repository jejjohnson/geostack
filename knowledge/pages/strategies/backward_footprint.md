# backward_footprint

Also called: receptor-oriented Jacobian, adjoint Jacobian, influence function.

Taught in: operators (chapter 6), operators (chapter 7).

Lives: in memory.

Verb: `observe`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Build the matrix of how each observation responds to each unknown one observation at a time: run the model backwards from the observation, by its adjoint or by releasing particles back in time, and read off its sensitivity to every unknown at once.

## What the name hides

One backward run per observation, so it pays when observations are few and unknowns many, and the perturbation Jacobian pays in the opposite case.
That a backward model exists: an adjoint is as much code as the model, while a particle model runs backwards by reversing time.
And that the response is linear, so one run per row is the whole row.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`adjoint_gradient`](adjoint_gradient.md) | `transformation` | The gradient of the misfit with respect to the initial state, carried back through the model. |

## In maths

```text
K_{i·} = ∂y_i/∂x = (∂F_i/∂x)ᵀ, one backward run from observation i
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `locations` | (obs, coord) | `{length}` |
| output | `jacobian` | (obs, {unknown}) | `{signal} / ({rate})` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `linear_response_matrix` | `adjoint_available` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `M*R` | illustrative |
| memory | `M*E` | derived: the M by E Jacobian |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `blur_a_simulated_scene`, clause `blur_by_point_spread`: wrong answer (asked for same_weights_everywhere; it gives linear_response_matrix).
- `footprints_for_a_week_at_a_tower`, clause `compute_tower_footprints`: admitted. It is in the plan selection chose.
- `footprints_for_a_year_at_four_towers`, clause `compute_tower_footprints`: infeasible (declared time 350400 s is over the budget on its own).
- `invert_basin_emissions`, clause `build_transport_jacobian`: undetermined (needs adjoint_available, which the sentence does not declare).
- `model_heights_at_the_tracks`, clause `sample_model_at_tracks`: wrong answer (asked for exact_product; it gives linear_response_matrix).
- `plume_from_unit_sources`, clause `superpose_unit_plumes`: wrong answer (asked for sum_of_unit_responses; it gives linear_response_matrix).
- `radiance_at_instrument_resolution`, clause `convolve_with_line_shape`: wrong answer (asked for same_weights_everywhere; it gives linear_response_matrix).
- `smooth_an_sst_map`, clause `smooth_sst_map`: wrong answer (asked for same_weights_everywhere; it gives linear_response_matrix).

## In GeoStack

**jejjohnson/plumax** (GeoModels), read.
- [`compute_footprint`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/lagrangian/_src/footprint.py#L200) in `src/plumax/lagrangian/_src/footprint.py`

How the code differs from this entry:
One receptor's surface footprint by releasing particles backwards in a boundary layer, in s m² kg⁻¹; the matrix of every receptor is stacked by ensemble_footprints, and nothing runs a model's adjoint.

## Other notations

```tex
\mat{K}_{i \cdot} = \left( \frac{\partial F_i}{\partial \vect{x}} \right)^\top
```

```jax
jacobian = jax.vmap(lambda i: jax.grad(lambda x: forward(x)[i])(prior))(jnp.arange(n_obs))
```

## Principles it rests on

- `linearisation`: A linear model of a nonlinear measurement holds only while the signal is small.

## Sources

- Lin et al. (2003), J. Geophys. Res. 108(D16), 4493
