# running_statistics

Also called: Welford update, online mean and variance.

Taught in: algorithms (chapter 12).

Lives: in memory.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: primitive.
Layer: general.

Update a mean and a variance one value at a time, keeping three numbers and never the data.

## What the name hides

That the update is written so as not to subtract two large sums; the textbook formula with a sum of squares loses the variance to rounding.
And that the result covers everything seen so far, with no forgetting.

## In maths

```text
μ_n = μ_{n−1} + (x_n − μ_{n−1}) / n;  M_n = M_{n−1} + (x_n − μ_{n−1})(x_n − μ_n);  s² = M_n / (n − 1)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({element}) | `{value}` |
| output | `mean` | scalar | `{value}` |
| output | `variance` | scalar | `{value}2` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `mean_and_variance_so_far` | none |
| `point_value` | `usual_level_and_spread` | `free_of_outliers` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `3*n` | illustrative |
| memory | `3` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (asked for invertible_covariance; it gives mean_and_variance_so_far, usual_level_and_spread).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives mean_and_variance_so_far, usual_level_and_spread).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives mean_and_variance_so_far, usual_level_and_spread).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives mean_and_variance_so_far, usual_level_and_spread).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives mean_and_variance_so_far, usual_level_and_spread).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance_per_frequency; it gives mean_and_variance_so_far, usual_level_and_spread).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (needs free_of_outliers = True; declared False).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives mean_and_variance_so_far, usual_level_and_spread).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives mean_and_variance_so_far, usual_level_and_spread).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (asked for agreement_beyond_chance; it gives mean_and_variance_so_far, usual_level_and_spread).
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives mean_and_variance_so_far, usual_level_and_spread).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (needs free_of_outliers = True; declared False).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives mean_and_variance_so_far, usual_level_and_spread).

## In GeoStack

**jejjohnson/radtrax** (GeoModels), read.
- [`WelfordAccumulator`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/matched_filter/streaming.py#L60) in `src/radtrax/retrieval/matched_filter/streaming.py`
- [`streaming_background`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/matched_filter/streaming.py#L195) in `src/radtrax/retrieval/matched_filter/streaming.py`

How the code differs from this entry:
It accumulates a mean vector and a covariance matrix, not a scalar mean and variance, and two accumulators can be merged.

## Other notations

```tex
\mu_n = \mu_{n-1} + \frac{x_n - \mu_{n-1}}{n}
M_n = M_{n-1} + (x_n - \mu_{n-1})(x_n - \mu_n)
```

```numpy
delta = x - mean
mean += delta / n
m2 += delta * (x - mean)
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Welford (1962), Technometrics 4, 419–420
