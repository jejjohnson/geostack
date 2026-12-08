# periodogram

Also called: Welch spectrum, power spectrum.

Taught in: numerical methods (chapter 19).

A seed: a course teaches it, and no sentence uses it yet.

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

## Other notations

```tex
['\\hat{P}(f) = \\frac{1}{K} \\sum_{k=1}^{K} \\vert \\mathfrak{F}[w x^{(k)}](f) \\vert^2']
```

```scipy
frequency, power = signal.welch(series, fs=1.0 / step, nperseg=256)
```

## Concepts it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Welch (1967), IEEE Trans. Audio Electroacoust. 15, 70–73
