# logistic_regression

Also called: logit model, probability of detection curve.

Verb: `regress`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Fit the probability of a yes-or-no outcome as an S-shaped function of one predictor, from many outcomes at known values of it.

## What the name hides

The shape of the S, which is assumed (a logistic link, or a probit, or another), and that the fit on the predictor alone assumes every other condition that matters has been folded into it.
A fit by maximum likelihood with its large-sample error, which is poor where few outcomes sit, at the two ends of the curve.

## In maths

```text
P(detected | r) = 1 / (1 + exp(−(β₀ + β₁ log r)));  β̂ = argmax_β Σ_i [d_i log P(r_i) + (1 − d_i) log(1 − P(r_i))]
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `predictor` | ({sample}) | `{predictor}` |
| input | `outcome` | ({sample}) | `1` |
| output | `weights` | (param) | `one per parameter` |

Settings: `link` = `logistic`, `transform` = `log`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `function` | `probability_of_an_outcome` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `I*p*10*n` | illustrative |
| memory | `p*n` | derived: the n by p design matrix |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `estimate_detection_probability`, clause `fit_detection_curve`: admitted. It is in the plan selection chose.
- `estimate_sea_level_trend`, clause `fit_sea_level_trend`: wrong answer (asked for calibrated_interval; it gives probability_of_an_outcome).
- `find_dominant_tides`, clause `fit_tidal_harmonics`: wrong answer (asked for least_squared_misfit; it gives probability_of_an_outcome).
- `fit_a_background_model_by_minibatches`, clause `fit_background_model`: wrong answer (asked for least_squared_misfit; it gives probability_of_an_outcome).
- `heatwave_chance_by_soil_moisture`, clause `heatwave_chance_by_deficit`: admitted. A feasible plan uses it, but a faster one was chosen.

## In GeoStack

**jejjohnson/plumax** (GeoModels), read.
- [`LogisticPOD`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/population/_src/pod.py#L241) in `src/plumax/population/_src/pod.py`
- [`LogLogisticPOD`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/population/_src/pod.py#L296) in `src/plumax/population/_src/pod.py`
- [`run_mcmc`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/population/_src/fitting.py#L174) in `src/plumax/population/_src/fitting.py`

How the code differs from this entry:
A family of probability-of-detection models (logistic in the rate, log-logistic, probit, complementary log-log, several covariates) whose parameters are sampled with NumPyro, not fitted by maximum likelihood.

## Other notations

```tex
P(d = 1 \mid r) = \frac{1}{1 + \exp(-(\beta_0 + \beta_1 \log r))}
```

```statsmodels
weights = sm.Logit(outcome, sm.add_constant(np.log(predictor))).fit().params
```

## Principles it rests on

- `dimensionless_scaling`: When an outcome depends on several quantities only through their ratio, the ratio is the variable to fit on, and data from different conditions line up along it.
- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Conrad, Tyner and Johnson (2023), Remote Sens. Environ. 288, 113499: continuous probability-of-detection functions from controlled releases
