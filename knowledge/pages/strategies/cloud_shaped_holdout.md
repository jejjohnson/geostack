# cloud_shaped_holdout

Also called: cross-validation on real gap shapes.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Hide observed values in the shapes real gaps take (the cloud mask of another day laid over a clear one), fill them again, and take the misfit there as the error of the gaps.

## What the name hides

That gaps laid on clear days are like gaps on cloudy days in where they fall, but not in what lies under them: weather under a cloud differs from weather under a clear sky, so even this error is a lower bound.

## Steps

The name stands for these steps, joined by `for_each`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`eof_reconstruction`](eof_reconstruction.md) | `map` | Fill the gaps of a stack of images with a few patterns in space and time: start the gaps at the mean, take the leading patterns of the whole stack, put back what they give in the gaps, and repeat until the gaps stop changing; the number of patterns is the one that best predicts values held out. |

## In maths

```text
ε² = (1/|H|) Σ_{(t,c) ∈ H} (x̂_{t,c} − x_{t,c})²,  H = cloud masks of other days laid on observed values
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | (time, cell) | `{value}` |
| input | `observed` | (time, cell) | `1` |
| input | `filled` | (time, cell) | `{value}` |
| output | `error` | scalar | `{value}` |

Settings: `held_out_share` = `0.03`, `repeats` = `5`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `error_where_missing` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `R*I*r*T*N` | illustrative |
| memory | `3*T*N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (asked for invertible_covariance; it gives error_where_missing).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives error_where_missing).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives error_where_missing).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives error_where_missing).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: admitted. It is in the plan selection chose.
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance_per_frequency; it gives error_where_missing).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives error_where_missing).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives error_where_missing).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives error_where_missing).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (asked for agreement_beyond_chance; it gives error_where_missing).
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives error_where_missing).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives error_where_missing).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives error_where_missing).

## In GeoStack

Searched for and not found.
Searched: geotoolz's restore and transforms modules and vardax, for "cross_valid", "holdout" and "held_out".
The gap fillers (nearest, inverse distance, Laplacian, biharmonic) return no error.

## Other notations

```tex
\varepsilon^2 = \frac{1}{\vert H \vert} \sum_{(t, c) \in H} (\hat{x}_{t,c} - x_{t,c})^2
```

```numpy
held = observed & np.roll(~observed, shift, axis=0)
error = np.sqrt(np.mean((refill(values, observed & ~held) - values)[held] ** 2))
```

## Principles it rests on

- `missing_not_at_random`: When whether a value is missing depends on the value itself or on what causes it, the observed values are not a sample of the missing ones, and errors measured where data exist understate those where they do not.

## Sources

- Beckers and Rixen (2003), J. Atmos. Oceanic Technol. 20(12), 1839–1856
