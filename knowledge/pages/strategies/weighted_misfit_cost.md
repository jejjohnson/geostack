# weighted_misfit_cost

Taught in: modelling (chapter 6).

Verb: `accumulation`.
Rung: primitive.
Layer: general.

One number for how far a candidate is from the prior and from the observations, each weighted by its error covariance.

## What the name hides

The two covariances, of the prior and of the observations, which weigh one against the other: with a prior covariance that is too small, the observations are ignored.

## In maths

```text
𝒥(x₀) = ½ ‖x₀ − μ_x‖²_Σ_x⁻¹ + ½ Σ_t ‖y_t − ŷ_t‖²_Σ_ε⁻¹
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `initial_state` | (cell) | `{value}` |
| input | `predicted` | (obs) | `{signal}` |
| input | `observed` | (obs) | `{signal}` |
| output | `cost` | scalar | `1` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `N + M` | illustrative |
| memory | `N + M` | illustrative |

## Where it is used

A step of [`variational_assimilation`](variational_assimilation.md).

## In GeoStack

**jejjohnson/vardax** (GeoML), read.
- [`point_obs_cost`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/obs_operators/point.py#L62) in `src/vardax/_src/obs_operators/point.py`
- [`strong_variational_cost`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/costs.py#L397) in `src/vardax/_src/costs.py`

How the code differs from this entry:
The covariance-weighted cost is built inside StrongFourDVar.
The functions in costs.py are mean-square costs in the style of 4DVarNet, weighted by two scalars, not by covariances.

## Other notations

```tex
\mathcal{J}(\vect{x}_0) = \frac{1}{2} \Vert \vect{x}_0 - \gvect{\mu}_x \Vert^2_{\gmat{\Sigma}_x^{-1}} + \frac{1}{2} \sum_t \Vert \vect{y}_t - \hat{\vect{y}}_t \Vert^2_{\gmat{\Sigma}_\varepsilon^{-1}}
```

```numpy
prior = initial_state - prior_mean
misfit = observed - predicted
cost = 0.5 * prior @ prior_precision @ prior + 0.5 * misfit @ noise_precision @ misfit
```
