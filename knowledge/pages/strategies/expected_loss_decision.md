# expected_loss_decision

Taught in: scientific ml (chapter 20).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `classification`.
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

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `plan` | `least_expected_loss` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `n*k` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Other notations

```tex
['a^\\star = \\mathrm{argmin}_a \\sum_s L(a, s) p(s \\mid \\vect{y})']
```

```numpy
action = np.argmin(probability @ loss.T, axis=1)
```
