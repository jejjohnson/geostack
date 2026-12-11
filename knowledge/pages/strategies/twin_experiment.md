# twin_experiment

Also called: observing system simulation experiment, OSSE.

Taught in: modelling (chapter 11).

Lives: in memory.

Verb: `verify`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Test a method where the truth is known: make a truth with a model, make observations of it, run the method on those, and compare with the truth.

## What the name hides

That the truth and the method often share the same model, an identical twin, which hides every error of that model and flatters the method.
The noise added is the noise assumed, so its form is not tested either.

## In maths

```text
truth x → y = h(x) + ε → x̂ = method(y);  error = x̂ − x
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `truth` | (cell) | `{value}` |
| output | `error` | (cell) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `meta_answer` | `error_against_a_known_truth` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*F*N` | illustrative |
| memory | `3*N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `is_the_twin_error_only_noise`, clause `run_mapping_twin`: admitted. It is in the plan selection chose.
- `twin_experiment_for_mapping`, clause `run_mapping_twin`: admitted. It is in the plan selection chose.
- `verify_qg_order_of_accuracy`, clause `check_qg_order`: wrong answer (asked for observed_order_matches_the_design; it gives error_against_a_known_truth).

## In GeoStack

**jejjohnson/sesmax** (GeoModels), read.
- [`twin`](https://github.com/jejjohnson/sesmax/blob/d3e0920d60b2a1da359005385f554ef3a3fcbc39/packages/sesmax-experiment/src/sesmax_experiment/_src/problem/twin.py#L67) in `packages/sesmax-experiment/src/sesmax_experiment/_src/problem/twin.py`

## Other notations

```tex
\vect{y} = h(\vect{x}) + \gvect{\varepsilon}
\hat{\vect{x}} = \op{method}(\vect{y})
\vect{e} = \hat{\vect{x}} - \vect{x}
```

```python
error = method(observe(truth) + noise) - truth
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
