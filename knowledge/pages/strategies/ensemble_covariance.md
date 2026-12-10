# ensemble_covariance

Taught in: numerical methods (chapter 28).

Verb: `estimation`.
Rung: primitive.
Layer: general.

Error covariance of an analysis, from the spread of an ensemble of analyses.

## What the name hides

That E members give a covariance of rank E − 1 at most, so cells far apart seem correlated by chance, and that the spread is too small when the members share an error that none of them samples.

## In maths

```text
Σ_x|y ≈ (1 / (E − 1)) Σ_e (x⁽ᵉ⁾ − x̄)(x⁽ᵉ⁾ − x̄)ᵀ
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `analyses` | (member, cell) | `{value}` |
| output | `variance` | (cell) | `{value}2` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `E*N` | illustrative |
| memory | `E*N` | illustrative |

## In GeoStack

**jejjohnson/vardax** (GeoML), read.
- [`EnsembleCovariance`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/posterior/ensemble.py#L18) in `src/vardax/_src/posterior/ensemble.py`

## Other notations

```tex
\gmat{\Sigma}_{x \mid y} \approx \frac{1}{E - 1} \sum_{e=1}^{E} (\vect{x}^{(e)} - \bar{\vect{x}})(\vect{x}^{(e)} - \bar{\vect{x}})^\top
```

```numpy
variance = analyses.var(axis=0, ddof=1)
```
