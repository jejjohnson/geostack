# gpd_poisson_return_period

Also called: peaks over threshold return period.

Verb: `summarise_distribution`, a kind of `transformation`.
Rung: primitive.
Layer: general.

How long passes on average between two peaks above a level, from the rate of peaks over a threshold and a generalised Pareto distribution of their excess.

## What the name hides

The threshold, which is a fixed entry of the parameters here and is a choice: too low and the family does not hold, too high and few peaks are left.

## In maths

```text
T(z; u) = 1 / (λ(u) [1 + ξ (z − z₀) / σ]^(−1/ξ)),  λ(u) = exp(β₀ + β₁ u);  σ_T² = ∇T ᵀ Σ_θ ∇T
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

- `estimate_heat_return_period`, clause `read_block_return_period`: unbound (no binding from the clause's nouns to its contract). A feasible plan uses it, but a faster one was chosen.
- `estimate_heat_return_period`, clause `read_exceedance_return_period`: admitted. A feasible plan uses it, but a faster one was chosen.

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`gpd_return_level`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/primitives/gpd.py#L246) in `packages/pyrox-xtreme/src/pyrox_xtreme/primitives/gpd.py`
- [`hpp_return_period`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/point_processes/primitives/hpp.py#L192) in `packages/pyrox-xtreme/src/pyrox_xtreme/point_processes/primitives/hpp.py`

How the code differs from this entry:
The two halves exist apart: a level for a period from the Pareto part, and a waiting time from a constant rate.
Nothing joins them, moves the rate with a covariate, or returns an error.

## Other notations

```scipy
1 / (rate * stats.genpareto.sf(level - threshold, shape, scale=scale))
```

## Concepts it rests on

- `extreme_value_limit`: The largest of many values, and the excess over a high threshold, follow a known family only in the limit of many values or a high threshold.
- `independence_of_extremes`: Extreme values come in runs, so the values above a threshold are not independent until one is kept from each run.
- `error_propagation`: The error of a product is dominated by its least certain factor.
