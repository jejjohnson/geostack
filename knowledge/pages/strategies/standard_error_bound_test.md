# standard_error_bound_test

Taught in: engineering (chapter 7).

Lives: in memory.

Verb: `detect`, a kind of `classification`.
Rung: primitive.
Layer: general.

Test code that draws random numbers by checking that a statistic of its output lies within a few standard errors of the value it should have.

## What the name hides

The number of standard errors, which sets how often a correct code fails the test; three means once in a few hundred runs.
A tolerance tuned on one seed tests that seed.
And a test this loose misses small biases unless the sample is large.

## In maths

```text
pass when |m̂ − m| ≤ z · s / √n
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `draws` | (draw) | `{value}` |
| output | `passed` | scalar | `1` |

Settings: `z` = `4.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `boolean` | `within_sampling_error` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `compare_two_detectors`, clause `compare_detectors_on_same_scenes`: wrong answer (asked for difference_at_significance; it gives within_sampling_error).
- `detect_methane_plume`, clause `detect_plume`: wrong answer (asked for false_alarm_rate_at_most; it gives within_sampling_error).
- `find_emission_change`, clause `detect_flux_change`: wrong answer (asked for first_crossing; it gives within_sampling_error).
- `is_the_twin_error_only_noise`, clause `test_twin_error_structure`: wrong answer (asked for residuals_are_not_noise; it gives within_sampling_error).
- `test_the_red_noise_generator`, clause `check_generator_variance`: admitted. It is in the plan selection chose.
- `when_the_river_began_to_rise`, clause `flag_the_rise`: wrong answer (asked for first_crossing; it gives within_sampling_error).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: standard error.
Integrix returns a standard error with each expectation, and no test helper uses one.

## Other notations

```tex
\vert \hat{m} - m \vert \le z \frac{s}{\sqrt{n}}
```

```numpy
passed = abs(draws.mean() - expected) <= 4.0 * draws.std(ddof=1) / np.sqrt(draws.size)
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
- `multiple_comparisons`: A value that is rare in one cell is common somewhere among many cells, so a threshold must be set for the whole field.
