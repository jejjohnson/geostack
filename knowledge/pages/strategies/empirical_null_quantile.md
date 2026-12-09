# empirical_null_quantile

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: primitive.
Layer: general.

The value a statistic exceeds with probability α when there is no signal, from simulated draws without one.

## What the name hides

That the draws without a signal must have the noise of the real fields, its correlation in space included, and that a quantile far in the tail needs many draws: the 0.999 quantile rests on one draw in a thousand.

## In maths

```text
q = the (1 − α) quantile of T(ε_s) over draws ε_s of the noise alone
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `statistics` | (draw) | `{statistic}` |
| output | `quantile` | scalar | `{statistic}` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Where it is used

A step of [`connected_excess_test`](connected_excess_test.md).

## In GeoStack

**jejjohnson/plumax** (GeoModels), read.
- [`null_pvalue`](https://github.com/jejjohnson/plumax/blob/2a337fc68a48c6e2b15ed0570c6f9c4aafc48276/src/plumax/vetting/_src/null.py#L147) in `src/plumax/vetting/_src/null.py`
- [`null_masks`](https://github.com/jejjohnson/plumax/blob/2a337fc68a48c6e2b15ed0570c6f9c4aafc48276/src/plumax/vetting/_src/null.py#L32) in `src/plumax/vetting/_src/null.py`

How the code differs from this entry:
The code returns the share of null draws that score at least as well as the candidate, a p-value, where the entry returns the quantile to compare with.
They decide the same way.
The null draws are rotated and shifted copies of the candidate's mask inside the same scene, not simulated noise, so the null keeps the scene's real clutter.

## Other notations

```tex
q = Q_{1 - \alpha} \{ T(\gvect{\varepsilon}^{(s)}) \}_{s=1}^{S}
```

```numpy
np.quantile(null_statistics, 1 - alpha)
```
