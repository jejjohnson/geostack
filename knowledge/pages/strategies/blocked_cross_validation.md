# blocked_cross_validation

Taught in: scientific ml (chapter 16), modelling (chapter 13).

Lives: in memory.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Estimate how a model will do on new data by holding out whole blocks, in space, in time or by site, and never single samples.

## What the name hides

The blocks, which must be at least as large as the reach of the correlation in the data; hold out random pixels of one scene and the score measures memory.
That the score answers for the kind of newness the blocks imitate and no other.

## In maths

```text
score = (1 / B) Σ_b L(model fitted without block b; block b)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `data` | (sample, feature) | `{value}` |
| input | `block` | (sample) | `1` |
| output | `score` | scalar | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `error_on_unseen_blocks` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `B*K*F` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (asked for invertible_covariance; it gives error_on_unseen_blocks).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives error_on_unseen_blocks).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives error_on_unseen_blocks).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives error_on_unseen_blocks).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives error_on_unseen_blocks).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance_per_frequency; it gives error_on_unseen_blocks).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives error_on_unseen_blocks).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives error_on_unseen_blocks).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives error_on_unseen_blocks).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (asked for agreement_beyond_chance; it gives error_on_unseen_blocks).
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives error_on_unseen_blocks).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives error_on_unseen_blocks).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: cross validation, k-fold, GroupKFold, block split, spatial split, holdout.

## Other notations

```tex
\text{score} = \frac{1}{B} \sum_{b=1}^{B} \mathcal{L}(\hat{\gvect{\theta}}_{-b}; \mathcal{D}_b)
```

```sklearn
scores = cross_val_score(model, features, targets, groups=block, cv=GroupKFold(n_splits=5))
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
