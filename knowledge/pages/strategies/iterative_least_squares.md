# iterative_least_squares

Taught in: numerical methods (chapter 25).

Verb: `retrieve`, a kind of `inversion`.
Rung: algorithm.
Layer: general.

A name for a loop of three steps: compute what the instrument would see of the current state, compute how that changes with the state, and solve the linearised problem for the next state; repeat until the fit stops improving.

## What the name hides

Which forward model, where the first guess comes from, and when to stop.
Without a prior term it also assumes the measurement alone pins the state down, which fails when different states give the same measurement.

## Steps

The name stands for these steps, joined by `until`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`observation_operator`](observation_operator.md) | `observe` | What the instruments would have measured if the state were the model's. |
| 2 | [`forward_jacobian`](forward_jacobian.md) | `transformation` | How much each predicted measurement changes per unit change of each state element. |
| 3 | [`gauss_newton_update`](gauss_newton_update.md) | `inversion` | Solve the linearised least-squares problem for the next state. |

## In maths

```text
x ← x + (Jᵀ Σ_ε⁻¹ J)⁻¹ Jᵀ Σ_ε⁻¹ (y − h(x)),  J = ∂h / ∂x
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `samples` | (cell, channel) | `{signal}` |
| output | `amount` | (cell) | `{amount}` |

Settings: `max_iterations` = `10`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `physical_units_per_cell` | `forward_model_available` = True |
| `distribution` | `calibrated_interval` | `forward_model_available` = True, `noise` = gaussian |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `P*K*(F + C*S**2)` | illustrative |
| memory | `P*C + C*S` | illustrative |
| accuracy | `0.05` | illustrative |

## Where it is used

- `detect_methane_plume`, clause `retrieve_column`: infeasible (declared time 4810 s is over the budget on its own).
- `estimate_methane_flux`, clause `retrieve_column`: infeasible (declared time 4810 s is over the budget on its own).

## In GeoStack

**jejjohnson/radtrax** (GeoModels), read.
- [`run_gauss_newton`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/retrieval/var3d/solve.py#L103) in `src/radtrax/retrieval/var3d/solve.py`
- [`run_lbfgs`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/retrieval/var3d/solve.py#L76) in `src/radtrax/retrieval/var3d/solve.py`
- [`build_cost_x`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/retrieval/var3d/cost.py#L89) in `src/radtrax/retrieval/var3d/cost.py`

How the code differs from this entry:
The code is a 3D-Var: the cost has a background term with a covariance, which the entry's plain least squares does not.
It also offers LBFGS and a dual solve in observation space.

## Other notations

```tex
\vect{x} \leftarrow \vect{x} + (\mat{J}^\top \gmat{\Sigma}_\varepsilon^{-1} \mat{J})^{-1} \mat{J}^\top \gmat{\Sigma}_\varepsilon^{-1} (\vect{y} - h(\vect{x}))
\mat{J} = \frac{\partial h}{\partial \vect{x}}
```

```scipy
result = optimize.least_squares(residual, initial_state, method="lm")
```

## Principles it rests on

- `linearisation`: A linear model of a nonlinear measurement holds only while the signal is small.
- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.
