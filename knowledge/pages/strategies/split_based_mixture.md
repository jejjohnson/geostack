# split_based_mixture

Also called: split-based thresholding, tile-based mixture.

Verb: `mask`, a kind of `classification`.
Rung: algorithm.
Layer: general.

Cut the scene into tiles, keep the tiles whose histogram holds both classes, fit two Gaussians to their values, and give each pixel the posterior probability of the class it most likely belongs to.

## What the name hides

The size of a tile, and the test that a tile holds both classes, which together decide whether a rare class is seen at all.
That the two classes are Gaussian in the value used (decibels, not linear power).
That the same two distributions hold over the whole scene once fitted.

## In maths

```text
p(flood | x) = π₁ 𝒩(x; μ₁, σ₁²) / Σ_k π_k 𝒩(x; μ_k, σ_k²),  (π, μ, σ) fitted on the tiles that hold both classes
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{value}` |
| output | `probability` | (cell) | `1` |

Settings: `tile_size` = `512`, `bimodality_test` = `ashman_d`, `minimum_d` = `2.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `probability_per_cell` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `40*N` | illustrative |
| memory | `2*N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `estimate_heat_return_period`, clause `mark_exceedances`: wrong answer (asked for one_label_per_cell; it gives probability_per_cell).
- `estimate_methane_flux`, clause `mask_plume`: wrong answer (asked for one_label_per_cell; it gives probability_per_cell).
- `find_heatwave_events`, clause `mark_hot_days`: wrong answer (asked for one_label_per_cell; it gives probability_per_cell).
- `map_flood_extent`, clause `classify_flooded_cells`: admitted. It is in the plan selection chose.
- `mask_a_flood_with_a_threshold`, clause `mask_flooded_cells`: wrong answer (asked for one_label_per_cell; it gives probability_per_cell).
- `track_ocean_eddies`, clause `mark_eddy_cells`: wrong answer (asked for one_label_per_cell; it gives probability_per_cell).

## In GeoStack

Searched for and not found.
Searched: geotoolz's segment and learn modules, for "split", "tile", "bimodal" and "ashman".
Otsu's threshold and a pixelwise Gaussian mixture work on the whole array (see the link of global_mixture).

## Other notations

```tex
p(c = 1 \mid x) = \frac{\pi_1 \mathcal{N}(x; \mu_1, \sigma_1^2)}{\sum_k \pi_k \mathcal{N}(x; \mu_k, \sigma_k^2)}
```

```sklearn
mixture = GaussianMixture(2).fit(values[mixed_tiles].reshape(-1, 1))
probability = mixture.predict_proba(field.reshape(-1, 1))[:, water]
```

## Principles it rests on

- `bimodality`: A single threshold separates two classes only where the values of both are present and well separated; where one class is rare its peak is lost in the other.

## Sources

- Martinis, Twele and Voigt (2009), Nat. Hazards Earth Syst. Sci. 9, 303–314
