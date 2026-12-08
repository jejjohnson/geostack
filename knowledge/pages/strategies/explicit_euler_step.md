# explicit_euler_step

Also called: forward Euler.

Taught in: numerical methods (chapter 20), maths (chapter 13).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: primitive.
Layer: general.

Advance a state by one step using its rate of change now.

## What the name hides

The step limit set by the fastest process in the model: past it the solution grows without bound, and nothing else warns.
And that the error is proportional to the step, so halving the step only halves it.

## In maths

```text
x_{t+1} = x_t + Δt f(x_t)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `state` | (cell) | `{value}` |
| output | `next_state` | (cell) | `{value}` |

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `first_order_in_the_step` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `F*N` | illustrative |
| memory | `2*N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Other notations

```tex
['\\vect{x}_{t+1} = \\vect{x}_t + \\Delta t f(\\vect{x}_t)']
```

```numpy
next_state = state + step * tendency(state)
```
