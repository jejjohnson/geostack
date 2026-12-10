# gauss_quadrature

Taught in: numerical methods (chapter 4).

Lives: in memory.

Verb: `integrate`, a kind of `accumulation`.
Rung: algorithm.
Layer: general.

Integrate a smooth function from its values at a few chosen points, placed so that polynomials of high degree come out exact.

## What the name hides

That the function can be evaluated where the rule asks, which sampled data cannot.
And that it is smooth: a kink or a jump inside the interval brings the accuracy down to that of the simplest rule.

## In maths

```text
∫_{−1}^{1} f(x) dx ≈ Σ_{i=1}^{n} w_i f(x_i), exact for polynomials of degree up to 2n − 1
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values_at_nodes` | ({node}) | `{density}` |
| output | `integral` | scalar | `{total}` |

Settings: `nodes` = `8`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `exact_for_polynomials` | none |
| `point_value` | `integral_of_a_profile` | `evaluable_anywhere` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n*F` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `average_basin_column_over_a_decade`, clause `average_decade_xch4`: wrong answer (asked for mean_of_a_sample; it gives exact_for_polynomials, integral_of_a_profile).
- `column_from_a_profile`, clause `integrate_profile_to_column`: wrong answer (needs evaluable_anywhere = True; declared False).
- `count_sources_seen`, clause `count_distinct_sources`: wrong answer (asked for approximate_count; it gives exact_for_polynomials, integral_of_a_profile).
- `estimate_heat_return_period`, clause `take_annual_maximum`: wrong answer (asked for extreme_of_a_sample; it gives exact_for_polynomials, integral_of_a_profile).
- `estimate_sea_level_trend`, clause `average_sea_level_by_month`: wrong answer (asked for one_value_per_group; it gives exact_for_polynomials, integral_of_a_profile).
- `find_dominant_tides`, clause `combine_harmonic_pairs`: wrong answer (asked for one_value_per_group; it gives exact_for_polynomials, integral_of_a_profile).
- `find_heatwave_events`, clause `summarise_heatwave`: wrong answer (asked for records_with_attributes; it gives exact_for_polynomials, integral_of_a_profile).
- `group_detections_into_sources`, clause `locate_sources`: wrong answer (asked for mean_of_a_sample; it gives exact_for_polynomials, integral_of_a_profile).
- `rank_facilities_by_unreported_methane`, clause `average_detected_rate`: wrong answer (asked for mean_of_a_sample; it gives exact_for_polynomials, integral_of_a_profile).
- `rolling_maximum_temperature`, clause `rolling_seven_day_max`: wrong answer (asked for one_value_per_row; it gives exact_for_polynomials, integral_of_a_profile).
- `smooth_buoy_temperature`, clause `running_mean_31_days`: wrong answer (asked for one_value_per_row; it gives exact_for_polynomials, integral_of_a_profile).
- `track_ocean_eddies`, clause `summarise_eddy`: wrong answer (asked for records_with_attributes; it gives exact_for_polynomials, integral_of_a_profile).

## In GeoStack

**jejjohnson/functax** (Core), read.
- [`sphere_gauss_legendre`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/quad/_sphere.py#L99) in `src/functax/_src/quad/_sphere.py`

How the code differs from this entry:
The Legendre rule is built for latitude on the sphere; there is no plain rule on an interval.

**jejjohnson/gaussx** (Core), read.
- [`gauss_hermite_points`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-infer/src/gaussx_infer/_quadrature/_quadrature.py#L22) in `packages/gaussx-infer/src/gaussx_infer/_quadrature/_quadrature.py`

How the code differs from this entry:
A Hermite rule, for expectations under a Gaussian.

## Other notations

```tex
\int_{-1}^{1} f(x) \mathrm{d}x \approx \sum_{i=1}^{n} w_i f(x_i)
```

```numpy
nodes, weights = np.polynomial.legendre.leggauss(8)
integral = weights @ f(nodes)
```
