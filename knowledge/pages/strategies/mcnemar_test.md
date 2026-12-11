# mcnemar_test

Also called: McNemar's test, paired test of proportions.

Verb: `detect`, a kind of `classification`.
Rung: primitive.
Layer: general.

Decide whether two classifiers scored on the same samples differ, from the samples where one is right and the other wrong.

## What the name hides

That the samples where both are right, or both wrong, carry no information about which is better, so a large test set with few disagreements gives a weak test.
That it compares how often each is right, not which errors they make.
And that with fewer than about 25 disagreements the chi-square form is poor and the exact binomial form is needed.

## In maths

```text
b = #{new right, old wrong}, c = #{new wrong, old right};  χ² = (|b − c| − 1)² / (b + c);  reject when χ² > χ²₁(1 − α)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `first_correct` | ({sample}) | `1` |
| input | `second_correct` | ({sample}) | `1` |
| output | `decision` | scalar | `1` |

Settings: `significance` = `0.05`, `continuity_correction` = `True`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `boolean` | `difference_at_significance` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `compare_two_detectors`, clause `compare_detectors_on_same_scenes`: admitted. It is in the plan selection chose.
- `detect_methane_plume`, clause `detect_plume`: wrong answer (asked for false_alarm_rate_at_most; it gives difference_at_significance).
- `find_emission_change`, clause `detect_flux_change`: wrong answer (asked for first_crossing; it gives difference_at_significance).
- `is_the_twin_error_only_noise`, clause `test_twin_error_structure`: wrong answer (asked for residuals_are_not_noise; it gives difference_at_significance).
- `test_the_red_noise_generator`, clause `check_generator_variance`: wrong answer (asked for within_sampling_error; it gives difference_at_significance).
- `when_the_river_began_to_rise`, clause `flag_the_rise`: wrong answer (asked for first_crossing; it gives difference_at_significance).

## In GeoStack

Searched for and not found.
Searched: The source of the libraries under references/, for "mcnemar", "paired" and "contingency"; nothing compares two classifiers.

## Other notations

```tex
\chi^2 = \frac{(\vert b - c \vert - 1)^2}{b + c}
```

```statsmodels
result = mcnemar(np.array([[both_right, b], [c, both_wrong]]), exact=False, correction=True)
```

## Principles it rests on

- `paired_comparison`: Two methods scored on the same samples differ only where they disagree, so a test that treats the scores as independent wastes most of the evidence or overstates it.
- `multiple_comparisons`: A value that is rare in one cell is common somewhere among many cells, so a threshold must be set for the whole field.

## Sources

- Dietterich (1998), Neural Comput. 10(7), 1895–1923
