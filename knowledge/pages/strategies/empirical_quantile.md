# empirical_quantile

Also called: percentile, sample quantile.

Taught in: maths (chapter 15), visualisation (chapter 6).

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: primitive.
Layer: general.

The value that a fraction q of a sample lies below.

## What the name hides

How the value is read between two sample members (linear interpolation here), and that the tail of a small sample is poorly known: the 90 % quantile of 40 values rests on four.

## In maths

```text
q̂ = x_(k) + (h − k)(x_(k+1) − x_(k)),  h = (n − 1) q,  k = ⌊h⌋,  x_(1) ≤ … ≤ x_(n)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({sample}) | `{value}` |
| output | `quantile` | scalar | `{value}` |

Settings: `q` = `0.9`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `quantile_of_a_sample` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n` | illustrative |
| memory | `2*n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (asked for invertible_covariance; it gives quantile_of_a_sample).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives quantile_of_a_sample).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives quantile_of_a_sample).
- `estimate_heat_return_period`, clause `set_high_threshold`: admitted. A feasible plan uses it, but a faster one was chosen.
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives quantile_of_a_sample).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance_per_frequency; it gives quantile_of_a_sample).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives quantile_of_a_sample).
- `find_heatwave_events`, clause `estimate_heat_threshold`: admitted. It is in the plan selection chose.
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives quantile_of_a_sample).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (asked for agreement_beyond_chance; it gives quantile_of_a_sample).
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives quantile_of_a_sample).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives quantile_of_a_sample).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives quantile_of_a_sample).

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`quantile_threshold`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/extraction/threshold.py#L43) in `packages/pyrox-xtreme/src/pyrox_xtreme/extraction/threshold.py`

How the code differs from this entry:
It takes the quantile over named dims of the whole array, so over all of time in each cell.
It has no grouping: a threshold for each day of the year needs a group-by first.

## Other notations

```tex
\hat{q} = x_{(k)} + (h - k)(x_{(k+1)} - x_{(k)})
h = (n - 1) q, \text{ with } k = \lfloor h \rfloor
```

```numpy
np.quantile(values, q)
```

```sql
SELECT percentile_cont(0.9) WITHIN GROUP (ORDER BY value) FROM sample
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
