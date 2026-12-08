# variational_inference

Also called: VI, ELBO maximisation.

Taught in: scientific ml (chapter 11).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `fit_distribution`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Approximate a posterior by the member of a simple family that is closest to it, found by optimisation.

## What the name hides

The family, which the answer cannot leave: a Gaussian with independent parts reports no correlations because it has none to report.
The measure of closeness used makes the fit too narrow rather than too wide.
And that the optimiser reaching a plateau says nothing about how good the approximation is.

## In maths

```text
ν* = argmax_ν E_{q(z; ν)}[log p(y, z) − log q(z; ν)]
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `observed` | (obs) | `{signal}` |
| output | `draws` | (draw, param) | `1` |

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `closest_in_the_family` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `K*n*F` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Other notations

```tex
['\\gvect{\\nu}^\\star = \\mathrm{argmax}_{\\gvect{\\nu}} \\mathbb{E}_{q(\\vect{z}; \\gvect{\\nu})} [ \\log p(\\vect{y}, \\vect{z}) - \\log q(\\vect{z}; \\gvect{\\nu}) ]']
```

```numpyro
svi_result = SVI(model, AutoNormal(model), optax_to_numpyro(optimiser), Trace_ELBO()).run(key, steps, observed)
```

## Concepts it rests on

- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.
