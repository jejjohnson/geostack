# grid_convergence_test

Also called: convergence study, order of accuracy test.

Taught in: numerical methods (chapter 24), engineering (chapter 5).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `estimation`.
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

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `certificate` | `observed_order_matches_the_design` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `4*F*P` | illustrative |
| memory | `P` | illustrative |
| accuracy | `0.0` | illustrative |

## Other notations

```tex
['p = \\log_2 \\frac{e(h)}{e(h / 2)}']
```

```numpy
order = np.log2(errors[:-1] / errors[1:])
```
