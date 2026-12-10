# standard_error_bound_test

Taught in: engineering (chapter 7).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `detect`, a kind of `classification`.
Rung: primitive.
Layer: general.

Test code that draws random numbers by checking that a statistic of its output lies within a few standard errors of the value it should have.

## What the name hides

The number of standard errors, which sets how often a correct code fails the test; three means once in a few hundred runs.
A tolerance tuned on one seed tests that seed.
And a test this loose misses small biases unless the sample is large.

## In maths

```text
pass when |m̂ − m| ≤ z · s / √n
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `draws` | (draw) | `{value}` |
| output | `passed` | scalar | `1` |

Settings: `z` = `4.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `boolean` | `within_sampling_error` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: standard error.
Integrix returns a standard error with each expectation, and no test helper uses one.

## Other notations

```tex
\vert \hat{m} - m \vert \le z \frac{s}{\sqrt{n}}
```

```numpy
passed = abs(draws.mean() - expected) <= 4.0 * draws.std(ddof=1) / np.sqrt(draws.size)
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
- `multiple_comparisons`: A value that is rare in one cell is common somewhere among many cells, so a threshold must be set for the whole field.
