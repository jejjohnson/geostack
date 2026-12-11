# expected_loss_decision

Taught in: scientific ml (chapter 20).

Lives: in memory.

Verb: `decide`, a kind of `classification`.
Rung: primitive.
Layer: general.

Choose the action whose loss, averaged over what might be true, is smallest.

## What the name hides

The table of losses, which someone has to write down and which decides everything: with a missed event ten times as costly as a false alarm, the right threshold on a probability is one in eleven, not one half.
And that the probabilities are calibrated.

## In maths

```text
a* = argmin_a Σ_s L(a, s) p(s | y)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `probability` | ({element}, {state}) | `1` |
| input | `loss` | ({action}, {state}) | `{cost}` |
| output | `action` | ({element}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `plan` | `least_expected_loss` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n*k` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `decide_heat_warnings`, clause `choose_heat_warnings`: admitted. It is in the plan selection chose.
- `decide_which_detections_to_notify`, clause `choose_notifications`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/gaussx** (Core), read.
- [`cost_expectation`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-infer/src/gaussx_infer/_quadrature/_expectations.py#L366) in `packages/gaussx-infer/src/gaussx_infer/_quadrature/_expectations.py`

How the code differs from this entry:
It gives the expected cost of one prediction under an uncertain state; choosing among actions is left to the caller.

## Other notations

```tex
a^\star = \mathrm{argmin}_a \sum_s L(a, s) p(s \mid \vect{y})
```

```numpy
action = np.argmin(probability @ loss.T, axis=1)
```
