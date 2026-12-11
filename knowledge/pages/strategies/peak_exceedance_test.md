# peak_exceedance_test

Also called: maximum test, Šidák-corrected threshold.

Verb: `detect`, a kind of `classification`.
Rung: algorithm.
Layer: general.

Say yes when the largest value of the field, in background standard deviations, is above a threshold set so that noise alone crosses it in a share α of fields.

## What the name hides

That the threshold is for the whole field, not for one cell: with N cells it sits near 4.7 standard deviations for α = 0.01 and N = 10 000, far above the 2 or 3 one would use for a single cell.
And that it treats the cells as independent, which a retrieved field is only roughly.

## In maths

```text
d = [max_i a_i / σ > z],  z = Φ⁻¹((1 − α)^(1/N)),  σ = 1.4826 · median(|a − median(a)|)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{amount}` |
| output | `decision` | scalar | `1` |

Settings: `false_alarm_rate` = `None`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `boolean` | `false_alarm_rate_at_most` | `noise` = gaussian |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `3*P` | illustrative |
| memory | `3*P` | measured, `numpy` notation, in `geobench/costs/second_batch.json` |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `empty_and_leaking_scenes_v1` | referee | matched_filter → peak_exceedance_test | sees 90% of sources from 60 kg h⁻¹ | `evidence/geobench/empty_and_leaking_scenes_v1.json` |

| Source rate (kg h⁻¹) | 25 | 30 | 40 | 50 | 60 |
| --- | --- | --- | --- | --- | --- |
| Scenes detected | 1% | 9% | 46% | 89% | 100% |

On `empty_and_leaking_scenes_v1`, 100 scenes per rate; false alarms in 0 of 200 empty scenes.

## Where it is used

- `compare_two_detectors`, clause `compare_detectors_on_same_scenes`: wrong answer (asked for difference_at_significance; it gives false_alarm_rate_at_most).
- `detect_methane_plume`, clause `detect_plume`: admitted. It is in the plan selection chose.
- `find_emission_change`, clause `detect_flux_change`: wrong answer (asked for first_crossing; it gives false_alarm_rate_at_most).
- `is_the_twin_error_only_noise`, clause `test_twin_error_structure`: wrong answer (asked for residuals_are_not_noise; it gives false_alarm_rate_at_most).
- `test_the_red_noise_generator`, clause `check_generator_variance`: wrong answer (asked for within_sampling_error; it gives false_alarm_rate_at_most).
- `when_the_river_began_to_rise`, clause `flag_the_rise`: wrong answer (asked for first_crossing; it gives false_alarm_rate_at_most).

## In GeoStack

**jejjohnson/radtrax** (GeoModels), read.
- [`detection_threshold`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/retrieval/matched_filter/core.py#L170) in `src/radtrax/retrieval/matched_filter/core.py`
- [`DetectionThreshold`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/geo/matched_filter.py#L543) in `src/radtrax/geo/matched_filter.py`

How the code differs from this entry:
The code gives the threshold for one pixel at a given false-alarm rate, from the covariance and the target and not from the retrieved field.
It does not correct for the number of pixels and does not take the maximum: the caller passes a small rate (its docstring suggests one in a million) and compares each pixel.
The entry's test is that threshold at the rate 1 − (1 − α)^(1/N), applied to the largest pixel.

## Other notations

```tex
d = [\max_i a_i / \sigma > z]
z = \Phi^{-1}((1 - \alpha)^{1/N})
\sigma = 1.4826 \op{median}(\vert \vect{a} - \op{median}(\vect{a}) \vert)
```

```numpy
(a.max() - np.median(a)) / sigma > norm.ppf((1 - alpha) ** (1 / a.size))
```

## Principles it rests on

- `multiple_comparisons`: A value that is rare in one cell is common somewhere among many cells, so a threshold must be set for the whole field.
- `detection_limit`: A test with a fixed false-alarm rate misses signals below a size set by the noise, so no detection is not no source.
- `background_statistics`: A mean and covariance estimated from the data are only valid if most of the data carries no signal.
