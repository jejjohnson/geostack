# l_moments_fit

Also called: method of L-moments.

Taught in: maths (chapter 15).

Verb: `fit_distribution`, a kind of `estimation`.
Rung: primitive.
Layer: general.

Parameters chosen so that the family's first few L-moments equal those of the sample.

## What the name hides

That it has no place for a covariate: every member of the sample is treated as a draw from one distribution.

## In maths

```text
solve λ_r(θ) = l_r for r = 1 … p,  l_r = the sample L-moments from the ordered values
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `sample` | ({sample}) | `{value}` |
| output | `mean` | (param) | `{parameter}` |

Settings: `family` = `gaussian`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `best_estimate` | `stationary` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n` | illustrative |
| memory | `2*n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `attribute_heatwave_to_warming`, clause `fit_maxima_against_warming`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `estimate_heat_return_period`, clause `fit_annual_maxima`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `estimate_heat_return_period`, clause `fit_threshold_excesses`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `fit_many_stations_together`, clause `fit_hierarchical_gev`: wrong answer (asked for approximate_posterior; it gives best_estimate).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes for "l_moment", "lmoment" and "L-moment", and pyrox-xtreme at ef0ce2b, whose moment functions are the variance, skewness and kurtosis of a family, not sample L-moments.
Nothing found.

## Other notations

```tex
\lambda_r(\gvect{\theta}) = l_r, \text{ for } r = 1, \ldots, p
```

```numpy
l1, l2, l3 = sample_l_moments(np.sort(sample))
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
