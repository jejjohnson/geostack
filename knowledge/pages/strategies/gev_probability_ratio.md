# gev_probability_ratio

Also called: probability ratio, risk ratio.

Verb: `summarise_distribution`, a kind of `transformation`.
Rung: primitive.
Layer: general.

How many times more likely a block maximum above a level is at one value of the covariate than at another, from the parameters of a generalised extreme value distribution whose location moves with the covariate.

## What the name hides

That the other climate is the fitted one with its covariate set lower, so the answer is only as good as the linear shift with the covariate.
When the level lies beyond the upper end of one distribution the ratio is infinite.
One set of parameters, one answer: its error comes from applying it to every draw.

## In maths

```text
PR = p₁ / p₀,  p_k = 1 − G(z; μ₀ + μ₁ u_k, σ, ξ)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `parameters` | (param) | `{parameter}` |
| input | `level` | scalar | `{value}` |
| input | `covariate` | ({epoch}) | `{covariate}` |
| output | `ratio` | scalar | `1` |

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

- `attribute_heatwave_to_warming`, clause `read_probability_ratio`: admitted. It is in the plan selection chose.
- `estimate_heat_return_period`, clause `read_block_return_period`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `estimate_heat_return_period`, clause `read_exceedance_return_period`: wrong answer (asked for calibrated_interval; it gives best_estimate).

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`nonstationary_return_period`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/primitives/nonstationary.py#L137) in `packages/pyrox-xtreme/src/pyrox_xtreme/primitives/nonstationary.py`

How the code differs from this entry:
It gives return periods at given values of the covariate; the probability ratio is the inverse ratio of two of them, not a function of its own.

## Other notations

```tex
\mathrm{PR} = \frac{1 - G(z; \mu_0 + \mu_1 u_1, \sigma, \xi)}{1 - G(z; \mu_0 + \mu_1 u_0, \sigma, \xi)}
```

```scipy
ratio = stats.genextreme.sf(level, -shape, loc=loc0 + slope * now, scale=scale) / stats.genextreme.sf(level, -shape, loc=loc0 + slope * then, scale=scale)
```

## Principles it rests on

- `extreme_value_limit`: The largest of many values, and the excess over a high threshold, follow a known family only in the limit of many values or a high threshold.
- `counterfactual`: A statement that something became more likely compares the world observed with one never observed, so it rests on a model of how the second differs.

## Sources

- Philip et al. (2020), Adv. Stat. Clim. Meteorol. Oceanogr. 6, 177–203
