# stochastic_gradient_descent

Also called: SGD, minibatch training.

Taught in: scientific ml (chapter 9).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `estimation`.
Rung: algorithm.
Layer: general.

Fit the parameters of a model to a large dataset by stepping downhill on the loss of a small random batch at a time.

## What the name hides

The step size and its schedule, which decide whether it converges, where, and how well the result generalises.
That each step follows a noisy slope, so the loss never settles.
And the seed and the order of the batches, which change the answer.

## In maths

```text
θ_{i+1} = θ_i − η ∇_θ ℒ(θ_i; batch_i)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `data` | (sample, feature) | `{value}` |
| output | `params` | (param) | `1` |

Settings: `learning_rate` = `0.001`, `batch_size` = `64`.

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `low_loss_on_held_out_data` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `K*B*F` | illustrative |
| memory | `B*F` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Other notations

```tex
['\\gvect{\\theta}^{(i+1)} = \\gvect{\\theta}^{(i)} - \\eta \\nabla_{\\gvect{\\theta}} \\mathcal{L}(\\gvect{\\theta}^{(i)}; \\mathcal{D}^{(i)})']
```

```optax
updates, opt_state = optimiser.update(grads, opt_state); params = optax.apply_updates(params, updates)
```

## Concepts it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
