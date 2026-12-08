# gauss_quadrature

Taught in: numerical methods (chapter 4).

A seed: a course teaches it, and no sentence uses it yet.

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

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `exact_for_polynomials` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `n*F` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Other notations

```tex
['\\int_{-1}^{1} f(x) \\mathrm{d}x \\approx \\sum_{i=1}^{n} w_i f(x_i)']
```

```numpy
nodes, weights = np.polynomial.legendre.leggauss(8); integral = weights @ f(nodes)
```
