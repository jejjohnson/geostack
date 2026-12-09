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

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `function` | `variance_per_frequency` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `40*T` | illustrative |
| memory | `2*T` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives variance_per_frequency).
- `estimate_sea_level_trend`, clause `fit_sea_level_trend`: wrong answer (asked for least_squared_misfit; it gives variance_per_frequency).
- `find_dominant_tides`, clause `fill_gauge_gaps`: wrong answer (asked for between_neighbours; it gives variance_per_frequency).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: admitted.
- `find_dominant_tides`, clause `fit_tidal_harmonics`: wrong answer (asked for least_squared_misfit; it gives variance_per_frequency).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives variance_per_frequency).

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

## Concepts it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Welch (1967), IEEE Trans. Audio Electroacoust. 15, 70–73
