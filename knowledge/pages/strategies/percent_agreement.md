# percent_agreement

Also called: raw agreement, accuracy between raters.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: primitive.
Layer: general.

The share of elements two raters label the same, with an interval from resampling the scenes.

## What the name hides

Chance: two raters who both mark almost everything as background agree on almost everything without looking.
It is agreement beyond chance only when no label dominates.

## In maths

```text
p_o = (1/n) Σ_i [a_i = b_i]
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `first` | ({sample}) | `1` |
| input | `second` | ({sample}) | `1` |
| output | `agreement` | (draw) | `1` |

Settings: `resample_by` = `scene`, `resamples` = `1000`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `agreement_beyond_chance` | `chance_agreement_negligible` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `B*n` | illustrative |
| memory | `n + B` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (asked for invertible_covariance; it gives agreement_beyond_chance).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives agreement_beyond_chance).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives agreement_beyond_chance).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives agreement_beyond_chance).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives agreement_beyond_chance).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance_per_frequency; it gives agreement_beyond_chance).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives agreement_beyond_chance).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives agreement_beyond_chance).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives agreement_beyond_chance).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (needs chance_agreement_negligible = True; declared False).
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives agreement_beyond_chance).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives agreement_beyond_chance).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives agreement_beyond_chance).

## In GeoStack

Searched for and not found.
Searched: The same search as for Cohen's kappa; no agreement between two raters is computed anywhere in the stack.

## Other notations

```tex
p_o = \frac{1}{n} \sum_i [a_i = b_i]
```

```numpy
agreement = np.mean(first == second)
```

## Principles it rests on

- `chance_agreement`: Two raters who label at random still agree often when one label is common, so agreement means something only beyond what chance gives.
