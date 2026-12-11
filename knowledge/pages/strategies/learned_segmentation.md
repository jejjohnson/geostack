# learned_segmentation

Taught in: scientific ml (chapter 4).

Verb: `mask`, a kind of `classification`.
Rung: model.
Layer: general.

A fitted network that labels each cell from its neighbourhood.

## What the name hides

The labels it was trained on, which someone drew with their own idea of where a plume ends, and the neighbourhood it sees, which sets the smallest and the largest object it can find.

## In maths

```text
m = g_θ(a)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{amount}` |
| output | `mask` | (cell) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `one_label_per_cell` | `trained_model_available` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1e4*P` | illustrative |
| memory | `100*P` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `estimate_heat_return_period`, clause `mark_exceedances`: wrong answer (needs trained_model_available = True; declared False).
- `estimate_methane_flux`, clause `mask_plume`: undetermined (needs trained_model_available, which the sentence does not declare).
- `find_heatwave_events`, clause `mark_hot_days`: wrong answer (needs trained_model_available = True; declared False).
- `map_flood_extent`, clause `classify_flooded_cells`: wrong answer (asked for probability_per_cell; it gives one_label_per_cell).
- `mask_a_flood_with_a_threshold`, clause `mask_flooded_cells`: wrong answer (needs trained_model_available = True; declared False).
- `track_ocean_eddies`, clause `mark_eddy_cells`: undetermined (needs trained_model_available, which the sentence does not declare).

## In GeoStack

Searched for and not found.
Searched: plumax, radtrax and geotoolz at the commits above, for "unet", "segmentation model" and "segformer". geoops.learn wraps scikit-learn estimators and any callable as operators (SklearnOp, ModelOp); there is no fitted plume-segmentation network.

## Other notations

```tex
m = g_{\gvect{\theta}}(\vect{a})
```

```python
mask = model(field) > 0.5
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
