# principal_components

Also called: PCA, EOF analysis, proper orthogonal decomposition.

Taught in: operators (chapter 11), scientific ml (chapter 2).

Lives: in memory.

Verb: `decompose`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Find the few patterns that hold most of the variance of a dataset, and describe each sample by how much of each pattern it has.

## What the name hides

That the patterns are perpendicular by construction, not by physics, so only the first is safe to interpret.
That they hold variance, which need not be what matters.
And that neighbouring patterns with similar variance mix freely from one sample of data to the next.

## In maths

```text
X − x̄ = U S Vᵀ; the patterns are the rows of Vᵀ and the amplitudes the columns of U S
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `samples` | ({sample}, {feature}) | `{value}` |
| output | `patterns` | ({mode}, {feature}) | `1` |
| output | `amplitudes` | ({sample}, {mode}) | `{value}` |

Settings: `modes` = `10`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `most_variance_in_fewest_patterns` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `10*n*p**2` | illustrative |
| memory | `2*n*p` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `how_ill_conditioned_is_the_background`, clause `spectrum_of_background_covariance`: wrong answer (asked for condition_number; it gives most_variance_in_fewest_patterns).
- `how_ill_posed_are_the_unit_plumes`, clause `spectrum_of_unit_plumes`: wrong answer (asked for condition_number; it gives most_variance_in_fewest_patterns).
- `oscillating_sst_modes`, clause `find_oscillating_sst_modes`: wrong answer (asked for modes_with_one_frequency_each; it gives most_variance_in_fewest_patterns).
- `patterns_of_european_summers`, clause `find_summer_patterns`: admitted. It is in the plan selection chose.
- `patterns_of_simulated_plumes`, clause `find_plume_patterns`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`fit_pca`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/restore/_src/array.py#L516) in `packages/geotoolz-ops/src/geoops/restore/_src/array.py`
- [`eof`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/transforms/_src/eof.py#L10) in `packages/xrtoolz-ops/src/xrops/transforms/_src/eof.py`

**jejjohnson/vardax** (GeoML), read.
- [`eof_basis`](https://github.com/jejjohnson/vardax/blob/03554876a7e98a05007057a85b16ab96bc26ac81/src/vardax/_src/basis/constructors.py#L333) in `src/vardax/_src/basis/constructors.py`

## Other notations

```tex
\mat{X} - \bar{\vect{x}} = \mat{U} \mat{S} \mat{V}^\top
```

```numpy
left, stretch, patterns = np.linalg.svd(samples - samples.mean(axis=0), full_matrices=False)
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
