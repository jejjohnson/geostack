# empirical_variogram

Taught in: numerical methods (chapter 7), maths (chapter 15).

Lives: in memory.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Measure how unlike two values of a field are as a function of how far apart they were taken.

## What the name hides

That the field's statistics are the same everywhere: a trend left in the data shows up as unlikeness that never levels off.
The bins of distance, and the few pairs in the far ones.
And that it is half the mean squared difference, a factor of two that goes missing.

## In maths

```text
γ(h) = (1 / 2|N(h)|) Σ_{(i,j) ∈ N(h)} (z_i − z_j)²
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `positions` | ({element}, coord) | `{length}` |
| input | `values` | ({element}) | `{value}` |
| output | `semivariance` | ({lag}) | `{value}2` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `function` | `spatial_dependence` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*n**2` | illustrative |
| memory | `n**2` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (asked for invertible_covariance; it gives spatial_dependence).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives spatial_dependence).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives spatial_dependence).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives spatial_dependence).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives spatial_dependence).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance_per_frequency; it gives spatial_dependence).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives spatial_dependence).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives spatial_dependence).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives spatial_dependence).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (asked for agreement_beyond_chance; it gives spatial_dependence).
- `sla_variogram_along_track`, clause `sla_variogram`: admitted. It is in the plan selection chose.
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives spatial_dependence).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives spatial_dependence).

## In GeoStack

**jejjohnson/kernellib** (GeoML), read.
- [`empirical_variogram`](https://github.com/jejjohnson/kernellib/blob/85f1b946087606a6d2e0dafd5dffb2d8d623ccc9/src/kernellib/_geo/_variogram.py#L88) in `src/kernellib/_geo/_variogram.py`
- [`fit_variogram`](https://github.com/jejjohnson/kernellib/blob/85f1b946087606a6d2e0dafd5dffb2d8d623ccc9/src/kernellib/_geo/_variogram.py#L286) in `src/kernellib/_geo/_variogram.py`

## Other notations

```tex
\gamma(h) = \frac{1}{2 \vert N(h) \vert} \sum_{(i,j) \in N(h)} (z_i - z_j)^2
```

```numpy
semivariance = 0.5 * np.bincount(lag_bin, weights=squared_difference) / np.bincount(lag_bin)
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Matheron (1963), Economic Geology 58, 1246–1266
