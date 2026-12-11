# posterior_sampling

Also called: MCMC, NUTS.

Taught in: scientific ml (chapter 11), algorithms (chapter 22).

Verb: `fit_distribution`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Draw many sets of parameters, each in proportion to how well it explains the sample and how plausible it was beforehand; their spread is the error.

## What the name hides

The priors, which matter most when the sample is small, the sampler and its tuning, and whether the chains have converged.

## Steps

The name stands for these steps, joined by `until`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`negative_log_likelihood`](negative_log_likelihood.md) | `accumulation` | One number for how badly a set of parameters explains a sample, under a chosen distribution family. |

## In maths

```text
θ_k ~ p(θ | x) ∝ p(θ) Π_i p(x_i; θ, u_i),  k = 1 … K
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `sample` | ({sample}) | `{value}` |
| input | `covariate` | ({sample}) | `{covariate}` |
| output | `draws` | (draw, param) | `{parameter}` |

Settings: `family` = `gaussian`, `trend` = `none`, `draws` = `4000`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `calibrated_interval` | none |
| `distribution` | `approximate_posterior` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `K*L*p*10*n` | illustrative |
| memory | `K*p + p*n` | derived: the K draws of p parameters, and the n by p data |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `attribute_heatwave_to_warming`, clause `fit_maxima_against_warming`: admitted. It is in the plan selection chose.
- `estimate_heat_return_period`, clause `fit_annual_maxima`: admitted. It is in the plan selection chose.
- `estimate_heat_return_period`, clause `fit_threshold_excesses`: admitted. It is in the plan selection chose.
- `fit_many_stations_together`, clause `fit_hierarchical_gev`: infeasible (declared time 336000 s is over the budget on its own).

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`GeneralizedExtremeValueDistribution`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/distributions/gevd.py#L41) in `packages/pyrox-xtreme/src/pyrox_xtreme/distributions/gevd.py`
- [`GeneralizedParetoDistribution`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/distributions/gpd.py#L33) in `packages/pyrox-xtreme/src/pyrox_xtreme/distributions/gpd.py`

How the code differs from this entry:
The library gives the two families as NumPyro distributions; the model that ties their parameters to a covariate and the sampler (NumPyro's NUTS) are the caller's.

## Other notations

```tex
\gvect{\theta}^{(k)} \sim p(\gvect{\theta} \mid \vect{x}) \propto p(\gvect{\theta}) \prod_i p(x_i; \gvect{\theta}, u_i)
```

```numpyro
MCMC(NUTS(model), num_warmup=1000, num_samples=4000).run(key, sample, covariate)
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
