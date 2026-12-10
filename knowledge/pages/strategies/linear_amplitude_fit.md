# linear_amplitude_fit

Also called: generalised least squares amplitude.

Taught in: operators (chapter 1).

Verb: `retrieve`, a kind of `inversion`.
Rung: primitive.
Layer: general.

Amount of a known signature in each sample, by least squares weighted with a given background covariance.

## What the name hides

That the signature is one vector for every sample.
Where a sample's signal grows with its own background level, as an absorption does with brightness, the amount comes out scaled by that level over the mean one.

## In maths

```text
α̂ = (y − μ_y)ᵀ Σ_y⁻¹ t / (tᵀ Σ_y⁻¹ t)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `samples` | (cell, channel) | `{signal}` |
| input | `target` | (channel) | `{signal} / {amount}` |
| input | `mean` | (channel) | `{signal}` |
| input | `covariance` | (channel, channel) | `{signal}2` |
| output | `amount` | (cell) | `{amount}` |

Settings: `ridge` = `0.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `physical_units_per_cell` | `linear_regime` = True |
| `distribution` | `calibrated_interval` | `linear_regime` = True, `noise` = gaussian |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `C**3 + 2*P*C` | illustrative |
| memory | `P*C` | illustrative |
| accuracy | `0.10` | illustrative |

## Where it is used

A step of [`matched_filter`](matched_filter.md).

- `detect_methane_plume`, clause `retrieve_column`: unbound (no binding from the clause's nouns to its contract).
- `estimate_methane_flux`, clause `retrieve_column`: unbound (no binding from the clause's nouns to its contract).

## In GeoStack

**jejjohnson/radtrax** (GeoModels), run.
- [`apply_image`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/matched_filter/core.py#L108) in `src/radtrax/retrieval/matched_filter/core.py`
- [`apply_pixel`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/matched_filter/core.py#L76) in `src/radtrax/retrieval/matched_filter/core.py`
- [`score_std`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/_src/retrieval/score_noise.py#L33) in `src/radtrax/_src/retrieval/score_noise.py`
- [`MatchedFilter`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/geo/matched_filter.py#L233) in `src/radtrax/geo/matched_filter.py`

Run by the bench on `permian_point_source_v1`: the column and its noise; the retrieved field agrees with the NumPy notation to 0.1 % of the noise.
Written from `evidence/geobench/geostack/permian_point_source_v1.json`.

## Other notations

```tex
\gmat{\Sigma}_y \vect{w} = \vect{t}
\hat{\alpha} = \frac{\vect{w}^\top (\vect{y} - \gvect{\mu}_y)}{\vect{w}^\top \vect{t}}
```

```numpy
((y - mu) @ solve(Sigma, t)) / (t @ solve(Sigma, t))
```

## Principles it rests on

- `linearisation`: A linear model of a nonlinear measurement holds only while the signal is small.
