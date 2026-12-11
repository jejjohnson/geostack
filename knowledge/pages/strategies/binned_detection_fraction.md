# binned_detection_fraction

Also called: detection rate per bin.

Verb: `regress`, a kind of `estimation`.
Rung: primitive.
Layer: general.

Cut the predictor into bins and give, for each bin, the share of outcomes that were yes.

## What the name hides

The bins, which trade a smooth curve for a noisy one.
That every bin has to hold enough outcomes for its share to mean anything, which a year of overpasses rarely gives at the low and high ends.

## In maths

```text
P̂_k = Σ_{i ∈ bin k} d_i / n_k
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `predictor` | ({sample}) | `{predictor}` |
| input | `outcome` | ({sample}) | `1` |
| output | `weights` | (param) | `one per parameter` |

Settings: `bins` = `10`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `function` | `probability_of_an_outcome` | `well_sampled` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*n` | illustrative |
| memory | `3.02*n` | measured, `numpy` notation, in `geobench/costs/second_batch.json` |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `estimate_detection_probability`, clause `fit_detection_curve`: wrong answer (needs well_sampled = True; declared False).
- `estimate_sea_level_trend`, clause `fit_sea_level_trend`: wrong answer (asked for calibrated_interval; it gives probability_of_an_outcome).
- `find_dominant_tides`, clause `fit_tidal_harmonics`: wrong answer (asked for least_squared_misfit; it gives probability_of_an_outcome).
- `fit_a_background_model_by_minibatches`, clause `fit_background_model`: wrong answer (asked for least_squared_misfit; it gives probability_of_an_outcome).
- `heatwave_chance_by_soil_moisture`, clause `heatwave_chance_by_deficit`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: plumax's population package at the commit above, for "bin", "histogram" and "fraction" among its detection-probability functions.
Every model there is a smooth curve; none is a share per bin.

## Other notations

```tex
\hat{P}_k = \frac{1}{n_k} \sum_{i \in k} d_i
```

```numpy
counts = np.histogram(predictor, bins)[0]
hits = np.histogram(predictor[outcome == 1], bins)[0]
weights = hits / counts
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
