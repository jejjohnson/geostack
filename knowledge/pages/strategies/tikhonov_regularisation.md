# tikhonov_regularisation

Also called: ridge regression, damped least squares.

Taught in: operators (chapter 14).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `inversion`.
Rung: algorithm.
Layer: general.

Invert a linear operator while penalising large answers, so that directions the data cannot see are pulled to zero and not blown up.

## What the name hides

The weight of the penalty, which is chosen and decides the answer.
That it is a prior in disguise: a Gaussian one centred on zero, with the same width for every unknown.
And that the answer is biased towards zero everywhere, most where the data say least.

## In maths

```text
x̂ = argmin_x ‖y − A x‖² + λ² ‖x‖² = (AᵀA + λ² I)⁻¹ Aᵀ y
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `observed` | (obs) | `{signal}` |
| output | `estimate` | ({unknown}) | `{value}` |

Settings: `penalty` = `1.0`.

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `penalised_least_squares` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `m*n**2` | illustrative |
| memory | `n**2` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Other notations

```tex
['\\hat{\\vect{x}} = \\mathrm{argmin}_{\\vect{x}} \\Vert \\vect{y} - \\mat{A} \\vect{x} \\Vert_2^2 + \\lambda^2 \\Vert \\vect{x} \\Vert_2^2']
```

```numpy
estimate = np.linalg.solve(A.T @ A + penalty**2 * np.eye(A.shape[1]), A.T @ observed)
```

## Concepts it rests on

- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.
