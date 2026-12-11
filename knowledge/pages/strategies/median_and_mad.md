# median_and_mad

Also called: robust location and scale, median absolute deviation.

Lives: in memory.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: primitive.
Layer: general.

The middle value of a sample, and a spread taken from the middle of the distances to it, which a few extreme members cannot move.

## What the name hides

The factor 1.4826, which makes the spread equal the standard deviation only for a Gaussian sample.
That half of the sample has to be ordinary: more extreme members than that and the middle is one of them.
And that it needs the whole sample at once, where a mean can be kept up to date one member at a time.

## In maths

```text
m = median(x);  s = 1.4826 · median|x − m|;  variance = s²
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({element}) | `{value}` |
| output | `centre` | scalar | `{value}` |
| output | `variance` | scalar | `{value}2` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `usual_level_and_spread` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `40*n` | illustrative |
| memory | `2*n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (asked for invertible_covariance; it gives usual_level_and_spread).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives usual_level_and_spread).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives usual_level_and_spread).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives usual_level_and_spread).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives usual_level_and_spread).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance_per_frequency; it gives usual_level_and_spread).
- `find_emission_change`, clause `estimate_baseline_flux`: admitted. It is in the plan selection chose.
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives usual_level_and_spread).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives usual_level_and_spread).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (asked for agreement_beyond_chance; it gives usual_level_and_spread).
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives usual_level_and_spread).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: admitted. It is in the plan selection chose.
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives usual_level_and_spread).

## In GeoStack

**jejjohnson/radtrax** (GeoModels), read.
- [`estimate_mean`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/matched_filter/background.py#L62) in `src/radtrax/retrieval/matched_filter/background.py`
- [`_huber_mean`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/matched_filter/background.py#L110) in `src/radtrax/retrieval/matched_filter/background.py`

How the code differs from this entry:
It works per band of a cube.
The median is one of four choices of background mean, and the scaled median deviation only starts a Huber mean: no variance is returned.

## Other notations

```tex
m = \op{median}(\vect{x})
s = 1.4826 \op{median}(\vert \vect{x} - m \vert)
```

```numpy
centre = np.median(values)
variance = (1.4826 * np.median(np.abs(values - centre))) ** 2
```

```scipy
stats.median_abs_deviation(values, scale='normal')
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Hampel (1974), J. Am. Stat. Assoc. 69, 383–393
