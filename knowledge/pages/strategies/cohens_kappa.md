# cohens_kappa

Also called: kappa, Cohen's kappa.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: primitive.
Layer: general.

How far two raters agree beyond what they would by chance, given how often each uses each label, with an interval from resampling the scenes.

## What the name hides

That chance agreement is set by each rater's own label shares, so when one label dominates a small disagreement gives a low kappa.
That it treats every pixel alike: two masks that differ by one pixel on every edge score as poorly as two that miss a plume.
Resampling has to be by scene, not by pixel, because pixels of one scene are not independent.

## In maths

```text
κ = (p_o − p_e) / (1 − p_e),  p_e = Σ_k p_{1k} p_{2k}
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
| `distribution` | `agreement_beyond_chance` | none |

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
- `measure_labeller_agreement`, clause `score_labeller_agreement`: admitted. It is in the plan selection chose.
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives agreement_beyond_chance).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives agreement_beyond_chance).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives agreement_beyond_chance).

## In GeoStack

Searched for and not found.
Searched: The source of the libraries under references/, for "kappa", "cohen" and "agreement".
The only kappas are parameters of a multi-output GP kernel in pyrox.

## Other notations

```tex
\kappa = \frac{p_o - p_e}{1 - p_e}
```

```sklearn
agreement = cohen_kappa_score(first.ravel(), second.ravel())
```

## Principles it rests on

- `chance_agreement`: Two raters who label at random still agree often when one label is common, so agreement means something only beyond what chance gives.
- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Cohen (1960), Educ. Psychol. Meas. 20(1), 37–46
