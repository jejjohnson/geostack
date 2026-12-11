# grid_convergence_test

Also called: convergence study, order of accuracy test.

Taught in: numerical methods (chapter 24), engineering (chapter 5).

Lives: in memory.

Verb: `verify`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Measure the order of a numerical scheme by running it on finer and finer grids against a known answer, and reading the slope of the error.

## What the name hides

That the exact answer is known, which it is only for made-up problems; the test checks the code, not the model.
That the grids are fine enough for the leading error to dominate, and coarse enough for rounding not to.

## In maths

```text
p = log(e(h) / e(h / 2)) / log 2
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `errors` | ({grid}) | `{value}` |
| input | `spacings` | ({grid}) | `{length}` |
| output | `order` | scalar | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `certificate` | `observed_order_matches_the_design` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4*F*P` | illustrative |
| memory | `P` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `is_the_twin_error_only_noise`, clause `run_mapping_twin`: wrong answer (asked for error_against_a_known_truth; it gives observed_order_matches_the_design).
- `twin_experiment_for_mapping`, clause `run_mapping_twin`: wrong answer (asked for error_against_a_known_truth; it gives observed_order_matches_the_design).
- `verify_qg_order_of_accuracy`, clause `check_qg_order`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/pipekit** (Core), read.
- [`observed_order`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-array/src/pipekit_array/testing/_oracles.py#L396) in `packages/pipekit-array/src/pipekit_array/testing/_oracles.py`
- [`assert_order`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-array/src/pipekit_array/testing/_oracles.py#L350) in `packages/pipekit-array/src/pipekit_array/testing/_oracles.py`

**jejjohnson/sesmax** (GeoModels), read.
- [`convergence`](https://github.com/jejjohnson/sesmax/blob/d3e0920d60b2a1da359005385f554ef3a3fcbc39/packages/sesmax-testing/src/sesmax_testing/_src/checks/convergence.py#L25) in `packages/sesmax-testing/src/sesmax_testing/_src/checks/convergence.py`

## Other notations

```tex
p = \log_2 \frac{e(h)}{e(h / 2)}
```

```numpy
order = np.log2(errors[:-1] / errors[1:])
```
