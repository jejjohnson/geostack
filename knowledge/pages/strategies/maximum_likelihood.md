# maximum_likelihood

Also called: MLE.

Taught in: scientific ml (chapter 8).

Verb: `fit_distribution`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

A name for a loop and one last step: move the parameters downhill on the negative log-likelihood until it stops falling, then read their error from its curvature.

## What the name hides

The distribution family and how its parameters depend on a covariate, which are settings.
That the error is a large-sample formula: the draws it returns come from the Gaussian its curvature gives.
And that for a heavy-tailed family the likelihood can have no maximum at all.

## Steps

The name stands for these steps, joined by `until`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`negative_log_likelihood`](negative_log_likelihood.md) | `accumulation` | One number for how badly a set of parameters explains a sample, under a chosen distribution family. |
| 2 | [`descent_update`](descent_update.md) | `inversion` | Move the candidate downhill along the gradient of the cost, by a quasi-Newton step. |
| 3 | [`laplace_covariance`](laplace_covariance.md) | `estimation` | Error covariance of an estimate, from the curvature of the cost at its minimum. |

## In maths

```text
θ̂ = argmin_θ 𝒥(θ),  𝒥(θ) = − Σ_i log p(x_i; θ, u_i);  Σ_θ ≈ (∇²𝒥(θ̂))⁻¹;  θ_k ~ 𝒩(θ̂, Σ_θ)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `sample` | ({sample}) | `{value}` |
| input | `covariate` | ({sample}) | `{covariate}` |
| output | `draws` | (draw, param) | `{parameter}` |

Settings: `family` = `gaussian`, `trend` = `none`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `best_estimate` | none |
| `distribution` | `calibrated_interval` | `asymptotic_regime` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `I*p*10*n` | illustrative |
| memory | `p*n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

A step of [`bootstrap_interval`](bootstrap_interval.md).

- `attribute_heatwave_to_warming`, clause `fit_maxima_against_warming`: wrong answer (needs asymptotic_regime = True; declared False).
- `estimate_heat_return_period`, clause `fit_annual_maxima`: wrong answer (needs asymptotic_regime = True; declared False).
- `estimate_heat_return_period`, clause `fit_threshold_excesses`: wrong answer (needs asymptotic_regime = True; declared False).
- `fit_many_stations_together`, clause `fit_hierarchical_gev`: wrong answer (asked for approximate_posterior; it gives best_estimate, calibrated_interval).

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`EnsembleMAP`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox/src/pyrox/inference/_ensemble.py#L246) in `packages/pyrox/src/pyrox/inference/_ensemble.py`

How the code differs from this entry:
It runs several optimisations of a NumPyro model from different starts and returns their best parameters.
It returns no draws; it was not checked whether it returns a covariance to draw from.

## Other notations

```tex
\hat{\gvect{\theta}} = \op{argmin}_{\gvect{\theta}} \mathcal{J}(\gvect{\theta})
\mathcal{J}(\gvect{\theta}) = - \sum_i \log p(x_i; \gvect{\theta}, u_i)
\gmat{\Sigma}_\theta \approx (\nabla^2 \mathcal{J}(\hat{\gvect{\theta}}))^{-1}
\gvect{\theta}^{(k)} \sim \mathcal{N}(\hat{\gvect{\theta}}, \gmat{\Sigma}_\theta)
```

```scipy
optimize.minimize(negative_log_likelihood, initial, args=(sample, covariate))
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
- `error_propagation`: The error of a product is dominated by its least certain factor.
