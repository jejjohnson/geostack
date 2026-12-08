# laplace_covariance

Verb: `estimation`.
Rung: primitive.
Layer: general.

Error covariance of an analysis, from the curvature of the misfit at its minimum.

## In maths

```text
Σ_x|y ≈ (Jᵀ Σ_ε⁻¹ J + Σ_x⁻¹)⁻¹,  J = ∂ŷ / ∂x₀ at the analysis
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `analysis` | (cell) | `{value}` |
| output | `variance` | (cell) | `{value}2` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `Kp*Kc*2*T*F*N` | illustrative |
| memory | `T*N` | illustrative |

## Where it is used

A step of [`variational_assimilation_laplace`](variational_assimilation_laplace.md).

## In GeoStack

**jejjohnson/vardax** (Core), read.
- [`LaplaceCovariance`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/posterior/laplace.py#L27) in `src/vardax/_src/posterior/laplace.py`
- [`GaussNewtonHessian`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/posterior/gauss_newton.py#L21) in `src/vardax/_src/posterior/gauss_newton.py`

How the code differs from this entry:
It returns the covariance as a lazy operator applied by conjugate gradients, not as a variance per cell.
