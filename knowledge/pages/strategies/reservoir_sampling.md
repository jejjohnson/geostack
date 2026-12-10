# reservoir_sampling

Taught in: algorithms (chapter 23).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `filtering`.
Rung: primitive.
Layer: general.

Keep a fair sample of fixed size from a stream whose length is not known beforehand.

## What the name hides

That every item ends in the sample with the same chance only if the replacement rule is followed exactly.
And that it samples items, so a stream with many readings from one place gives a sample with many readings from that place.

## In maths

```text
keep item t with probability k / t, in the place of a kept item drawn at random
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({element}) | `{value}` |
| output | `sample` | ({kept}) | `{value}` |

Settings: `k` = `1000`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `uniform_sample` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*n` | illustrative |
| memory | `k` | illustrative |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`Reservoir`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-patcher/src/geopatcher/_src/spatial/aggregation.py#L1694) in `packages/geotoolz-patcher/src/geopatcher/_src/spatial/aggregation.py`

How the code differs from this entry:
An aggregation over patches: it returns at most k values drawn evenly from every finite value of every patch.

## Other notations

```tex
P(\text{item } t \text{ is kept}) = \frac{k}{t}
```

```python
sample = np.where(np.arange(k) == j, item, sample)  # j = rng.integers(0, t + 1)
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
