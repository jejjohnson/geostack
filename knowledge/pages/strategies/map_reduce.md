# map_reduce

Also called: fold, streaming aggregation.

Taught in: orchestration (chapter 9), orchestration (chapter 3), algorithms (chapter 24).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory, distributed.

Verb: `accumulation`.
Rung: algorithm.
Layer: general.

Apply one function to every piece of a dataset, then combine the results two at a time; with one worker it is a single pass that keeps a running summary.

## What the name hides

That the combining step must give the same answer in any grouping and any order: sums and maxima do, means and medians do not unless they are carried as their parts.
And that one oversized key sends most of the work to one worker.
In one pass, only summaries that can be updated piece by piece qualify; a median or a quantile needs a sketch, and then gives an estimate.

## In maths

```text
y = ⊕_p f(x_p), with ⊕ associative and commutative
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `pieces` | ({piece}, {element}) | `{value}` |
| output | `combined` | scalar | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `same_in_any_order` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n*F / W` | illustrative |
| memory | `B` | illustrative |
| accuracy | `0.0` | illustrative |

## In GeoStack

**jejjohnson/pipekit** (Core), read.
- [`Fold`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/execution/_map.py#L692) in `packages/pipekit-ops/src/pipekit_ops/execution/_map.py`
- [`Map`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/execution/_map.py#L254) in `packages/pipekit-ops/src/pipekit_ops/execution/_map.py`
- [`Reduce`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/operators/_seq.py#L163) in `packages/pipekit-ops/src/pipekit_ops/operators/_seq.py`

## Other notations

```tex
y = \bigoplus_p f(x_p)
```

```python
combined = functools.reduce(combine, map(apply, pieces))
```

## Sources

- Dean and Ghemawat (2008), Commun. ACM 51, 107–113
