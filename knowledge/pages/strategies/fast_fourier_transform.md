# fast_fourier_transform

Also called: FFT.

Taught in: numerical methods (chapter 5), maths (chapter 5), operators (chapter 4).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `transformation`.
Rung: algorithm.
Layer: general.

Write evenly spaced samples as a sum of waves, and get the amplitude and phase of each.

## What the name hides

That it treats the record as one period of something that repeats: a mismatch between the two ends leaks into every frequency.
That samples are evenly spaced and none is missing.
And the scaling and ordering of the output, which differ between libraries.

## In maths

```text
X_k = Σ_{n=0}^{N−1} x_n e^(−2πi k n / N)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `samples` | (time) | `{value}` |
| output | `coefficients` | ({frequency}) | `{value}` |

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `exact_change_of_basis` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `20*T` | illustrative |
| memory | `2*T` | illustrative |
| accuracy | `0.0` | illustrative |

## Other notations

```tex
['X_k = \\sum_{n=0}^{N-1} x_n e^{-2 \\pi i k n / N}']
```

```numpy
coefficients = np.fft.rfft(samples); frequency = np.fft.rfftfreq(samples.size, d=step)
```

## Concepts it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
