# monte_carlo_estimate

Taught in: algorithms (chapter 22), numerical methods (chapter 6).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `estimation`.
Rung: algorithm.
Layer: general.

Estimate an average over a distribution by averaging over random draws from it.

## What the name hides

That the error falls only as one over the square root of the number of draws: a hundred times the work for one more digit.
That the draws must be independent, or the stated error is too small.
And that rare events that matter are rarely drawn.

## In maths

```text
Î = (1 / n) Σ_i f(x_i), with x_i drawn from p;  se = s / √n
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `draws` | (draw) | `{value}` |
| output | `estimate` | scalar | `{value}` |
| output | `standard_error` | scalar | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `mean_with_standard_error` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n*F` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

**jejjohnson/integrix** (Core), read.
- [`monte_carlo`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/expect/_expectation.py#L67) in `src/integrix/_src/expect/_expectation.py`

## Other notations

```tex
\hat{I} = \frac{1}{n} \sum_{i=1}^{n} f(\vect{x}_i)
\op{se}(\hat{I}) = \frac{s}{\sqrt{n}}
```

```numpy
estimate = draws.mean()
standard_error = draws.std(ddof=1) / np.sqrt(draws.size)
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
- `error_propagation`: The error of a product is dominated by its least certain factor.
