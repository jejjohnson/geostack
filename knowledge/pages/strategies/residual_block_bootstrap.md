# residual_block_bootstrap

Also called: moving block bootstrap.

Taught in: maths (chapter 8).

Lives: in memory.

Verb: `regress`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

A name for a loop around a fit: take the misfits of the fit, draw them again in runs of neighbours, add them back to the fitted values, and fit again; the spread of the fits is the error of the weights.

## What the name hides

The length of a run, which has to be longer than the misfits remember and much shorter than the record: too short and the interval is too narrow, too long and there are too few runs to draw from.
That the form of the model is taken as right, so a curve fitted as a line gets a tight interval around the wrong slope.
And that the samples must be evenly spaced, or a run of neighbours means nothing.

## Steps

The name stands for these steps, joined by `for_each`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`ordinary_least_squares`](ordinary_least_squares.md) | `regress` | Fit the weights of a linear model by making the sum of squared misfits as small as it can be. |
| 2 | [`resample_with_replacement`](resample_with_replacement.md) | `simulation` | A new sample of the same size, drawn from the members of the sample with repeats allowed. |

## In maths

```text
β̂ = fit(X, y);  r = y − X β̂;  y*_b = X β̂ + r*_b, with r*_b made of runs of L neighbours of r;  β_b = fit(X, y*_b),  b = 1 … B
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `features` | ({sample}, feature) | `{value}` |
| input | `targets` | ({sample}) | `{signal}` |
| output | `weights` | (feature) | `{signal}` |
| output | `draws` | (draw, feature) | `{signal}` |

Settings: `block_length` = `24`, `resamples` = `1000`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `calibrated_interval` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `B*2*n*p**2` | illustrative |
| memory | `B*p + n*p` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `estimate_detection_probability`, clause `fit_detection_curve`: wrong answer (asked for probability_of_an_outcome; it gives calibrated_interval).
- `estimate_sea_level_trend`, clause `fit_sea_level_trend`: admitted. It is in the plan selection chose.
- `find_dominant_tides`, clause `fit_tidal_harmonics`: wrong answer (asked for least_squared_misfit; it gives calibrated_interval).
- `fit_a_background_model_by_minibatches`, clause `fit_background_model`: wrong answer (asked for least_squared_misfit; it gives calibrated_interval).
- `heatwave_chance_by_soil_moisture`, clause `heatwave_chance_by_deficit`: wrong answer (asked for probability_of_an_outcome; it gives calibrated_interval).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for "bootstrap", "block" with "resample", and "moving_block".
The only hit is the start-up of a multistep integrator in integrix, which is another use of the word.

## Other notations

```tex
\vect{r} = \vect{y} - \mat{X} \hat{\gvect{\beta}}
\vect{y}^{(b)} = \mat{X} \hat{\gvect{\beta}} + \vect{r}^{(b)}
```

```numpy
starts = rng.integers(0, n - L + 1, size=n // L + 1)
resampled = np.concatenate([residual[s:s + L] for s in starts])[:n]
draw = np.linalg.lstsq(features, fitted + resampled, rcond=None)[0]
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Künsch (1989), Ann. Statist. 17, 1217–1241
