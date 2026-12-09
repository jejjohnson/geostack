# gauss_newton_update

Taught in: numerical methods (chapter 25).

Verb: `inversion`.
Rung: primitive.
Layer: general.

Solve the linearised least-squares problem for the next state.

## What the name hides

That it drops the second derivatives of the model, which is right only near the solution or for a model that is nearly linear, and that a step can overshoot without a damping term.

## In maths

```text
x ← x + (Jᵀ Σ_ε⁻¹ J)⁻¹ Jᵀ Σ_ε⁻¹ (y − h(x))
```

## Contract

Not written yet: the entry names the step and nothing more.

## What it can answer

Nothing on its own: it is a step inside other methods.

## Where it is used

A step of [`iterative_least_squares`](iterative_least_squares.md).

## In GeoStack

**jejjohnson/argminax** (Core), read.
- [`GaussNewtonCG`](https://github.com/jejjohnson/argminax/blob/d4f410afc6bf4858f3e988d386e5d9de5a5ff822/src/argminax/_src/solve/_gauss_newton.py#L29) in `src/argminax/_src/solve/_gauss_newton.py`

How the code differs from this entry:
Each step is solved by conjugate gradients without forming the matrix, and Levenberg–Marquardt damping is an option. radtrax calls optimistix's Gauss–Newton instead (src/radtrax/retrieval/var3d/solve.py, run_gauss_newton, line 103).

## Other notations

```tex
\vect{x} \leftarrow \vect{x} + (\mat{J}^\top \gmat{\Sigma}_\varepsilon^{-1} \mat{J})^{-1} \mat{J}^\top \gmat{\Sigma}_\varepsilon^{-1} (\vect{y} - h(\vect{x}))
```

```numpy
weighted = jacobian.T @ noise_precision
step = np.linalg.solve(weighted @ jacobian, weighted @ (observed - observe(state)))
state = state + step
```
