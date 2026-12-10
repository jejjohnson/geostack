# gev_return_period

Also called: return period, recurrence interval.

Taught in: maths (chapter 15).

Verb: `summarise_distribution`, a kind of `transformation`.
Rung: primitive.
Layer: general.

How many blocks pass on average between two block maxima above a level, from the parameters of a generalised extreme value distribution.

## What the name hides

That with a trend the answer is a different number for every block.
It reads one set of parameters and gives one answer; its error comes from applying it to every draw.

## In maths

```text
T(z; u) = 1 / (1 − G(z; μ₀ + μ₁ u, σ, ξ)),  G(z) = exp(−[1 + ξ (z − μ) / σ]^(−1/ξ))
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `parameters` | (param) | `{parameter}` |
| input | `level` | scalar | `{value}` |
| input | `covariate` | ({epoch}) | `{covariate}` |
| output | `period` | ({epoch}) | `{time}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `best_estimate` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `100*p` | illustrative |
| memory | `p` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `attribute_heatwave_to_warming`, clause `read_probability_ratio`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `estimate_heat_return_period`, clause `read_block_return_period`: admitted. It is in the plan selection chose.
- `estimate_heat_return_period`, clause `read_exceedance_return_period`: wrong answer (asked for calibrated_interval; it gives best_estimate). It is in the plan selection chose.

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`nonstationary_return_period`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/primitives/nonstationary.py#L137) in `packages/pyrox-xtreme/src/pyrox_xtreme/primitives/nonstationary.py`
- [`gev_return_level`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/primitives/gev.py#L279) in `packages/pyrox-xtreme/src/pyrox_xtreme/primitives/gev.py`

How the code differs from this entry:
With a trend it gives one effective period over a run of blocks, from their average chance of exceeding the level, not a period at each time asked.

## Other notations

```tex
T(z; u) = \frac{1}{1 - G(z; \mu_0 + \mu_1 u, \sigma, \xi)}
G(z; \mu, \sigma, \xi) = \exp(-[1 + \xi (z - \mu) / \sigma]^{-1/\xi})
```

```scipy
1 / stats.genextreme.sf(level, -shape, loc=location, scale=scale)
```

## Principles it rests on

- `extreme_value_limit`: The largest of many values, and the excess over a high threshold, follow a known family only in the limit of many values or a high threshold.
