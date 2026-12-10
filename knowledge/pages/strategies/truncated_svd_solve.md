# truncated_svd_solve

Taught in: operators (chapter 14).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `inversion`.
Rung: algorithm.
Layer: general.

Invert a linear operator using only the directions it stretches enough to rise above the noise, and leave the rest at zero.

## What the name hides

The number of directions kept, which trades noise against what is thrown away.
That what is thrown away is the fine detail: a sharp source comes back smeared.
And that the part set to zero is an assumption, not a measurement.

## In maths

```text
x̂ = Σ_{i ≤ k} (u_iᵀ y / σ_i) v_i
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `observed` | (obs) | `{signal}` |
| output | `estimate` | ({unknown}) | `{value}` |

Settings: `rank` = `100`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `least_squares_in_the_kept_directions` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `10*m*n**2` | illustrative |
| memory | `3*m*n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

**jejjohnson/gaussx** (Core), read.
- [`randomized_svd`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-sketch/src/gaussx_sketch/_randomized/_svd.py#L28) in `packages/gaussx-sketch/src/gaussx_sketch/_randomized/_svd.py`

How the code differs from this entry:
It gives the truncated factors only; applying them as an inverse is left to the caller.

## Other notations

```tex
\hat{\vect{x}} = \sum_{i=1}^{k} \frac{\vect{u}_i^\top \vect{y}}{\sigma_i} \vect{v}_i
```

```numpy
estimate = (left[:, :k].T @ observed / stretch[:k]) @ patterns[:k]
```

## Principles it rests on

- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.

## Sources

- Hansen (2010), Discrete Inverse Problems, SIAM
