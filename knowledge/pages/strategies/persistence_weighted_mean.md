# persistence_weighted_mean

Also called: persistence times mean detected rate.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: primitive.
Layer: general.

Multiply the mean of the rates seen by the share of overpasses that saw the source: how often it is on, times how strongly.

## What the name hides

That an overpass with no plume counts as a zero, though the source may have been on and below what the instrument sees.
So the share of time on is too low for weak sources, and the mean of the rates seen too high, and the two errors do not cancel.
No interval.

## In maths

```text
Q̄ = (n_detected / n) · (1/n_detected) Σ_{i detected} q_i
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `detected` | ({sample}) | `1` |
| input | `rates` | ({sample}) | `{rate}` |
| output | `total` | scalar | `{rate}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `best_estimate` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (asked for invertible_covariance; it gives best_estimate).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives best_estimate).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives best_estimate).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives best_estimate).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance_per_frequency; it gives best_estimate).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives best_estimate).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives best_estimate).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (asked for agreement_beyond_chance; it gives best_estimate).
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives best_estimate).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives best_estimate).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives best_estimate).

## In GeoStack

Searched for and not found.
Searched: plumax's population package, for "persistence" and "persistency". persistency.py holds expected counts, occurrence probabilities and waiting times of a point process, not the product of the share of overpasses seen and the mean rate seen.

## Other notations

```tex
\bar{Q} = \frac{n_d}{n} \frac{1}{n_d} \sum_{i \in d} q_i
```

```numpy
total = detected.mean() * rates[detected == 1].mean()
```

## Principles it rests on

- `intermittency`: A source that emits only part of the time has a total set by how often it is on as much as by how strongly, so a mean over the times it was seen overstates it.
- `detection_bias`: An observation that saw nothing is not an observation of zero when the instrument misses weak signals, so the detected values are a biased sample of the true ones.

## Sources

- Cusworth et al. (2022), PNAS 119(38), e2202338119: persistence from repeated overpasses
