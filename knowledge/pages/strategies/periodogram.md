# periodogram

Also called: Welch spectrum, power spectrum.

Taught in: numerical methods (chapter 19).

Lives: in memory.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Estimate how the variance of a series is spread over frequencies, by averaging the squared Fourier amplitudes of overlapping, tapered segments.

## What the name hides

The segment length, which trades frequency resolution against noise: one long segment has an error as large as the estimate itself.
The taper, which trades leakage against resolution.
And that gaps and uneven sampling need another method.

## In maths

```text
P(f) = (1 / K) Σ_k |F[w x^(k)](f)|², over K tapered segments
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `series` | (time) | `{value}` |
| output | `power` | ({frequency}) | `{value}2` |

Settings: `segment_length` = `256`, `overlap` = `0.5`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `function` | `variance_per_frequency` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `40*T` | illustrative |
| memory | `2*T` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (asked for invertible_covariance; it gives variance_per_frequency).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives variance_per_frequency).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives variance_per_frequency).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives variance_per_frequency).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives variance_per_frequency).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: admitted.
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives variance_per_frequency).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives variance_per_frequency).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives variance_per_frequency).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (asked for agreement_beyond_chance; it gives variance_per_frequency).
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives variance_per_frequency).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives variance_per_frequency).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives variance_per_frequency).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`power_spectrum`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/transforms/_src/fourier.py#L144) in `packages/xrtoolz-ops/src/xrops/transforms/_src/fourier.py`
- [`cross_spectrum`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/transforms/_src/fourier.py#L453) in `packages/xrtoolz-ops/src/xrops/transforms/_src/fourier.py`

How the code differs from this entry:
power_spectrum is one periodogram of the whole record; cross_spectrum averages over overlapping segments, and is written for two series.

## Other notations

```tex
\hat{P}(f) = \frac{1}{K} \sum_{k=1}^{K} \vert \mathfrak{F}[w x^{(k)}](f) \vert^2
```

```scipy
frequency, power = signal.welch(series, fs=1.0 / step, nperseg=256)
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Welch (1967), IEEE Trans. Audio Electroacoust. 15, 70–73
