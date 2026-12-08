# matched_filter

Taught in: operators (chapter 1).

Verb: `retrieve`, a kind of `inversion`.
Rung: algorithm.
Layer: general.

A name for two steps: estimate the background's mean and covariance from the samples themselves, then fit the amount of a known signature against that background.

## What the name hides

Where the background statistics come from.
Here they come from the same samples that hold the signal, so most samples must be free of it.
Signal left in the mean is subtracted from every estimate.
Signal left in the covariance costs nothing if it is unrelated to the background, and a fixed fraction of every estimate, weak or strong, if the signal sits over one kind of background more than another.

## Steps

The name stands for these steps, joined by `given`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`sample_mean_covariance`](sample_mean_covariance.md) | `estimate_statistics` | Mean and covariance of a set of samples, taken as an estimate of the population they come from. |
| 2 | [`linear_amplitude_fit`](linear_amplitude_fit.md) | `retrieve` | Amount of a known signature in each sample, by least squares weighted with a given background covariance. |

## In maths

```text
μ_y, Σ_y = mean and covariance of the samples;  α̂ = (y − μ_y)ᵀ Σ_y⁻¹ t / (tᵀ Σ_y⁻¹ t)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `samples` | (cell, channel) | `{signal}` |
| input | `target` | (channel) | `{signal} / {amount}` |
| output | `amount` | (cell) | `{amount}` |

Settings: `ridge` = `0.0`, `background_passes` = `3`.

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `physical_units_per_cell` | `linear_regime` = True, `background_fraction` = {'min': 0.5} |
| `distribution` | `calibrated_interval` | `linear_regime` = True, `background_fraction` = {'min': 0.5}, `noise` = gaussian |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `P*C**2 + C**3 + 2*P*C` | illustrative |
| memory | `P*C + C**2` | illustrative |
| accuracy | `0.10` | illustrative |

## Where it is used

- `detect_methane_plume`, clause `retrieve_column`: admitted. It is in the plan selection chose.
- `estimate_methane_flux`, clause `retrieve_column`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/radtrax** (GeoModels), read.
- [`ColumnEnhancement`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/geo/matched_filter.py#L1289) in `src/radtrax/geo/matched_filter.py`
- [`ApplyClusterMF`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/geo/matched_filter.py#L823) in `src/radtrax/geo/matched_filter.py`
- [`ApplyAdaptiveMF`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/geo/matched_filter.py#L911) in `src/radtrax/geo/matched_filter.py`

How the code differs from this entry:
The code already keeps the steps apart: ColumnEnhancement chains a mean estimator, a covariance estimator, a target builder and the filter.
It defaults to a median mean and a Ledoit–Wolf covariance, and it builds the target from a forward model.
Its docstring describes a single background estimate, with no repeated passes.
It also has two other answers to "where does the background come from": one background per cluster of pixels, and one per local window.

## Other notations

```numpy
((y - mu) @ solve(Sigma, t)) / (t @ solve(Sigma, t))
```

```tex
['\\hat{\\alpha} = \\frac{\\vect{t}^\\top \\gmat{\\Sigma}_y^{-1} (\\vect{y} - \\gvect{\\mu}_y)}{\\vect{t}^\\top \\gmat{\\Sigma}_y^{-1} \\vect{t}}']
```

## Concepts it rests on

- `background_statistics`: A mean and covariance estimated from the data are only valid if most of the data carries no signal.
- `linearisation`: A linear model of a nonlinear measurement holds only while the signal is small.

## Sources

- Thompson et al. (2015), Atmos. Meas. Tech. 8, 4383–4397
