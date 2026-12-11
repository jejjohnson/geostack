# fft_convolution

Also called: convolution theorem, fast convolution.

Taught in: operators (chapter 3), operators (chapter 4).

Lives: in memory.

Verb: `observe`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Convolve by going to Fourier space: transform the field and the kernel, multiply them wave by wave, and transform back.

## What the name hides

That the transform treats the record as periodic, so without padding the two ends wrap onto each other.
That its cost does not depend on the width of the kernel: it wins for wide kernels and loses for a few taps.
And that the samples are evenly spaced.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`fast_fourier_transform`](fast_fourier_transform.md) | `decompose` | Write evenly spaced samples as a sum of waves, and get the amplitude and phase of each. |

## In maths

```text
k ⋆ x = 𝓕⁻¹(𝓕k · 𝓕x)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | ({element}) | `{value}` |
| input | `kernel` | ({tap}) | `1` |
| output | `smoothed` | ({element}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `same_weights_everywhere` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1.3*(P*log2(P))` | measured, `numpy` notation, in `geobench/costs/first_batch.json` |
| memory | `3.03*P` | measured, `numpy` notation, in `geobench/costs/first_batch.json` |
| accuracy | `0.0` | derived: no error of method: padded so nothing wraps, the transforms give the direct convolution exactly in exact arithmetic; rounding grows like u log₂ P relative to the result's norm (Higham (2002), Accuracy and Stability of Numerical Algorithms, 2nd ed.), which the claim leaves out |

## Where it is used

- `blur_a_simulated_scene`, clause `blur_by_point_spread`: admitted. A feasible plan uses it, but a faster one was chosen.
- `footprints_for_a_week_at_a_tower`, clause `compute_tower_footprints`: wrong answer (asked for linear_response_matrix; it gives same_weights_everywhere).
- `footprints_for_a_year_at_four_towers`, clause `compute_tower_footprints`: wrong answer (asked for linear_response_matrix; it gives same_weights_everywhere).
- `invert_basin_emissions`, clause `build_transport_jacobian`: wrong answer (asked for linear_response_matrix; it gives same_weights_everywhere).
- `model_heights_at_the_tracks`, clause `sample_model_at_tracks`: wrong answer (asked for exact_product; it gives same_weights_everywhere).
- `plume_from_unit_sources`, clause `superpose_unit_plumes`: wrong answer (asked for sum_of_unit_responses; it gives same_weights_everywhere).
- `radiance_at_instrument_resolution`, clause `convolve_with_line_shape`: admitted. It is in the plan selection chose.
- `smooth_an_sst_map`, clause `smooth_sst_map`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/functax** (GeoNumerics), read.
- [`fft_filter`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/filter/_fft.py#L71) in `src/functax/_src/filter/_fft.py`

How the code differs from this entry:
A correlation, with the kernel not flipped (a convolution flips it first), padded so the circular product never wraps; its docstring says it pays only once the kernel is wide, which is what selection finds here.

**jejjohnson/integrix** (GeoNumerics), read.
- [`convolution`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/operator/_integral.py#L460) in `src/integrix/_src/operator/_integral.py`

How the code differs from this entry:
An integral operator built from a kernel function on a grid; it goes through the FFT only when the kernel is translation-invariant, and takes the taps from the kernel, not from a list.

## Other notations

```numpy
length = scipy.fft.next_fast_len(field.size + kernel.size - 1, real=True)
full = np.fft.irfft(np.fft.rfft(field, length) * np.fft.rfft(kernel, length), length)
smoothed = full[(kernel.size - 1) // 2:][:field.size]
```

```tex
k \star x = \mathcal{F}^{-1}(\mathcal{F} k \cdot \mathcal{F} x)
```

```scipy
smoothed = signal.fftconvolve(field, kernel, mode='same')
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Cooley and Tukey (1965), Math. Comp. 19(90), 297–301
