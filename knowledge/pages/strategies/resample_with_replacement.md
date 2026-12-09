# resample_with_replacement

Taught in: maths (chapter 8).

Verb: `simulation`.
Rung: primitive.
Layer: general.

A new sample of the same size, drawn from the members of the sample with repeats allowed.

## In maths

```text
x*_i = x_{J_i},  J_i uniform on 1 … n,  i = 1 … n
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `sample` | ({sample}) | `{value}` |
| output | `sample` | ({sample}) | `{value}` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Where it is used

A step of [`bootstrap_interval`](bootstrap_interval.md), [`residual_block_bootstrap`](residual_block_bootstrap.md).

## In GeoStack

Searched for and not found.
Searched: The same search as for the bootstrap interval: the capability indexes for "bootstrap" (nothing) and "resampl" (images and grids only).

## Other notations

```numpy
rng.choice(sample, size=sample.size, replace=True)
```
