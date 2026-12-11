# variational_assimilation

Also called: 4D-Var.

Taught in: numerical methods (chapter 27).

Verb: `assimilate`, a kind of `inversion`.
Rung: algorithm.
Layer: general.

A name for a loop of five steps: run a model forward, compute what the instruments would have seen, score the misfit, carry its gradient back through the model, and update the initial state; repeat until the misfit stops falling.

## What the name hides

Four choices: which dynamical model, which prior covariance Σ_x, how long the time window is, and which minimiser. "4D" counts three space dimensions and time; for a surface field it is two and time.
It also returns one best state and no error estimate.

## Steps

The name stands for these steps, joined by `until`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`model_trajectory`](model_trajectory.md) | `forecast` | The states a dynamical model passes through when started from a given initial state. |
| 2 | [`observation_operator`](observation_operator.md) | `observe` | What the instruments would have measured if the state were the model's. |
| 3 | [`weighted_misfit_cost`](weighted_misfit_cost.md) | `accumulation` | One number for how far a candidate is from the prior and from the observations, each weighted by its error covariance. |
| 4 | [`adjoint_gradient`](adjoint_gradient.md) | `transformation` | The gradient of the misfit with respect to the initial state, carried back through the model. |
| 5 | [`descent_update`](descent_update.md) | `inversion` | Move the candidate downhill along the gradient of the cost, by a quasi-Newton step. |

## In maths

```text
x₀⋆ = argmin 𝒥(x₀),  𝒥(x₀) = ½ ‖x₀ − μ_x‖²_Σ_x⁻¹ + ½ Σ_t ‖y_t − h(x_t)‖²_Σ_ε⁻¹,  x_t = f(x_{t−1})
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `obs_values` | (obs) | `{value}` |
| input | `obs_locations` | (obs, coord) | `{length}` |
| input | `grid_locations` | (cell, coord) | `{length}` |
| output | `mean` | (cell) | `{value}` |

Settings: `max_iterations` = `50`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `best_estimate_per_cell` | `forward_model_available` = True, `prior_covariance_declared` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*K*T*F*N` | illustrative |
| memory | `T*N` | illustrative |
| accuracy | `data_dependent` |  |

## Where it is used

A step of [`variational_assimilation_laplace`](variational_assimilation_laplace.md).

- `map_sea_surface_height`, clause `assimilate_sla`: wrong answer (asked for calibrated_interval_per_cell; it gives best_estimate_per_cell).
- `update_todays_sea_level_map`, clause `update_sla_with_todays_tracks`: wrong answer (asked for calibrated_interval_per_cell; it gives best_estimate_per_cell).

## In GeoStack

**jejjohnson/vardax** (GeoML), read.
- [`StrongFourDVar`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/models/strong_fourdvar.py#L45) in `src/vardax/_src/models/strong_fourdvar.py`
- [`IncrementalFourDVar`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/models/incremental_fourdvar.py#L176) in `src/vardax/_src/models/incremental_fourdvar.py`

How the code differs from this entry:
StrongFourDVar is the entry.
IncrementalFourDVar is a different loop (Gauss–Newton outside, conjugate gradients inside) and deserves its own entry.
There are also weak-constraint and reduced-basis forms.

## Other notations

```tex
\vect{x}_0^\star = \op{argmin}_{\vect{x}_0} \mathcal{J}(\vect{x}_0)
\mathcal{J}(\vect{x}_0) = \frac{1}{2} \Vert \vect{x}_0 - \gvect{\mu}_x \Vert^2_{\gmat{\Sigma}_x^{-1}} + \frac{1}{2} \sum_t \Vert \vect{y}_t - h(\vect{x}_t) \Vert^2_{\gmat{\Sigma}_\varepsilon^{-1}}
\vect{x}_t = f(\vect{x}_{t-1})
```

```scipy
analysis = optimize.minimize(cost, background, jac=jax.grad(cost), method="L-BFGS-B").x
```

## Principles it rests on

- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.
- `linearisation`: A linear model of a nonlinear measurement holds only while the signal is small.

## Sources

- Le Dimet and Talagrand (1986), Tellus A 38, 97–110
