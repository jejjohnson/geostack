# connected_excess_test

Also called: cluster-size test, cluster-extent threshold.

Verb: `detect`, a kind of `classification`.
Rung: algorithm.
Layer: general.

A name for three steps: mark the cells above k background standard deviations, find the largest group of marked cells that touch, and say yes when it is larger than noise alone makes it in a share α of fields.

## What the name hides

That the size limit has no formula: it comes from simulating fields of noise of the same shape, so the test is as good as that noise model.
And that it looks for a signal that is spread over neighbouring cells, so it is blind to one bright cell.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`threshold_above_background`](threshold_above_background.md) | `mask` | Mark the cells that stand more than k background standard deviations above the median. |
| 2 | [`connected_components`](connected_components.md) | `traversal` | Group the marked elements that touch each other, by visiting neighbours from each unvisited element. |
| 3 | [`empirical_null_quantile`](empirical_null_quantile.md) | `estimate_statistics` | The value a statistic exceeds with probability α when there is no signal, from simulated draws without one. |

## In maths

```text
d = [max_g |g| > n*],  g the connected groups of {i : a_i > median(a) + k σ},  n* = the (1 − α) quantile of max_g |g| over S fields of noise
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{amount}` |
| output | `decision` | scalar | `1` |

Settings: `false_alarm_rate` = `None`, `k` = `2.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `boolean` | `false_alarm_rate_at_most` | `noise` = gaussian |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*P*(S + 1)` | illustrative |
| memory | `4*P` | measured, `scipy` notation, in `geobench/costs/second_batch.json` |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `empty_and_leaking_scenes_v1` | referee | matched_filter → connected_excess_test | sees 90% of sources from 50 kg h⁻¹ | `evidence/geobench/empty_and_leaking_scenes_v1.json` |

| Source rate (kg h⁻¹) | 25 | 30 | 40 | 50 | 60 |
| --- | --- | --- | --- | --- | --- |
| Scenes detected | 11% | 30% | 79% | 98% | 100% |

On `empty_and_leaking_scenes_v1`, 100 scenes per rate; false alarms in 2 of 200 empty scenes.

## Where it is used

- `compare_two_detectors`, clause `compare_detectors_on_same_scenes`: wrong answer (asked for difference_at_significance; it gives false_alarm_rate_at_most).
- `detect_methane_plume`, clause `detect_plume`: admitted. A feasible plan uses it, but a faster one was chosen.
- `find_emission_change`, clause `detect_flux_change`: wrong answer (asked for first_crossing; it gives false_alarm_rate_at_most).
- `is_the_twin_error_only_noise`, clause `test_twin_error_structure`: wrong answer (asked for residuals_are_not_noise; it gives false_alarm_rate_at_most).
- `test_the_red_noise_generator`, clause `check_generator_variance`: wrong answer (asked for within_sampling_error; it gives false_alarm_rate_at_most).
- `when_the_river_began_to_rise`, clause `flag_the_rise`: wrong answer (asked for first_crossing; it gives false_alarm_rate_at_most).

## In GeoStack

Searched for and not found.
Searched: plumax, radtrax and geotoolz at the commits above, for "cluster size", "cluster extent", "family-wise", "Bonferroni" and "Šidák".
The steps exist apart (geoops threshold_mask and label_components, plumax null_pvalue); nothing sets a size limit for a whole scene at a false-alarm rate. plumax.vetting tests one candidate's spectrum, which is a later question.

## Other notations

```tex
d = [\max_g \vert g \vert > n^\star]
n^\star = Q_{1 - \alpha} \{ \max_g \vert g \vert \text{ on noise field } s \}_{s=1}^{S}
```

```scipy
labels, n = ndimage.label(a > median + k * sigma)
np.bincount(labels.ravel())[1:].max() > n_star
```

## Principles it rests on

- `multiple_comparisons`: A value that is rare in one cell is common somewhere among many cells, so a threshold must be set for the whole field.
- `detection_limit`: A test with a fixed false-alarm rate misses signals below a size set by the noise, so no detection is not no source.
- `background_statistics`: A mean and covariance estimated from the data are only valid if most of the data carries no signal.
