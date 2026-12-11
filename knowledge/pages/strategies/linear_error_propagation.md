# linear_error_propagation

Also called: delta method.

Taught in: numerical methods (chapter 29), maths (chapter 8), geospatial (chapter 16).

Lives: in memory.

Verb: `propagate_uncertainty`, a kind of `estimation`.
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

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `spread_through_a_function` | `linear_regime` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n**2 * m` | illustrative |
| memory | `n*m` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `probability_of_a_record_summer`, clause `estimate_record_probability`: wrong answer (asked for probability_of_a_rare_event; it gives spread_through_a_function).
- `propagate_wind_error_to_flux`, clause `propagate_wind_error`: wrong answer (needs linear_regime = True; declared False).
- `rank_qg_parameter_sensitivity`, clause `rank_qg_parameters`: wrong answer (asked for share_of_output_variance; it gives spread_through_a_function).
- `uncertainty_of_return_levels`, clause `return_level_uncertainty`: wrong answer (needs linear_regime = True; declared False).

## In GeoStack

**jejjohnson/plumax** (GeoModels), read.
- [`transport_covariance`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/lagrangian/_src/met_ensemble.py#L142) in `src/plumax/lagrangian/_src/met_ensemble.py`

How the code differs from this entry:
It builds the covariance from an ensemble of footprints applied to one source vector, a sample version of the same idea; no Jacobian is taken.

## Other notations

```tex
\gmat{\Sigma}_y \approx \mat{J} \gmat{\Sigma}_x \mat{J}^\top
```

```jax
jacobian = jax.jacfwd(function)(mean)
output_covariance = jacobian @ input_covariance @ jacobian.T
```

## Principles it rests on

- `linearisation`: A linear model of a nonlinear measurement holds only while the signal is small.
- `error_propagation`: The error of a product is dominated by its least certain factor.
