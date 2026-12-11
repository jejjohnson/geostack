# global_mixture

Also called: scene-wide mixture, Otsu-like threshold.

Verb: `mask`, a kind of `classification`.
Rung: primitive.
Layer: general.

Fit two Gaussians to the values of the whole scene, and give each pixel the posterior probability of the class it most likely belongs to.

## What the name hides

That both classes are common enough in the whole scene to make two peaks.
A flood that covers a few per cent of a large scene leaves no peak of its own, and the two Gaussians split the land instead.

## In maths

```text
p(flood | x) = π₁ 𝒩(x; μ₁, σ₁²) / Σ_k π_k 𝒩(x; μ_k, σ_k²),  fitted on every pixel
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{value}` |
| output | `probability` | (cell) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `probability_per_cell` | `bimodal_histogram` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*N` | illustrative |
| memory | `2*N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `estimate_heat_return_period`, clause `mark_exceedances`: wrong answer (asked for one_label_per_cell; it gives probability_per_cell).
- `estimate_methane_flux`, clause `mask_plume`: wrong answer (asked for one_label_per_cell; it gives probability_per_cell).
- `find_heatwave_events`, clause `mark_hot_days`: wrong answer (asked for one_label_per_cell; it gives probability_per_cell).
- `map_flood_extent`, clause `classify_flooded_cells`: wrong answer (needs bimodal_histogram = True; declared False).
- `mask_a_flood_with_a_threshold`, clause `mask_flooded_cells`: wrong answer (asked for one_label_per_cell; it gives probability_per_cell).
- `track_ocean_eddies`, clause `mark_eddy_cells`: wrong answer (asked for one_label_per_cell; it gives probability_per_cell).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`otsu_threshold`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/segment/_src/array.py#L61) in `packages/geotoolz-ops/src/geoops/segment/_src/array.py`
- [`PixelwiseGMM`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/learn/_src/operators.py#L395) in `packages/geotoolz-ops/src/geoops/learn/_src/operators.py`

How the code differs from this entry:
Otsu's threshold over the whole array gives one cut and no probability; the pixelwise Gaussian mixture gives probabilities, fitted on every pixel.
Neither cuts the scene into tiles that hold both classes.

## Other notations

```tex
p(c = 1 \mid x) = \frac{\pi_1 \mathcal{N}(x; \mu_1, \sigma_1^2)}{\sum_k \pi_k \mathcal{N}(x; \mu_k, \sigma_k^2)}
```

```sklearn
probability = GaussianMixture(2).fit(field.reshape(-1, 1)).predict_proba(field.reshape(-1, 1))[:, water]
```

## Principles it rests on

- `bimodality`: A single threshold separates two classes only where the values of both are present and well separated; where one class is rare its peak is lost in the other.
