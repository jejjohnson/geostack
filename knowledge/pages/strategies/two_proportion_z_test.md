# two_proportion_z_test

Also called: difference of proportions test.

Verb: `detect`, a kind of `classification`.
Rung: primitive.
Layer: general.

Decide whether two groups succeed at different rates, from the share of successes in each.

## What the name hides

That the two groups are independent samples.
Scored on the same samples, the two shares are correlated, and the test's variance is wrong: it treats agreement between the two as if it were evidence about each.

## In maths

```text
p̂ = (x₁ + x₂)/(n₁ + n₂);  z = (p̂₁ − p̂₂) / √(p̂ (1 − p̂) (1/n₁ + 1/n₂));  reject when |z| > z(1 − α/2)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `first_correct` | ({sample}) | `1` |
| input | `second_correct` | ({sample}) | `1` |
| output | `decision` | scalar | `1` |

Settings: `significance` = `0.05`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `boolean` | `difference_at_significance` | `paired_samples` = False |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `compare_two_detectors`, clause `compare_detectors_on_same_scenes`: wrong answer (needs paired_samples = False; declared True).
- `detect_methane_plume`, clause `detect_plume`: wrong answer (asked for false_alarm_rate_at_most; it gives difference_at_significance).
- `find_emission_change`, clause `detect_flux_change`: wrong answer (asked for first_crossing; it gives difference_at_significance).
- `is_the_twin_error_only_noise`, clause `test_twin_error_structure`: wrong answer (asked for residuals_are_not_noise; it gives difference_at_significance).
- `test_the_red_noise_generator`, clause `check_generator_variance`: wrong answer (asked for within_sampling_error; it gives difference_at_significance).
- `when_the_river_began_to_rise`, clause `flag_the_rise`: wrong answer (asked for first_crossing; it gives difference_at_significance).

## In GeoStack

Searched for and not found.
Searched: The source of the libraries under references/, for "proportion" and "ztest"; nothing.

## Other notations

```tex
z = \frac{\hat{p}_1 - \hat{p}_2}{\sqrt{\hat{p} (1 - \hat{p}) (1/n_1 + 1/n_2)}}
```

```statsmodels
z, p_value = proportions_ztest([first_correct.sum(), second_correct.sum()], [n, n])
```

## Principles it rests on

- `multiple_comparisons`: A value that is rare in one cell is common somewhere among many cells, so a threshold must be set for the whole field.
