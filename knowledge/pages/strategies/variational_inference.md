# variational_inference

Also called: VI, ELBO maximisation.

Taught in: scientific ml (chapter 11).

Lives: in memory.

Verb: `fit_distribution`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Approximate a posterior by the member of a simple family that is closest to it, found by optimisation.

## What the name hides

The family, which the answer cannot leave: a Gaussian with independent parts reports no correlations because it has none to report.
The measure of closeness used makes the fit too narrow rather than too wide.
And that the optimiser reaching a plateau says nothing about how good the approximation is.

## In maths

```text
ν* = argmax_ν E_{q(z; ν)}[log p(y, z) − log q(z; ν)]
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `sample` | ({sample}) | `{value}` |
| input | `covariate` | ({sample}) | `{covariate}` |
| output | `draws` | (draw, param) | `{parameter}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `closest_in_the_family` | none |
| `distribution` | `approximate_posterior` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `K*n*F` | derived: K optimisation steps, each the model's log density over the n observations, F operations each |
| memory | `n` | derived: the n observations |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `attribute_heatwave_to_warming`, clause `fit_maxima_against_warming`: wrong answer (asked for calibrated_interval; it gives closest_in_the_family, approximate_posterior).
- `estimate_heat_return_period`, clause `fit_annual_maxima`: wrong answer (asked for calibrated_interval; it gives closest_in_the_family, approximate_posterior).
- `estimate_heat_return_period`, clause `fit_threshold_excesses`: wrong answer (asked for calibrated_interval; it gives closest_in_the_family, approximate_posterior).
- `fit_many_stations_together`, clause `fit_hierarchical_gev`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/gaussx** (Core), read.
- [`elbo`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-infer/src/gaussx_infer/_quadrature/_expectations.py#L321) in `packages/gaussx-infer/src/gaussx_infer/_quadrature/_expectations.py`
- [`variational_elbo_mc`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-infer/src/gaussx_infer/_gp/_elbo.py#L111) in `packages/gaussx-infer/src/gaussx_infer/_gp/_elbo.py`

How the code differs from this entry:
It evaluates the objective; the optimisation over the family is NumPyro's or the caller's.

**jejjohnson/pyrox** (GeoML), read.
- [`svgp_elbo`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-gp/src/pyrox_gp/_inference.py#L164) in `packages/pyrox-gp/src/pyrox_gp/_inference.py`

How the code differs from this entry:
It evaluates the objective; the optimisation over the family is NumPyro's or the caller's.

## Other notations

```tex
\gvect{\nu}^\star = \mathrm{argmax}_{\gvect{\nu}} \mathbb{E}_{q(\vect{z}; \gvect{\nu})} [ \log p(\vect{y}, \vect{z}) - \log q(\vect{z}; \gvect{\nu}) ]
```

```numpyro
svi_result = SVI(model, AutoNormal(model), optax_to_numpyro(optimiser), Trace_ELBO()).run(key, steps, observed)
```

## Principles it rests on

- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.
