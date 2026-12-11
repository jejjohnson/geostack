# shrinkage_covariance

Also called: Ledoit–Wolf, shrunk covariance.

Taught in: operators (chapter 8).

Lives: in memory.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Estimate a covariance from few samples by pulling the sample covariance part of the way towards a scaled identity, by an amount estimated from the same samples.

## What the name hides

The target it shrinks towards, which is an assumption: a scaled identity treats every feature as equally noisy and uncorrelated.
That the amount is chosen to make the covariance close in a squared error, not to make its inverse good.
And that it biases the largest variances down and the smallest up.

## In maths

```text
Σ̂ = (1 − λ) S + λ (tr S / p) I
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
| `point_value` | `invertible_covariance` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*P*C**2` | illustrative |
| memory | `P*C + 2*C**2` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: admitted. It is in the plan selection chose.
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: admitted. It is in the plan selection chose.
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives invertible_covariance).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives invertible_covariance).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives invertible_covariance).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance_per_frequency; it gives invertible_covariance).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives invertible_covariance).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives invertible_covariance).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives invertible_covariance).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (asked for agreement_beyond_chance; it gives invertible_covariance).
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives invertible_covariance).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives invertible_covariance).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives invertible_covariance).

## In GeoStack

**jejjohnson/radtrax** (GeoModels), read.
- [`estimate_cov_shrunk`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/matched_filter/background.py#L169) in `src/radtrax/retrieval/matched_filter/background.py`
- [`shrink_covariance`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/matched_filter/background.py#L204) in `src/radtrax/retrieval/matched_filter/background.py`

How the code differs from this entry:
Ledoit–Wolf through scikit-learn or the oracle approximating shrinkage, inside the matched filter's background; the shrinkage itself is not in a lower layer.

## Other notations

```tex
\hat{\gmat{\Sigma}} = (1 - \lambda) \mat{S} + \lambda \frac{\op{tr} \mat{S}}{p} \mat{I}
```

```sklearn
covariance = LedoitWolf().fit(samples).covariance_
```

## Principles it rests on

- `background_statistics`: A mean and covariance estimated from the data are only valid if most of the data carries no signal.

## Sources

- Ledoit and Wolf (2004), J. Multivariate Anal. 88(2), 365–411
