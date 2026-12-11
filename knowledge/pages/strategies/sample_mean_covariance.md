# sample_mean_covariance

Taught in: maths (chapter 8).

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: primitive.
Layer: general.

Mean and covariance of a set of samples, taken as an estimate of the population they come from.

## What the name hides

That the covariance of p channels needs many more than p samples to be estimated well, and that a few samples holding the signal itself, a plume, bias the background they are meant to describe.

## In maths

```text
μ_y = (1/N) Σ_i y_i,  Σ_y = (1/(N−1)) Σ_i (y_i − μ_y)(y_i − μ_y)ᵀ
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `samples` | ({sample}, {feature}) | `{signal}` |
| output | `mean` | ({feature}) | `{signal}` |
| output | `covariance` | ({feature}, {feature}) | `{signal}2` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `sample_statistics` | `background_fraction` = {'min': 0.5} |
| `point_value` | `invertible_covariance` | `samples_per_feature` = {'min': 10} |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `P*C**2` | illustrative |
| memory | `P*C + C**2` | illustrative |
| accuracy | `data_dependent` |  |

## Where it is used

A step of [`matched_filter`](matched_filter.md).

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (needs samples_per_feature = {'min': 10}; declared 4.7).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (needs samples_per_feature = {'min': 10}; declared 0.25).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives sample_statistics, invertible_covariance).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives sample_statistics, invertible_covariance).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives sample_statistics, invertible_covariance).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance_per_frequency; it gives sample_statistics, invertible_covariance).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives sample_statistics, invertible_covariance).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives sample_statistics, invertible_covariance).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives sample_statistics, invertible_covariance).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (asked for agreement_beyond_chance; it gives sample_statistics, invertible_covariance).
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives sample_statistics, invertible_covariance).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives sample_statistics, invertible_covariance).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives sample_statistics, invertible_covariance).

## In GeoStack

**jejjohnson/radtrax** (GeoModels), run.
- [`estimate_mean`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/matched_filter/background.py#L62) in `src/radtrax/retrieval/matched_filter/background.py`
- [`estimate_cov_empirical`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/matched_filter/background.py#L139) in `src/radtrax/retrieval/matched_filter/background.py`
- [`estimate_cov_shrunk`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/matched_filter/background.py#L169) in `src/radtrax/retrieval/matched_filter/background.py`
- [`estimate_cov_lowrank`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/matched_filter/background.py#L299) in `src/radtrax/retrieval/matched_filter/background.py`
- [`EstimateMean`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/geo/matched_filter.py#L614) in `src/radtrax/geo/matched_filter.py`
- [`EstimateCovShrunk`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/geo/matched_filter.py#L684) in `src/radtrax/geo/matched_filter.py`

Run by the bench on `permian_point_source_v1` (referee rung), calling estimate_mean, estimate_cov_empirical; what it found is in `evidence/geobench/geostack/permian_point_source_v1.json`.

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

## Principles it rests on

- `background_statistics`: A mean and covariance estimated from the data are only valid if most of the data carries no signal.
