# continuous_ranked_probability_score

Also called: CRPS.

Taught in: scientific ml (chapter 19).

A seed: a course teaches it, and no sentence uses it yet.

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

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `proper_score` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `n*k**2` | illustrative |
| memory | `n*k` | illustrative |
| accuracy | `0.0` | illustrative |

## Other notations

```tex
["\\op{CRPS}(F, y) = \\mathbb{E} \\vert X - y \\vert - \\frac{1}{2} \\mathbb{E} \\vert X - X' \\vert"]
```

```numpy
score = np.abs(members - observed[:, None]).mean(1) - 0.5 * np.abs(members[:, :, None] - members[:, None, :]).mean((1, 2))
```

## Sources

- Gneiting and Raftery (2007), J. Am. Stat. Assoc. 102, 359–378
