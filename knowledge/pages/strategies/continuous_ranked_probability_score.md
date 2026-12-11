# continuous_ranked_probability_score

Also called: CRPS.

Taught in: scientific ml (chapter 19).

Lives: in memory.

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Score a probabilistic forecast against what happened with one number that rewards being both sharp and right, in the units of the variable.

## What the name hides

That it is averaged over many cases before it means anything.
That it mixes sharpness and reliability into one number, so two forecasts with the same score can fail in opposite ways.
For an ensemble, the small-ensemble version must be used or small ensembles are penalised.

## In maths

```text
CRPS(F, y) = ∫ (F(x) − 1[x ≥ y])² dx = E|X − y| − ½ E|X − X′|
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `members` | ({element}, member) | `{value}` |
| input | `observed` | ({element}) | `{value}` |
| output | `score` | ({element}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `proper_score` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n*k**2` | illustrative |
| memory | `n*k` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `drifters_from_their_eddy_centres`, clause `drifter_to_eddy_geodesics`: wrong answer (asked for shortest_path_on_the_ellipsoid; it gives proper_score).
- `estimate_detection_probability`, clause `scale_rates_by_wind`: wrong answer (asked for ratio_per_element; it gives proper_score).
- `forecast_sea_level_anomaly`, clause `score_against_persistence`: wrong answer (asked for beats_reference; it gives proper_score).
- `map_flood_extent`, clause `difference_backscatter`: wrong answer (asked for difference_per_element; it gives proper_score).
- `rank_facilities_by_unreported_methane`, clause `compute_excess_over_reported`: wrong answer (asked for difference_per_element; it gives proper_score).
- `score_an_ssh_ensemble_forecast`, clause `score_ssh_ensemble`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/filterax** (GeoML), read.
- [`crps_ensemble`](https://github.com/jejjohnson/filterax/blob/306fc9279ef9a5e99de9ad739611e611b8d8b3cd/src/filterax/_diagnostics.py#L408) in `src/filterax/_diagnostics.py`

**jejjohnson/geotoolz** (GeoStack), read.
- [`crps_ensemble`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/metrics/_src/distributional.py#L52) in `packages/xrtoolz-ops/src/xrops/metrics/_src/distributional.py`

## Other notations

```tex
\op{CRPS}(F, y) = \mathbb{E} \vert X - y \vert - \frac{1}{2} \mathbb{E} \vert X - X' \vert
```

```numpy
score = np.abs(members - observed[:, None]).mean(1) - 0.5 * np.abs(members[:, :, None] - members[:, None, :]).mean((1, 2))
```

## Sources

- Gneiting and Raftery (2007), J. Am. Stat. Assoc. 102, 359–378
