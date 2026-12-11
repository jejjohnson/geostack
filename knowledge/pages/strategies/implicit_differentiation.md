# implicit_differentiation

Also called: implicit function theorem, implicit adjoint, hypergradient.

Taught in: operators (chapter 15).

Lives: in memory.

Verb: `differentiate`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Differentiate the minimiser of an inner cost with respect to its parameters from the condition that its gradient vanishes there, with one linear solve and no memory of the iterations.

## What the name hides

That the minimiser has converged: stopped early, the gradient vanishes nowhere and the answer is biased however exact the solve.
A solve with the inner Hessian, which must be invertible at the minimum.
And which minimum, when there are several.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`conjugate_gradient`](conjugate_gradient.md) | `solve` | Solve a linear system with a symmetric positive matrix using only products with that matrix, improving the answer at every step. |

## In maths

```text
dL/dν = ∂_ν L − (∂²_zν 𝒥)ᵀ (∂²_zz 𝒥)⁻¹ ∂_z L at ẑ(ν) = argmin_z 𝒥(z; ν)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `hyperparameters` | ({param}) | `1` |
| output | `gradient` | ({param}) | `{loss}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `gradient_through_a_minimiser` | `converged_to_optimum` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*K*F*N` | illustrative |
| memory | `4*N` | derived: the solution, residual, search direction and Hessian-vector product of the linear solve, N numbers each |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `conservative_plume_tendency`, clause `conservative_advection_tendency`: wrong answer (asked for conserves_the_total; it gives gradient_through_a_minimiser).
- `derive_geostrophic_currents`, clause `derive_currents_from_sla`: wrong answer (asked for calibrated_interval_per_cell; it gives gradient_through_a_minimiser).
- `tracer_gradient_spectrally`, clause `tracer_gradient_on_periodic_channel`: wrong answer (asked for derivative_per_cell; it gives gradient_through_a_minimiser).
- `tune_an_analysis_by_its_hypergradient`, clause `hypergradient_of_the_analysis`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/argminax** (GeoNumerics), read.
- [`hypergradient`](https://github.com/jejjohnson/argminax/blob/69d0db17d16ca8e4b00330dfa9bcacd6e5e081be/src/argminax/_src/adjoint/_bilevel.py#L82) in `src/argminax/_src/adjoint/_bilevel.py`
- [`safe_implicit_adjoint`](https://github.com/jejjohnson/argminax/blob/69d0db17d16ca8e4b00330dfa9bcacd6e5e081be/src/argminax/_src/adjoint/_safe_implicit.py#L17) in `src/argminax/_src/adjoint/_safe_implicit.py`

How the code differs from this entry:
A bilevel problem around optimistix's implicit adjoint, with any optimistix minimiser inside; safe_implicit_adjoint turns a failed solve into a value a sampler can reject.

## Other notations

```tex
\frac{dL}{d\gvect{\nu}} = \partial_{\gvect{\nu}} L - (\partial^2_{\vect{z}\gvect{\nu}} \mathcal{J})^\top (\partial^2_{\vect{z}\vect{z}} \mathcal{J})^{-1} \partial_{\vect{z}} L
```

```argminax
solution = hypergradient(outer, inner, solver, z0, nu)
```

## Principles it rests on

- `linearisation`: A linear model of a nonlinear measurement holds only while the signal is small.

## Sources

- Blondel et al. (2022), Efficient and modular implicit differentiation, NeurIPS
