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

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `calibrated_interval` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `K*L*p*10*n` | illustrative |
| memory | `K*p + p*n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `estimate_heat_return_period`, clause `fit_annual_maxima`: admitted. It is in the plan selection chose.
- `estimate_heat_return_period`, clause `fit_threshold_excesses`: admitted. It is in the plan selection chose.
- `estimate_sea_level_trend`, clause `fit_sea_level_trend`: wrong answer (asked for least_squared_misfit; it gives calibrated_interval).
- `find_dominant_tides`, clause `fill_gauge_gaps`: wrong answer (asked for between_neighbours; it gives calibrated_interval).
- `find_dominant_tides`, clause `fit_tidal_harmonics`: wrong answer (asked for least_squared_misfit; it gives calibrated_interval).

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`GeneralizedExtremeValueDistribution`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/distributions/gevd.py#L41) in `packages/pyrox-xtreme/src/pyrox_xtreme/distributions/gevd.py`
- [`GeneralizedParetoDistribution`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/distributions/gpd.py#L33) in `packages/pyrox-xtreme/src/pyrox_xtreme/distributions/gpd.py`

How the code differs from this entry:
The library gives the two families as NumPyro distributions; the model that ties their parameters to a covariate and the sampler (NumPyro's NUTS) are the caller's.

## Other notations

```numpyro
MCMC(NUTS(model), num_warmup=1000, num_samples=4000).run(key, sample, covariate)
```

## Concepts it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
