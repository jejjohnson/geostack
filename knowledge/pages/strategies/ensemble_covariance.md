# ensemble_covariance

Taught in: numerical methods (chapter 28).

Verb: `estimation`.
Rung: primitive.
Layer: general.

Error covariance of an analysis, from the spread of an ensemble of analyses.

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

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `E*N` | illustrative |
| memory | `E*N` | illustrative |

## In GeoStack

**jejjohnson/vardax** (GeoML), read.
- [`EnsembleCovariance`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/posterior/ensemble.py#L18) in `src/vardax/_src/posterior/ensemble.py`
