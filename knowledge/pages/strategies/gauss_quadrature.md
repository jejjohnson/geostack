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

- `close_a_gulf_stream_heat_budget`, clause `close_the_box_budget`: wrong answer (asked for what_the_terms_do_not_explain; it gives exact_for_polynomials, integral_of_a_profile).
- `column_from_a_profile`, clause `integrate_profile_to_column`: wrong answer (needs evaluable_anywhere = True; declared False).
- `heat_content_of_a_profile`, clause `integrate_temperature_over_depth`: wrong answer (needs evaluable_anywhere = True; declared False).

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
