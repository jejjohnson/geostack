# linear_error_propagation

Also called: delta method.

Taught in: numerical methods (chapter 29), maths (chapter 8), geospatial (chapter 16).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `estimation`.
Rung: primitive.
Layer: general.

Carry the uncertainty of inputs to an output through the slope of the function that joins them.

## What the name hides

That the function is close to a straight line over the spread of the inputs; where it curves, the output's spread and even its mean are wrong.
And that inputs with related errors need the whole covariance, not the variances alone.

## In maths

```text
Σ_y ≈ J Σ_x Jᵀ, with J the Jacobian of the function at the inputs' mean
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `input_covariance` | ({input}, {input}) | `{value}2` |
| output | `output_covariance` | ({output}, {output}) | `{signal}2` |

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `first_order_spread` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `n**2 * m` | illustrative |
| memory | `n*m` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Other notations

```tex
['\\gmat{\\Sigma}_y \\approx \\mat{J} \\gmat{\\Sigma}_x \\mat{J}^\\top']
```

```jax
jacobian = jax.jacfwd(function)(mean); output_covariance = jacobian @ input_covariance @ jacobian.T
```

## Concepts it rests on

- `linearisation`: A linear model of a nonlinear measurement holds only while the signal is small.
- `error_propagation`: The error of a product is dominated by its least certain factor.
