# sample_mean

Taught in: maths (chapter 8).

Verb: `accumulation`.
Rung: primitive.
Layer: general.

The average of a sample.

## What the name hides

Who is in the sample.
The average of what was seen is the average of what happened only if being seen did not depend on the value.

## In maths

```text
x̄ = (1 / n) Σ_i x_i
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({sample}) | `{value}` |
| output | `mean` | scalar | `{value}` |

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `mean_of_a_sample` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `estimate_heat_return_period`, clause `take_annual_maximum`: wrong answer (asked for extreme_of_a_sample; it gives mean_of_a_sample).
- `estimate_sea_level_trend`, clause `average_sea_level_by_month`: wrong answer (asked for one_value_per_group; it gives mean_of_a_sample).
- `find_dominant_tides`, clause `combine_harmonic_pairs`: wrong answer (asked for one_value_per_group; it gives mean_of_a_sample).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for mean_and_variance_so_far; it gives mean_of_a_sample).
- `find_heatwave_events`, clause `summarise_heatwave`: wrong answer (asked for records_with_attributes; it gives mean_of_a_sample).
- `rank_facilities_by_unreported_methane`, clause `average_detected_rate`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/pipekit** (Core), read.
- [`GroupBy`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/operators/_seq.py#L275) in `packages/pipekit-ops/src/pipekit_ops/operators/_seq.py`
- [`Reduce`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/operators/_seq.py#L163) in `packages/pipekit-ops/src/pipekit_ops/operators/_seq.py`

How the code differs from this entry:
These are the grouping and a general fold over a list of items; the mean itself is whatever function the caller folds with.
On arrays, the mean is NumPy's or xarray's own.

## Other notations

```numpy
values.mean()
```

```sql
SELECT avg(value) FROM sample
```

## Concepts it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
- `detection_limit`: A test with a fixed false-alarm rate misses signals below a size set by the noise, so no detection is not no source.
