# sample_mean_covariance

Taught in: maths (chapter 8).

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: primitive.
Layer: general.

Mean and covariance of a set of samples, taken as an estimate of the population they come from.

## In maths

```text
μ_y = (1/N) Σ_i y_i,  Σ_y = (1/(N−1)) Σ_i (y_i − μ_y)(y_i − μ_y)ᵀ
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `samples` | (cell, channel) | `{signal}` |
| output | `mean` | (channel) | `{signal}` |
| output | `covariance` | (channel, channel) | `{signal}2` |

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `sample_statistics` | `background_fraction` = {'min': 0.5} |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `P*C**2` | illustrative |
| memory | `P*C + C**2` | illustrative |
| accuracy | `data_dependent` |  |

## Where it is used

A step of [`matched_filter`](matched_filter.md).

- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives sample_statistics).
- `estimate_sea_level_trend`, clause `fit_sea_level_trend`: wrong answer (asked for least_squared_misfit; it gives sample_statistics).
- `find_dominant_tides`, clause `fill_gauge_gaps`: wrong answer (asked for between_neighbours; it gives sample_statistics).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance_per_frequency; it gives sample_statistics).
- `find_dominant_tides`, clause `fit_tidal_harmonics`: wrong answer (asked for least_squared_misfit; it gives sample_statistics).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives sample_statistics).

## In GeoStack

**jejjohnson/radtrax** (GeoModels), run.
- [`estimate_mean`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/retrieval/matched_filter/background.py#L62) in `src/radtrax/retrieval/matched_filter/background.py`
- [`estimate_cov_empirical`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/retrieval/matched_filter/background.py#L139) in `src/radtrax/retrieval/matched_filter/background.py`
- [`estimate_cov_shrunk`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/retrieval/matched_filter/background.py#L169) in `src/radtrax/retrieval/matched_filter/background.py`
- [`estimate_cov_lowrank`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/retrieval/matched_filter/background.py#L299) in `src/radtrax/retrieval/matched_filter/background.py`
- [`EstimateMean`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/geo/matched_filter.py#L614) in `src/radtrax/geo/matched_filter.py`
- [`EstimateCovShrunk`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/geo/matched_filter.py#L684) in `src/radtrax/geo/matched_filter.py`

Run by the bench on `permian_point_source_v1`: the background of each of three passes; every variant behaves as expected.

How the code differs from this entry:
The code offers more than the entry describes.
The mean can be a median, a trimmed mean or a Huber estimate, and the covariance can be shrunk (Ledoit–Wolf, OAS) or low-rank plus a floor.
Each of those is a strategy of its own that the knowledge base does not have yet.

## Other notations

```tex
\gvect{\mu}_y = \frac{1}{N} \sum_i \vect{y}_i
\gmat{\Sigma}_y = \frac{1}{N - 1} \sum_i (\vect{y}_i - \gvect{\mu}_y)(\vect{y}_i - \gvect{\mu}_y)^\top
```

```numpy
mu = y.mean(axis=0)
Sigma = np.cov(y, rowvar=False)
```

## Concepts it rests on

- `background_statistics`: A mean and covariance estimated from the data are only valid if most of the data carries no signal.
