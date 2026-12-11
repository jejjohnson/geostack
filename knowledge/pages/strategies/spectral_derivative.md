# spectral_derivative

Taught in: numerical methods (chapter 14).

Lives: in memory.

Verb: `differentiate`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Differentiate a periodic field by multiplying each of its waves by its wavenumber.

## What the name hides

That the field is periodic and smooth; a jump, or a domain that does not wrap, rings across the whole grid.
For such fields the error falls faster than any power of the spacing, which no stencil does.

## In maths

```text
∂f/∂x = F⁻¹[ i k F[f] ]
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{value}` |
| output | `derivative` | (cell) | `{value} / {length}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `exact_for_resolved_waves` | none |
| `point_value` | `derivative_per_cell` | `periodic_domain` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `0.846*(P*log2(P))` | measured, `numpy` notation, in `geobench/costs/first_batch.json` |
| memory | `4.5*P` | measured, `numpy` notation, in `geobench/costs/first_batch.json` |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `conservative_plume_tendency`, clause `conservative_advection_tendency`: wrong answer (asked for conserves_the_total; it gives exact_for_resolved_waves, derivative_per_cell).
- `derive_geostrophic_currents`, clause `derive_currents_from_sla`: wrong answer (asked for calibrated_interval_per_cell; it gives exact_for_resolved_waves, derivative_per_cell).
- `tracer_gradient_spectrally`, clause `tracer_gradient_on_periodic_channel`: admitted. It is in the plan selection chose.
- `tune_an_analysis_by_its_hypergradient`, clause `hypergradient_of_the_analysis`: wrong answer (asked for gradient_through_a_minimiser; it gives exact_for_resolved_waves, derivative_per_cell).

## In GeoStack

**jejjohnson/spectraldiffx** (GeoNumerics), read.
- [`SpectralDerivative1D`](https://github.com/jejjohnson/spectraldiffx/blob/ffb48487b1b2409da3f0427bd4593901f3030da8/spectraldiffx/_src/fourier/operators.py#L39) in `spectraldiffx/_src/fourier/operators.py`

## Other notations

```tex
\frac{\partial f}{\partial x} = \mathfrak{F}^{-1} [ i k \mathfrak{F}[f] ]
```

```numpy
derivative = np.fft.irfft(1j * wavenumber * np.fft.rfft(field), n=field.size)
```
