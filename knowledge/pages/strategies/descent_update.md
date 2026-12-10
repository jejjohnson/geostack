# descent_update

Taught in: numerical methods (chapter 25), operators (chapter 15).

Verb: `inversion`.
Rung: primitive.
Layer: general.

Move the candidate downhill along the gradient of the cost, by a quasi-Newton step.

## What the name hides

That the approximate inverse curvature is built from the last few gradients, so the first steps are poor, and that the length of each step comes from a line search, which evaluates the cost again.

## In maths

```text
x₀ ← x₀ − P ∇𝒥,  P ≈ (∇²𝒥)⁻¹
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `initial_state` | ({unknown}) | `{value}` |
| input | `gradient` | ({unknown}) | `1 / {value}` |
| output | `initial_state` | ({unknown}) | `{value}` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `N` | illustrative |
| memory | `N` | illustrative |

## Where it is used

A step of [`maximum_likelihood`](maximum_likelihood.md), [`variational_assimilation`](variational_assimilation.md).

## In GeoStack

**jejjohnson/vardax** (GeoML), read.
- [`OptimistixMinimiser`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/minimisers.py#L108) in `src/vardax/_src/minimisers.py`
- [`OptaxMinimiser`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/minimisers.py#L259) in `src/vardax/_src/minimisers.py`
- [`minimise`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/minimisers.py#L698) in `src/vardax/_src/minimisers.py`

How the code differs from this entry:
The default minimiser is BFGS from optimistix; a first-order optax minimiser is offered for large states.

## Other notations

```tex
\vect{x}_0 \leftarrow \vect{x}_0 - \mat{P} \nabla \mathcal{J}
\mat{P} \approx (\nabla^2 \mathcal{J})^{-1}
```

```scipy
result = optimize.minimize(cost, initial_state, jac=gradient, method="L-BFGS-B")
```
