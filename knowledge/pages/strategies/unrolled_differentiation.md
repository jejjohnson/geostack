# unrolled_differentiation

Also called: backpropagation through the solver, unrolling.

Taught in: operators (chapter 15).

Lives: in memory.

Verb: `differentiate`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Differentiate the result of an iterative solver with respect to its parameters by carrying the gradient back through every one of its K iterations.

## What the name hides

Memory for every iterate, which is what checkpointing or keeping only the last few iterations trades for time or bias.
That it differentiates what the solver did, not the minimum: exact for a solver stopped early, and noisy where the iterations wandered.

## In maths

```text
dz_K/dν = Σ_k (Π_{j>k} ∂Φ/∂z_j) ∂Φ/∂ν,  z_{k+1} = Φ(z_k; ν)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `hyperparameters` | ({param}) | `1` |
| output | `gradient` | ({param}) | `{loss}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `gradient_through_a_minimiser` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `3*K*F*N` | illustrative |
| memory | `K*N` | derived: every one of the K iterates is held for the backward pass, N numbers each |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `conservative_plume_tendency`, clause `conservative_advection_tendency`: wrong answer (asked for conserves_the_total; it gives gradient_through_a_minimiser).
- `derive_geostrophic_currents`, clause `derive_currents_from_sla`: wrong answer (asked for calibrated_interval_per_cell; it gives gradient_through_a_minimiser).
- `tracer_gradient_spectrally`, clause `tracer_gradient_on_periodic_channel`: wrong answer (asked for derivative_per_cell; it gives gradient_through_a_minimiser).
- `tune_an_analysis_by_its_hypergradient`, clause `hypergradient_of_the_analysis`: infeasible (declared memory 40.0 GB is over the platform).

## In GeoStack

**jejjohnson/argminax** (GeoNumerics), read.
- [`KStep`](https://github.com/jejjohnson/argminax/blob/69d0db17d16ca8e4b00330dfa9bcacd6e5e081be/src/argminax/_src/adjoint/_kstep.py#L71) in `src/argminax/_src/adjoint/_kstep.py`

How the code differs from this entry:
Differentiates the last k iterate updates only, in O(k) memory; with k the number of updates it is the full unrolled gradient, and optimistix's RecursiveCheckpointAdjoint is the checkpointed one.

## Other notations

```tex
\frac{d\vect{z}_K}{d\gvect{\nu}} = \sum_{k} \Big( \prod_{j > k} \frac{\partial \Phi}{\partial \vect{z}_j} \Big) \frac{\partial \Phi}{\partial \gvect{\nu}}
```

```optimistix
solution = optx.minimise(cost, solver, z0, args=nu, adjoint=optx.RecursiveCheckpointAdjoint())
```
