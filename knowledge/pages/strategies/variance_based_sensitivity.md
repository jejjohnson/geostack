# variance_based_sensitivity

Also called: Sobol indices.

Taught in: numerical methods (chapter 29), modelling (chapter 10).

Lives: in memory.

Verb: `propagate_uncertainty`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Say what share of an output's variance each uncertain input accounts for, alone and together with the others.

## What the name hides

The ranges and distributions given to the inputs, which the answer depends on entirely.
That the inputs are independent.
And the cost: thousands of model runs per input, which is why it is usually done on an emulator.

## In maths

```text
S_i = Var(E[y | x_i]) / Var(y)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `outputs` | (draw) | `{value}` |
| input | `input_draws` | (draw, {input}) | `1` |
| output | `index` | ({input}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `share_of_output_variance` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n*p*F` | illustrative |
| memory | `n*p` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `probability_of_a_record_summer`, clause `estimate_record_probability`: wrong answer (asked for probability_of_a_rare_event; it gives share_of_output_variance).
- `propagate_wind_error_to_flux`, clause `propagate_wind_error`: wrong answer (asked for spread_through_a_function; it gives share_of_output_variance).
- `rank_qg_parameter_sensitivity`, clause `rank_qg_parameters`: admitted. It is in the plan selection chose.
- `uncertainty_of_return_levels`, clause `return_level_uncertainty`: wrong answer (asked for spread_through_a_function; it gives share_of_output_variance).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: sobol, sensitivity.
Integrix has Sobol' sequences for integration, and kernellib a sensitivity from derivatives.

## Other notations

```tex
S_i = \frac{\mathbb{V}[\mathbb{E}[y \mid x_i]]}{\mathbb{V}[y]}
```

```salib
index = sobol.analyze(problem, outputs)['S1']
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Sobol' (2001), Math. Comput. Simul. 55, 271–280
