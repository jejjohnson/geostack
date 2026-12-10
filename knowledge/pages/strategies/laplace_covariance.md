# laplace_covariance

Taught in: scientific ml (chapter 11).

Verb: `estimation`.
Rung: primitive.
Layer: general.

Error covariance of an estimate, from the curvature of the cost at its minimum.

## What the name hides

That it is exact only for a Gaussian, and good only when the sample is large: with few data the cost is not a parabola around its minimum.

## In maths

```text
Σ ≈ (∇²𝒥)⁻¹ at the minimum;  for a least-squares misfit, (Jᵀ Σ_ε⁻¹ J + Σ_x⁻¹)⁻¹ with J = ∂ŷ / ∂x₀
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `analysis` | ({unknown}) | `{value}` |
| output | `variance` | ({unknown}) | `{value}2` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `Kp*Kc*2*T*F*N` | illustrative |
| memory | `T*N` | illustrative |

## Where it is used

A step of [`maximum_likelihood`](maximum_likelihood.md), [`variational_assimilation_laplace`](variational_assimilation_laplace.md).

## In GeoStack

**jejjohnson/vardax** (GeoML), read.
- [`LaplaceCovariance`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/posterior/laplace.py#L27) in `src/vardax/_src/posterior/laplace.py`
- [`GaussNewtonHessian`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/posterior/gauss_newton.py#L21) in `src/vardax/_src/posterior/gauss_newton.py`

How the code differs from this entry:
It returns the covariance as a lazy operator applied by conjugate gradients, not as a variance per cell.

## Other notations

```tex
\gmat{\Sigma}_{x \mid y} \approx (\nabla^2 \mathcal{J}(\vect{x}_0^\star))^{-1}
\gmat{\Sigma}_{x \mid y} \approx (\mat{J}^\top \gmat{\Sigma}_\varepsilon^{-1} \mat{J} + \gmat{\Sigma}_x^{-1})^{-1}
\mat{J} = \frac{\partial \hat{\vect{y}}}{\partial \vect{x}_0}
```

```jax
hessian = jax.hessian(cost)(analysis)
covariance = jnp.linalg.inv(hessian)
```
