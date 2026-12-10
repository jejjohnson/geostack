# spectral_derivative

Taught in: numerical methods (chapter 14).

A seed: a course teaches it, and no sentence uses it yet.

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

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `40*P` | illustrative |
| memory | `2*P` | illustrative |
| accuracy | `data_dependent` | data dependent |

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
