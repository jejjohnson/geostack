# variational_assimilation_laplace

Also called: 4D-Var with a Laplace posterior.

Taught in: numerical methods (chapter 27).

Verb: `assimilate`, a kind of `inversion`.
Rung: algorithm.
Layer: general.

A name for two steps: find the best initial state by variational assimilation, then read its error from the curvature of the misfit at that state.

## What the name hides

That the error is a Gaussian approximation around one best state: it is wrong when several different states fit the data, or when the errors are not Gaussian.
An ensemble of assimilations is the alternative there.
Getting a variance in every cell needs many solves with the curvature, which is what makes it costly.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`variational_assimilation`](variational_assimilation.md) | `assimilate` | A name for a loop of five steps: run a model forward, compute what the instruments would have seen, score the misfit, carry its gradient back through the model, and update the initial state; repeat until the misfit stops falling. |
| 2 | [`laplace_covariance`](laplace_covariance.md) | `estimation` | Error covariance of an estimate, from the curvature of the cost at its minimum. |

## In maths

```text
x₀⋆ = argmin 𝒥(x₀);  Σ_x|y ≈ (Jᵀ Σ_ε⁻¹ J + Σ_x⁻¹)⁻¹
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `obs_values` | (obs) | `{value}` |
| input | `obs_locations` | (obs, coord) | `{length}` |
| input | `grid_locations` | (cell, coord) | `{length}` |
| output | `mean` | (cell) | `{value}` |
| output | `variance` | (cell) | `{value}2` |

Settings: `max_iterations` = `50`, `probes` = `30`, `solver_iterations` = `200`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `calibrated_interval_per_cell` | `forward_model_available` = True, `prior_covariance_declared` = True, `noise` = gaussian |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*K*T*F*N + Kp*Kc*2*T*F*N` | illustrative |
| memory | `T*N` | derived: the trajectory of T states of N numbers, held for the adjoint |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `map_sea_surface_height`, clause `assimilate_sla`: infeasible (declared time 116160 s is over the budget on its own).
- `update_todays_sea_level_map`, clause `update_sla_with_todays_tracks`: admitted. A feasible plan uses it, but a faster one was chosen.

## In GeoStack

**jejjohnson/vardax** (GeoML), read.
- [`StrongFourDVar`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/models/strong_fourdvar.py#L45) in `src/vardax/_src/models/strong_fourdvar.py`
- [`LaplaceCovariance`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/posterior/laplace.py#L27) in `src/vardax/_src/posterior/laplace.py`

How the code differs from this entry:
LaplaceCovariance is the default posterior of StrongFourDVar, so the pairing is already the library's own.

## Other notations

```tex
\vect{x}_0^\star = \op{argmin}_{\vect{x}_0} \mathcal{J}(\vect{x}_0)
\gmat{\Sigma}_{x \mid y} \approx (\mat{J}^\top \gmat{\Sigma}_\varepsilon^{-1} \mat{J} + \gmat{\Sigma}_x^{-1})^{-1}
```

```jax
analysis = optimize.minimize(cost, background, jac=jax.grad(cost)).x
covariance = jnp.linalg.inv(jax.hessian(cost)(analysis))
```

## Principles it rests on

- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.
- `linearisation`: A linear model of a nonlinear measurement holds only while the signal is small.
- `error_propagation`: The error of a product is dominated by its least certain factor.
