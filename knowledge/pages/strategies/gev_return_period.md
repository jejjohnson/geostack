# gev_return_period

Also called: return period, recurrence interval.

Verb: `summarise_distribution`, a kind of `transformation`.
Rung: primitive.
Layer: general.

How many blocks pass on average between two block maxima above a level, from the parameters of a generalised extreme value distribution.

## What the name hides

That with a trend the answer is a different number for every block, and that its error here is carried through from the parameters by a first-order formula.

## In maths

```text
T(z; u) = 1 / (1 − G(z; μ₀ + μ₁ u, σ, ξ)),  G(z) = exp(−[1 + ξ (z − μ) / σ]^(−1/ξ));  σ_T² = ∇T ᵀ Σ_θ ∇T
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `parameters` | (param) | `{parameter}` |
| input | `covariance` | (param, param) | `{parameter}` |
| input | `level` | scalar | `{value}` |
| input | `covariate` | ({epoch}) | `{covariate}` |
| output | `period` | ({epoch}) | `{time}` |
| output | `variance` | ({epoch}) | `{time}2` |

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `calibrated_interval` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `100*p` | illustrative |
| memory | `p*p` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `estimate_heat_return_period`, clause `read_block_return_period`: admitted. It is in the plan selection chose.
- `estimate_heat_return_period`, clause `read_exceedance_return_period`: unbound (no binding from the clause's nouns to its contract). It is in the plan selection chose.

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`nonstationary_return_period`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/primitives/nonstationary.py#L137) in `packages/pyrox-xtreme/src/pyrox_xtreme/primitives/nonstationary.py`
- [`gev_return_level`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/primitives/gev.py#L279) in `packages/pyrox-xtreme/src/pyrox_xtreme/primitives/gev.py`

How the code differs from this entry:
With a trend it gives one effective period over a run of blocks, from their average chance of exceeding the level, not a period at each time asked.
It returns no error.

## Other notations

```scipy
1 / stats.genextreme.sf(level, -shape, loc=location, scale=scale)
```

## Concepts it rests on

- `extreme_value_limit`: The largest of many values, and the excess over a high threshold, follow a known family only in the limit of many values or a high threshold.
- `error_propagation`: The error of a product is dominated by its least certain factor.
