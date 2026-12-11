# residual_structure_test

Taught in: modelling (chapter 7).

Lives: in memory.

Verb: `detect`, a kind of `classification`.
Rung: algorithm.
Layer: general.

Decide whether the misfit of a model looks like noise or has a pattern left in it, by testing the residuals for correlation with their neighbours and with the inputs.

## What the name hides

That passing means no pattern of the kinds that were tested for.
That noise can be correlated by nature, so the test needs the noise model the fit assumed.
With many residuals a tiny, harmless pattern is found significant.

## In maths

```text
ρ(k) = Σ_t r_t r_{t+k} / Σ_t r_t²; under independence ρ(k) ≈ N(0, 1/n)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `residuals` | ({element}) | `{value}` |
| output | `structured` | scalar | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `boolean` | `residuals_are_not_noise` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `compare_two_detectors`, clause `compare_detectors_on_same_scenes`: wrong answer (asked for difference_at_significance; it gives residuals_are_not_noise).
- `detect_methane_plume`, clause `detect_plume`: wrong answer (asked for false_alarm_rate_at_most; it gives residuals_are_not_noise).
- `find_emission_change`, clause `detect_flux_change`: wrong answer (asked for first_crossing; it gives residuals_are_not_noise).
- `is_the_twin_error_only_noise`, clause `test_twin_error_structure`: admitted. It is in the plan selection chose.
- `test_the_red_noise_generator`, clause `check_generator_variance`: wrong answer (asked for within_sampling_error; it gives residuals_are_not_noise).
- `when_the_river_began_to_rise`, clause `flag_the_rise`: wrong answer (asked for first_crossing; it gives residuals_are_not_noise).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: autocorrelation, ljung, durbin, whiteness.
Xrops has a private lag-one autocorrelation for wavelet significance.

## Other notations

```tex
\rho(k) = \frac{\sum_t r_t r_{t+k}}{\sum_t r_t^2}
```

```numpy
rho = np.correlate(r, r, mode='full')[r.size - 1 :] / (r @ r)
```

## Principles it rests on

- `multiple_comparisons`: A value that is rare in one cell is common somewhere among many cells, so a threshold must be set for the whole field.
