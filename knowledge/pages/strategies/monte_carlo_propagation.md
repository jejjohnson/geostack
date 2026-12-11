# monte_carlo_propagation

Also called: sampling propagation.

Verb: `propagate_uncertainty`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Carry the uncertainty of inputs to an output by drawing inputs, pushing each draw through the function, and taking the spread of the outputs.

## What the name hides

The number of draws, which sets how well the spread is known: its error falls only as one over the square root of the draws.
Nothing about the function's shape is assumed, so a curved function is handled, at the cost of many evaluations.

## Steps

The name stands for these steps, joined by `for_each`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`monte_carlo_estimate`](monte_carlo_estimate.md) | `propagate_uncertainty` | Estimate an average over a distribution by averaging over random draws from it. |

## In maths

```text
x⁽ᵏ⁾ ~ p(x),  y⁽ᵏ⁾ = f(x⁽ᵏ⁾),  Σ_y ≈ (1/(K−1)) Σ_k (y⁽ᵏ⁾ − ȳ)(y⁽ᵏ⁾ − ȳ)ᵀ
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `input_covariance` | ({input}, {input}) | `{value}2` |
| output | `output_covariance` | ({output}, {output}) | `{signal}2` |

Settings: `draws` = `10000`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `spread_through_a_function` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `K*F` | illustrative |
| memory | `K` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `probability_of_a_record_summer`, clause `estimate_record_probability`: wrong answer (asked for probability_of_a_rare_event; it gives spread_through_a_function).
- `propagate_wind_error_to_flux`, clause `propagate_wind_error`: admitted. It is in the plan selection chose.
- `rank_qg_parameter_sensitivity`, clause `rank_qg_parameters`: wrong answer (asked for share_of_output_variance; it gives spread_through_a_function).
- `uncertainty_of_return_levels`, clause `return_level_uncertainty`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/integrix** (GeoNumerics), read.
- [`monte_carlo`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/expect/_expectation.py#L67) in `src/integrix/_src/expect/_expectation.py`

How the code differs from this entry:
An expectation from draws already made; drawing the inputs and pushing each through the function are the caller's.

## Other notations

```tex
y^{(k)} = f(\vect{x}^{(k)}), \vect{x}^{(k)} \sim p(\vect{x})
```

```numpy
draws = rng.normal(mean, np.sqrt(variance), size=draws_n)
spread = np.var(function(draws))
```

## Principles it rests on

- `error_propagation`: The error of a product is dominated by its least certain factor.
- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
