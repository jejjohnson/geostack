# bootstrap_interval

Also called: nonparametric bootstrap.

Taught in: maths (chapter 8).

Verb: `fit_distribution`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

A name for a loop: draw a new sample from the sample, fit it, and repeat; the spread of the fits is the error.

## What the name hides

That drawing members at random treats them as interchangeable.
A sample with a trend is not, and needs its residuals resampled instead.

## Steps

The name stands for these steps, joined by `for_each`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`resample_with_replacement`](resample_with_replacement.md) | `simulation` | A new sample of the same size, drawn from the members of the sample with repeats allowed. |
| 2 | [`maximum_likelihood`](maximum_likelihood.md) | `fit_distribution` | A name for a loop and one last step: move the parameters downhill on the negative log-likelihood until it stops falling, then read their error from its curvature. |

## In maths

```text
θ_b = fit(x*_b),  b = 1 … B
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `sample` | ({sample}) | `{value}` |
| input | `covariate` | ({sample}) | `{covariate}` |
| output | `draws` | (draw, param) | `{parameter}` |

Settings: `family` = `gaussian`, `trend` = `none`, `resamples` = `1000`.

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `calibrated_interval` | `stationary` = True |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `B*I*p*10*n` | illustrative |
| memory | `B*p + p*n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `estimate_heat_return_period`, clause `fit_annual_maxima`: wrong answer (needs stationary = True; declared False).
- `estimate_heat_return_period`, clause `fit_threshold_excesses`: wrong answer (needs stationary = True; declared False).
- `estimate_sea_level_trend`, clause `fit_sea_level_trend`: wrong answer (asked for least_squared_misfit; it gives calibrated_interval).
- `find_dominant_tides`, clause `fill_gauge_gaps`: wrong answer (asked for between_neighbours; it gives calibrated_interval).
- `find_dominant_tides`, clause `fit_tidal_harmonics`: wrong answer (asked for least_squared_misfit; it gives calibrated_interval).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes of the stack (docs/api/capabilities*.md) for "bootstrap" (nothing) and "resampl" (resampling of images and grids only), and pyrox-xtreme at ef0ce2b.
Nothing resamples a sample to get an interval.

## Other notations

```scipy
stats.bootstrap((sample,), fit, n_resamples=1000)
```

## Concepts it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
