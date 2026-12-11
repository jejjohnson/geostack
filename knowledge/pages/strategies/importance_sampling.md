# importance_sampling

Taught in: scientific ml (chapter 11), algorithms (chapter 22).

Lives: in memory.

Verb: `propagate_uncertainty`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Estimate an average over one distribution from draws of another, by weighting each draw by how much more likely it is under the first.

## What the name hides

That the proposal covers everywhere the target has weight; where it does not, the estimate is confidently wrong.
A handful of draws can carry nearly all the weight, and the effective number of draws says so.

## In maths

```text
Î = Σ_i w_i f(x_i) / Σ_i w_i,  w_i = p(x_i) / q(x_i);  n_eff = (Σ w_i)² / Σ w_i²
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `draws` | (draw) | `{value}` |
| input | `log_weights` | (draw) | `1` |
| output | `estimate` | scalar | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `weighted_mean_with_effective_size` | none |
| `point_value` | `probability_of_a_rare_event` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n*F` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `probability_of_a_record_summer`, clause `estimate_record_probability`: admitted. It is in the plan selection chose.
- `propagate_wind_error_to_flux`, clause `propagate_wind_error`: wrong answer (asked for spread_through_a_function; it gives weighted_mean_with_effective_size, probability_of_a_rare_event).
- `rank_qg_parameter_sensitivity`, clause `rank_qg_parameters`: wrong answer (asked for share_of_output_variance; it gives weighted_mean_with_effective_size, probability_of_a_rare_event).
- `uncertainty_of_return_levels`, clause `return_level_uncertainty`: wrong answer (asked for spread_through_a_function; it gives weighted_mean_with_effective_size, probability_of_a_rare_event).

## In GeoStack

**jejjohnson/integrix** (Core), read.
- [`importance`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/expect/_expectation.py#L231) in `src/integrix/_src/expect/_expectation.py`

**jejjohnson/plumax** (GeoModels), read.
- [`ess_report`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/population/_src/importance.py#L267) in `src/plumax/population/_src/importance.py`

## Other notations

```tex
\hat{I} = \frac{\sum_i w_i f(\vect{x}_i)}{\sum_i w_i}
w_i = \frac{p(\vect{x}_i)}{q(\vect{x}_i)}
```

```numpy
weights = np.exp(log_weights - log_weights.max())
estimate = weights @ values / weights.sum()
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
