# adjoint_gradient

Taught in: numerical methods (chapter 26).

Verb: `transformation`.
Rung: primitive.
Layer: general.

The gradient of the misfit with respect to the initial state, carried back through the model.

## What the name hides

That it needs the adjoint of every step of the model, which is as much code as the model itself, or a model written in a framework that can differentiate it.
And that the whole trajectory is held for the backward pass, or recomputed in pieces from saved states.

## In maths

```text
∇𝒥 = Σ_x⁻¹ (x₀ − μ_x) − Σ_t J_f,tᵀ J_hᵀ Σ_ε⁻¹ (y_t − ŷ_t)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `trajectory` | (time, cell) | `{value}` |
| input | `residual` | (obs) | `{signal}` |
| output | `gradient` | (cell) | `1 / {value}` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `T*F*N` | illustrative |
| memory | `T*N` | illustrative |

## Where it is used

A step of [`backward_footprint`](backward_footprint.md), [`variational_assimilation`](variational_assimilation.md).

## In GeoStack

**jejjohnson/vardax** (GeoML), read.
- [`rollout`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/models/_rollout.py#L101) in `src/vardax/_src/models/_rollout.py`

How the code differs from this entry:
There is no hand-written adjoint model.
The gradient comes from reverse-mode automatic differentiation through the rollout, with jax.checkpoint to bound its memory.

## Other notations

```tex
\nabla \mathcal{J} = \gmat{\Sigma}_x^{-1} (\vect{x}_0 - \gvect{\mu}_x) - \sum_t \mat{J}_{f,t}^\top \mat{J}_h^\top \gmat{\Sigma}_\varepsilon^{-1} (\vect{y}_t - \hat{\vect{y}}_t)
```

```jax
gradient = jax.grad(cost)(initial_state)
```
