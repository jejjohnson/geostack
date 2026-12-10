# empirical_variogram

Taught in: numerical methods (chapter 7), maths (chapter 15).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Measure how unlike two values of a field are as a function of how far apart they were taken.

## What the name hides

That the field's statistics are the same everywhere: a trend left in the data shows up as unlikeness that never levels off.
The bins of distance, and the few pairs in the far ones.
And that it is half the mean squared difference, a factor of two that goes missing.

## In maths

```text
γ(h) = (1 / 2|N(h)|) Σ_{(i,j) ∈ N(h)} (z_i − z_j)²
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `positions` | ({element}, coord) | `{length}` |
| input | `values` | ({element}) | `{value}` |
| output | `semivariance` | ({lag}) | `{value}2` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `function` | `spatial_dependence` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*n**2` | illustrative |
| memory | `n**2` | illustrative |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

**jejjohnson/kernellib** (GeoML), read.
- [`empirical_variogram`](https://github.com/jejjohnson/kernellib/blob/85f1b946087606a6d2e0dafd5dffb2d8d623ccc9/src/kernellib/_geo/_variogram.py#L88) in `src/kernellib/_geo/_variogram.py`
- [`fit_variogram`](https://github.com/jejjohnson/kernellib/blob/85f1b946087606a6d2e0dafd5dffb2d8d623ccc9/src/kernellib/_geo/_variogram.py#L286) in `src/kernellib/_geo/_variogram.py`

## Other notations

```tex
\gamma(h) = \frac{1}{2 \vert N(h) \vert} \sum_{(i,j) \in N(h)} (z_i - z_j)^2
```

```numpy
semivariance = 0.5 * np.bincount(lag_bin, weights=squared_difference) / np.bincount(lag_bin)
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Matheron (1963), Economic Geology 58, 1246–1266
