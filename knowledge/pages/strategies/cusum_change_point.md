# cusum_change_point

Also called: CUSUM.

Taught in: algorithms (chapter 11).

Lives: in memory.

Verb: `detect`, a kind of `classification`.
Rung: algorithm.
Layer: general.

Find when the level of a series shifted, by adding up its departures from a reference until the sum crosses a limit.

## What the name hides

The reference level and spread, and the limit, which trade late alarms against false ones.
The slack and the limit are counted in reference standard deviations.
That it assumes one level before and one after: a slow drift or a seasonal cycle raises alarms with no change behind them.

## In maths

```text
z_t = (x_t − μ₀) / σ₀;  S_t = max(0, S_{t−1} + z_t − k); alarm at the first t with S_t > h
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `series` | (time) | `{value}` |
| input | `mean` | scalar | `{value}` |
| input | `variance` | scalar | `{value}2` |
| output | `alarm` | (time) | `1` |

Settings: `slack` = `0.5`, `limit` = `5.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `first_crossing` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `3*T` | illustrative |
| memory | `T` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `compare_two_detectors`, clause `compare_detectors_on_same_scenes`: wrong answer (asked for difference_at_significance; it gives first_crossing).
- `detect_methane_plume`, clause `detect_plume`: wrong answer (asked for false_alarm_rate_at_most; it gives first_crossing).
- `find_emission_change`, clause `detect_flux_change`: admitted. It is in the plan selection chose.
- `is_the_twin_error_only_noise`, clause `test_twin_error_structure`: wrong answer (asked for residuals_are_not_noise; it gives first_crossing).
- `test_the_red_noise_generator`, clause `check_generator_variance`: wrong answer (asked for within_sampling_error; it gives first_crossing).
- `when_the_river_began_to_rise`, clause `flag_the_rise`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: cusum, change point.

## Other notations

```tex
z_t = \frac{x_t - \mu_0}{\sigma_0}
S_t = \max(0, S_{t-1} + z_t - k)
```

```numpy
z = (series[t] - mean) / np.sqrt(variance)
s = max(0.0, s + z - slack)
```

## Principles it rests on

- `multiple_comparisons`: A value that is rare in one cell is common somewhere among many cells, so a threshold must be set for the whole field.

## Sources

- Page (1954), Biometrika 41, 100–115
