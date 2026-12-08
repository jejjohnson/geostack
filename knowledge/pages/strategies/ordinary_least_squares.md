# ordinary_least_squares

Also called: linear regression.

Taught in: numerical methods (chapter 2), maths (chapter 8), scientific ml (chapter 2).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `estimation`.
Rung: algorithm.
Layer: general.

Fit the weights of a linear model by making the sum of squared misfits as small as it can be.

## What the name hides

That every observation is trusted equally and the errors are independent; one outlier, or errors that grow with the signal, pull the fit.
That the inputs are taken as exact.
And that the quoted error of the weights is right only if the model is.

## In maths

```text
β̂ = argmin_β ‖y − X β‖² = (XᵀX)⁻¹ Xᵀ y
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `features` | (sample, feature) | `{value}` |
| input | `targets` | (sample) | `{signal}` |
| output | `weights` | (feature) | `{signal}` |

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `least_squared_misfit` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `2*n*p**2` | illustrative |
| memory | `n*p` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Other notations

```tex
['\\hat{\\gvect{\\beta}} = \\mathrm{argmin}_{\\gvect{\\beta}} \\Vert \\vect{y} - \\mat{X} \\gvect{\\beta} \\Vert_2^2']
```

```numpy
weights, residual, rank, singular_values = np.linalg.lstsq(features, targets, rcond=None)
```

## Concepts it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
