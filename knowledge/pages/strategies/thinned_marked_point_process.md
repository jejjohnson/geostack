# thinned_marked_point_process

Also called: thinned marked Poisson process, detection-corrected emission model.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: model.
Layer: general.

Model the emissions as events in time, each with a rate (its mark), seen only with the probability the detection curve gives for that rate; the posterior of how often events happen and how strong they are gives the total with an interval.

## What the name hides

A family for the marks (lognormal, say) and a model of how events start and stop, which set how weak sources the instrument never sees are filled in.
That the detection curve is taken as known: its own error is not carried unless it is sampled too.

## In maths

```text
events ~ Poisson process of intensity λ, marks q ~ p(q; θ);  seen with probability P_d(q / U);  E[Q] = λ τ E[q];  (λ, θ) ~ posterior given the seen and the unseen overpasses
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `detected` | ({sample}) | `1` |
| input | `rates` | ({sample}) | `{rate}` |
| input | `speeds` | ({sample}) | `{speed}` |
| input | `detection_curve` | (param) | `one per parameter` |
| output | `total` | (draw) | `{rate}` |

Settings: `mark_family` = `lognormal`, `sampler` = `nuts`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `best_estimate` | none |
| `distribution` | `calibrated_interval` | `detection_probability_known` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `K*L*10*n` | illustrative |
| memory | `K + n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (asked for invertible_covariance; it gives best_estimate, calibrated_interval).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives best_estimate, calibrated_interval).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: admitted. It is in the plan selection chose.
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives best_estimate, calibrated_interval).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives best_estimate, calibrated_interval).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance_per_frequency; it gives best_estimate, calibrated_interval).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives best_estimate, calibrated_interval).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives best_estimate, calibrated_interval).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: undetermined (needs detection_probability_known, which the sentence does not declare).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (asked for agreement_beyond_chance; it gives best_estimate, calibrated_interval).
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives best_estimate, calibrated_interval).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives best_estimate, calibrated_interval).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives best_estimate, calibrated_interval).

## In GeoStack

**jejjohnson/plumax** (GeoModels), read.
- [`tmtpp_iw_model`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/population/_src/fitting_iw.py#L157) in `src/plumax/population/_src/fitting_iw.py`
- [`total_emission`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/population/_src/totals.py#L188) in `src/plumax/population/_src/totals.py`

How the code differs from this entry:
More than the entry: each event's rate enters through importance-weighted evidence from its own posterior, the intensity comes from a registry (diurnal, seasonal, renewal), and several instruments' detection probabilities combine as a union with their coverage.
The Poisson process is pyrox-xtreme's.

## Other notations

```tex
p(d_i = 1 \mid q_i, U_i) = P_d(q_i / U_i)
\mathbb{E}[Q] = \lambda \tau \mathbb{E}[q]
```

```numpyro
numpyro.sample('seen', dist.Bernoulli(on * pod(q / wind)), obs=detected)
```

## Principles it rests on

- `intermittency`: A source that emits only part of the time has a total set by how often it is on as much as by how strongly, so a mean over the times it was seen overstates it.
- `detection_bias`: An observation that saw nothing is not an observation of zero when the instrument misses weak signals, so the detected values are a biased sample of the true ones.
- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
