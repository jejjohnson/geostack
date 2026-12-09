# forward_jacobian

Taught in: operators (chapter 6), numerical methods (chapter 1).

Verb: `transformation`.
Rung: primitive.
Layer: general.

How much each predicted measurement changes per unit change of each state element.

## What the name hides

That it is the slope at one state only, so a non-linear model behaves differently far from that state, and that it costs one model run per element of the state by finite differences, or one forward pass per element by automatic differentiation.

## In maths

```text
J = ∂h / ∂x at the current state
```

## Contract

Not written yet: the entry names the step and nothing more.

## What it can answer

Nothing on its own: it is a step inside other methods.

## Where it is used

A step of [`iterative_least_squares`](iterative_least_squares.md).

## In GeoStack

**jejjohnson/vardax** (GeoML), read.
- [`obs_tangent`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/obs_operators/tangent.py#L11) in `src/vardax/_src/obs_operators/tangent.py`

How the code differs from this entry:
It returns the tangent-linear as an operator, not a matrix. radtrax builds a matched-filter target the same way (src/radtrax/retrieval/matched_filter/target.py, linear_target_from_obs, line 135).

## Other notations

```tex
\mat{J} = \frac{\partial h}{\partial \vect{x}}
```

```jax
jacobian = jax.jacfwd(observe)(state)
```
