# principal_components

Also called: PCA, EOF analysis, proper orthogonal decomposition.

Taught in: operators (chapter 11), scientific ml (chapter 2).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `transformation`.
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
| input | `samples` | (sample, feature) | `{value}` |
| output | `amplitudes` | (sample, {mode}) | `{value}` |

Settings: `modes` = `10`.

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `most_variance_in_fewest_patterns` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `10*n*p**2` | illustrative |
| memory | `2*n*p` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Other notations

```tex
['\\mat{X} - \\bar{\\vect{x}} = \\mat{U} \\mat{S} \\mat{V}^\\top']
```

```numpy
left, stretch, patterns = np.linalg.svd(samples - samples.mean(axis=0), full_matrices=False)
```

## Concepts it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
