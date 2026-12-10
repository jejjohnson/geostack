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

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `low_loss_on_held_out_data` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `K*B*F` | illustrative |
| memory | `B*F` | illustrative |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

**jejjohnson/vardax** (GeoML), read.
- [`train_step`](https://github.com/jejjohnson/vardax/blob/03554876a7e98a05007057a85b16ab96bc26ac81/src/vardax/_src/training.py#L120) in `src/vardax/_src/training.py`

How the code differs from this entry:
It is the training step of one model, the 4D-Var network, with any optax optimiser; drawing the batches is the caller's.

## Other notations

```tex
\gvect{\theta}^{(i+1)} = \gvect{\theta}^{(i)} - \eta \nabla_{\gvect{\theta}} \mathcal{L}(\gvect{\theta}^{(i)}; \mathcal{D}^{(i)})
```

```optax
updates, opt_state = optimiser.update(grads, opt_state)
params = optax.apply_updates(params, updates)
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
