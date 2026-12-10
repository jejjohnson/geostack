# split_conformal_interval

Also called: conformal prediction.

Taught in: scientific ml (chapter 18).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `estimation`.
Rung: algorithm.
Layer: general.

Wrap any predictor in an interval that covers the truth with a chosen frequency, sized from the predictor's errors on held-out data.

## What the name hides

That the held-out data and the new data are exchangeable; under a shift the frequency is lost with no sign.
The guarantee is on average over cases, not for each one.
And the width is one number for all inputs unless the errors are scaled first.

## In maths

```text
ŷ ± q, with q the ⌈(n + 1)(1 − α)⌉-th smallest of the held-out |y_i − ŷ_i|
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `predicted` | ({element}) | `{value}` |
| input | `calibration_errors` | (sample) | `{value}` |
| output | `lower` | ({element}) | `{value}` |
| output | `upper` | ({element}) | `{value}` |

Settings: `alpha` = `0.1`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `calibrated_interval` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n + 2*m` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: conformal.
Xrops' ensemble_coverage measures coverage and does not set an interval.

## Other notations

```tex
\hat{y} \pm q_{1 - \alpha}
```

```numpy
q = np.quantile(np.abs(calibration_errors), np.ceil((n + 1) * (1 - alpha)) / n, method='higher')
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Vovk, Gammerman and Shafer (2005), Algorithmic Learning in a Random World, Springer
