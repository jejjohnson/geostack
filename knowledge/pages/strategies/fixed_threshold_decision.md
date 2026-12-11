# fixed_threshold_decision

Also called: act above one half, probability threshold.

Taught in: scientific ml (chapter 20).

Lives: in memory.

Verb: `decide`, a kind of `classification`.
Rung: primitive.
Layer: general.

Act wherever the probability of the event is above one half.

## What the name hides

That one half is the expected-loss threshold only when a false alarm and a miss cost the same: with a miss ten times as costly the threshold is one in eleven.
And that there are two actions and two states; a third level of warning has no single threshold.

## In maths

```text
a = 1 if p(event | y) > 1/2, else 0
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `probability` | ({element}, {state}) | `1` |
| output | `action` | ({element}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `plan` | `least_expected_loss` | `losses_symmetric` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `decide_heat_warnings`, clause `choose_heat_warnings`: wrong answer (needs losses_symmetric = True; declared False).
- `decide_which_detections_to_notify`, clause `choose_notifications`: wrong answer (needs losses_symmetric = True; declared False).

## In GeoStack

Searched for and not found.
Searched: The same search as the threshold mask (exceeds_reference): the capability indexes for "exceed", "above" and "threshold"; nothing compares a probability with a level and returns an action, and gaussx's cost_expectation gives the expected cost of one prediction, not a threshold.

## Other notations

```tex
a = \mathbb{1}[p(s_1 \mid \vect{y}) > 1/2]
```

```numpy
action = probability[:, 1] > 0.5
```
