# running_statistics

Also called: Welford update, online mean and variance.

Taught in: algorithms (chapter 12).

Lives: in memory.

Verb: `accumulation`.
Rung: primitive.
Layer: general.

Update a mean and a variance one value at a time, keeping three numbers and never the data.

## What the name hides

That the update is written so as not to subtract two large sums; the textbook formula with a sum of squares loses the variance to rounding.
And that the result covers everything seen so far, with no forgetting.

## In maths

```text
μ_n = μ_{n−1} + (x_n − μ_{n−1}) / n;  M_n = M_{n−1} + (x_n − μ_{n−1})(x_n − μ_n);  s² = M_n / (n − 1)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({element}) | `{value}` |
| output | `mean` | scalar | `{value}` |
| output | `variance` | scalar | `{value}2` |

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `mean_and_variance_so_far` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `3*n` | illustrative |
| memory | `3` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `estimate_heat_return_period`, clause `take_annual_maximum`: wrong answer (asked for extreme_of_a_sample; it gives mean_and_variance_so_far).
- `estimate_sea_level_trend`, clause `average_sea_level_by_month`: wrong answer (asked for one_value_per_group; it gives mean_and_variance_so_far).
- `find_dominant_tides`, clause `combine_harmonic_pairs`: wrong answer (asked for one_value_per_group; it gives mean_and_variance_so_far).
- `find_emission_change`, clause `estimate_baseline_flux`: admitted. It is in the plan selection chose.
- `find_heatwave_events`, clause `summarise_heatwave`: wrong answer (asked for records_with_attributes; it gives mean_and_variance_so_far).
- `rank_facilities_by_unreported_methane`, clause `average_detected_rate`: wrong answer (asked for mean_of_a_sample; it gives mean_and_variance_so_far).

## In GeoStack

**jejjohnson/radtrax** (GeoModels), read.
- [`WelfordAccumulator`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/matched_filter/streaming.py#L60) in `src/radtrax/retrieval/matched_filter/streaming.py`
- [`streaming_background`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/matched_filter/streaming.py#L195) in `src/radtrax/retrieval/matched_filter/streaming.py`

How the code differs from this entry:
It accumulates a mean vector and a covariance matrix, not a scalar mean and variance, and two accumulators can be merged.

## Other notations

```tex
\mu_n = \mu_{n-1} + \frac{x_n - \mu_{n-1}}{n}
M_n = M_{n-1} + (x_n - \mu_{n-1})(x_n - \mu_n)
```

```numpy
delta = x - mean
mean += delta / n
m2 += delta * (x - mean)
```

## Concepts it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Welford (1962), Technometrics 4, 419–420
