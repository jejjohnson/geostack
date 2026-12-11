# split_conformal_interval

Also called: conformal prediction.

Taught in: scientific ml (chapter 18).

Lives: in memory.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Wrap any predictor in an interval that covers the truth with a chosen frequency, sized from the predictor's errors on held-out data.

## What the name hides

That the held-out data and the new data are exchangeable; under a shift the frequency is lost with no sign.
The guarantee is on average over cases, not for each one.
And the width is one number for all inputs unless the errors are scaled first.

## In maths

```text
ŷ ± q, with q the ⌈(n + 1)(1 − α)⌉-th smallest of the held-out |y_i − ŷ_i|
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `predicted` | ({element}) | `{value}` |
| input | `calibration_errors` | (sample) | `{value}` |
| output | `lower` | ({element}) | `{value}` |
| output | `upper` | ({element}) | `{value}` |

Settings: `alpha` = `0.1`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `calibrated_interval` | `exchangeable` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n + 2*m` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (asked for invertible_covariance; it gives calibrated_interval).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives calibrated_interval).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: undetermined (needs exchangeable, which the sentence does not declare).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives calibrated_interval).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives calibrated_interval).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance_per_frequency; it gives calibrated_interval).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives calibrated_interval).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives calibrated_interval).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: admitted. It is in the plan selection chose.
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (asked for agreement_beyond_chance; it gives calibrated_interval).
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives calibrated_interval).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives calibrated_interval).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives calibrated_interval).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: conformal.
Xrops' ensemble_coverage measures coverage and does not set an interval.

## Other notations

```tex
\hat{y} \pm q_{1 - \alpha}
```

```numpy
q = np.quantile(np.abs(calibration_errors), np.ceil((n + 1) * (1 - alpha)) / n, method='higher')
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Vovk, Gammerman and Shafer (2005), Algorithmic Learning in a Random World, Springer
