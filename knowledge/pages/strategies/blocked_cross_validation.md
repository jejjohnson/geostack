# blocked_cross_validation

Taught in: scientific ml (chapter 16), modelling (chapter 13).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `estimation`.
Rung: algorithm.
Layer: general.

Estimate how a model will do on new data by holding out whole blocks, in space, in time or by site, and never single samples.

## What the name hides

The blocks, which must be at least as large as the reach of the correlation in the data; hold out random pixels of one scene and the score measures memory.
That the score answers for the kind of newness the blocks imitate and no other.

## In maths

```text
score = (1 / B) Σ_b L(model fitted without block b; block b)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `data` | (sample, feature) | `{value}` |
| input | `block` | (sample) | `1` |
| output | `score` | scalar | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `error_on_unseen_blocks` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `B*K*F` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: cross validation, k-fold, GroupKFold, block split, spatial split, holdout.

## Other notations

```tex
\text{score} = \frac{1}{B} \sum_{b=1}^{B} \mathcal{L}(\hat{\gvect{\theta}}_{-b}; \mathcal{D}_b)
```

```sklearn
scores = cross_val_score(model, features, targets, groups=block, cv=GroupKFold(n_splits=5))
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
