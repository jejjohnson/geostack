---
title: "gaussx layout: gaussx-linalg below, gaussx above"
subtitle: "Design · gaussx, its fourteen consumers, functax and the dependency graph"
short_title: gaussx layout
description: "gaussx becomes a uv workspace of two packages, cut at the one seam its import graph has. gaussx-linalg holds the operators, primitives, solver strategies, preconditioners, sparse factorisations and randomized methods; gaussx holds the Gaussian distributions, GMRFs, quadrature, GP and state-space recipes and the inference updates, and re-exports the rest so no consumer changes an import. The randomized methods are kept a guarded leaf inside gaussx-linalg, and functax gets its truncated SVD through a strategy argument rather than an import. Surveyed on origin/main on 2 December 2026."
date: 2026-12-02
keywords:
  - gaussx
  - package layout
  - uv workspace
  - dependency graph
  - randomized linear algebra
  - functax
numbering:
  heading_1: true
  heading_2: true
  figure: true
  table: true
  code: true
---

2 Dec 2026 · a proposal; nothing on this page is decided, and no issue is filed

- **Status:** proposed 2 Dec 2026 (GX-D1 to GX-D3 recommended, GX-O1 to GX-O4 open)
- **Repositories:** gaussx (split into two packages), functax (one argument), geostack (the dependency graph), and gaussx's fourteen consumers (a dependency line each, at their own pace)
- **Surveyed:** `origin/main` of every repository named here, fetched on 2 Dec 2026; gaussx at v0.8.4

## Decision

gaussx becomes a uv workspace of two packages, cut where its import graph is already cut:

| Package | Import name | Layer, tier | Holds |
| --- | --- | --- | --- |
| `gaussx-linalg` | `gaussx_linalg` | Core, 0 | operators, primitives, solvers, randomized methods |
| `gaussx` | `gaussx` | Core, 0 | Gaussians, and every name of `gaussx_linalg` |

`gaussx-linalg` holds structured linear algebra that knows nothing about probability: the lineax operators and their tags, the dispatching primitives (`solve`, `logdet`, `cholesky`, `sqrt`, `trace`, `eig`, `svd`), the solver and log-determinant strategies, the preconditioners, the sparse Cholesky, the sketches and the randomized factorisations.
`gaussx` holds what is built on it: Gaussian densities and GMRFs, the exponential family, quadrature and likelihoods, GP and state-space recipes, and the ensemble, Laplace and site updates.

`gaussx` re-exports every public name of `gaussx_linalg`, for good, so `import gaussx` means what it means today and no consumer changes an import when the split lands (GX-D2).
A consumer that only solves linear systems may then depend on `gaussx-linalg` alone.

Two things are deliberately not done.
The linear-algebra half is not cut further, because it is one import cycle (GX-D3).
The randomized methods do not become a third package yet; they are made a guarded leaf inside `gaussx-linalg`, and functax gets a truncated SVD through an argument, not an import (GX-O1, GX-O2).

What does not change: every public name and signature of gaussx 0.8.4, every number it computes, its third-party dependencies, and its place at Core tier 0.

## Motivation

**gaussx is two libraries of equal size under one name.** On `origin/main` it is 213 source files (2.6 MB), 229 test files and 389 public names.

| Half | Subpackages | Source | Public names | Test files |
| --- | --- | --- | --- | --- |
| Linear algebra | `_operators`, `_primitives`, `_strategies`, `_preconditioners`, `_linalg`, `_sparse`, `_randomized`, `_sketching`, `_solve_frontend`, `_tags`, `_known_values` | 1.3 MB | 171 | 108 |
| Gaussian | `_distributions`, `_expfam`, `_gmrf`, `_gp`, `_quadrature`, `_ssm`, `_inference` | 1.3 MB | 218 | 98 |

The remaining 22 test files check the repository as a whole (docs, naming, doctests, the import guard).

**The cut is clean in the code.** No module of the linear-algebra half imports a module of the Gaussian half, at module scope or inside a function. Every Gaussian subpackage imports the linear-algebra half. This is the only place where the import graph of `src/gaussx` separates into two sets with edges in one direction.

**Six of fourteen consumers use only the linear-algebra half.** The table counts the public names each consumer's source imports (tests and docs left out).

| Consumer | Linear algebra | Gaussian | After the split, needs |
| --- | --- | --- | --- |
| gridax | 9 | 0 | `gaussx-linalg` |
| sesmax | 4 | 0 | `gaussx-linalg` |
| spectraldiffx | 7 | 0 | `gaussx-linalg` |
| somax | 1 | 0 | `gaussx-linalg` |
| manipy | 3 | 0 | `gaussx-linalg` |
| optax_bayes | 4 | 0 | `gaussx-linalg` |
| kernellib | 22 | 3 | `gaussx` (three names short) |
| radtrax | 7 | 3 | `gaussx` (three names short) |
| plumax | 4 | 3 | `gaussx` |
| vardax | 15 | 5 | `gaussx` |
| argminax | 16 | 9 | `gaussx` |
| gauss_flows | 5 | 14 | `gaussx` |
| filterax | 7 | 30 | `gaussx` |
| pyrox | 37 | 83 | `gaussx` |

kernellib's three are `fem_matrices`, `fem_projector` and `generalized_variance_scale`; radtrax's are `gaussian_log_prob`, `quadratic_form` and `sample_mvn`.
integrix declares gaussx (at v0.6.12) and imports nothing from it.

**A release of one half is a release of the other.** gaussx tagged twelve releases between 6 and 28 November 2026 (v0.6.11 to v0.8.4). Four of them (v0.6.12 to v0.6.15) changed only Gaussian source files, one (v0.6.16) only linear-algebra files, and seven changed both. The consumers' pins run from v0.6.5 (manipy, somax) to v0.8.4 (pyrox, filterax, gauss_flows). A solver consumer such as gridax or sesmax reads every Kalman and GP changelog entry to decide whether to move its pin.

**Install weight is not a reason.** Both halves need the same third-party packages (matfree is imported by `_primitives`, `_strategies`, `_linalg` and `_gp`; optimistix by `_primitives` and `_ssm`), so `gaussx-linalg` installs nothing less than gaussx does. What it saves is import work: `import gaussx` loads 210 gaussx modules, 100 of them in the Gaussian half, and takes 0.69 s after JAX, lineax, Equinox and einx are loaded (one run on the shared VM).

**The split does not by itself let functax use the randomized code.** functax cannot import gaussx for three reasons, and a split removes at most the first.

1. **The tier rule.** functax and gaussx are both Core tier 0, and two repositories of one tier never import each other ([the dependency graph](../api/dependency_graph.md)).
2. **functax's own rule.** Its `AGENTS.md` lets it import NumPy, JAX, Equinox, lineax, einx and jaxtyping, and no stack library.
3. **NumPy.** `functax.basis.eigen.eof_basis` runs on NumPy alone and imports without JAX; `gaussx.randomized_svd` takes a lineax operator and a JAX key.

The other libraries that do not import gaussx today (geonnax, xtremax, tracerax, geophysix, radiomax, diagnostix) all sit in layers above Core and may import it already; nothing in the graph stops them.

## User stories

> As the author of a solver library (gridax, sesmax, spectraldiffx), I want CG, multigrid and structured operators from a package whose changelog is only linear algebra, so that I move my pin when a solver changes and not when a Kalman filter does.

> As a contributor to gaussx's linear algebra, I want to run the tests of the operators and solvers without the GP, state-space and ensemble tests, so that a change to a preconditioner is checked by the 108 files that can see it.

> As the author of functax's EOF basis, I want the leading M patterns of a T × N data matrix without a full SVD, so that the cost follows M and not min(T, N), and I want it without functax importing a stack library.

> As a user of pyrox or filterax, I want `import gaussx` to keep working with every name it has today, so that the split costs me nothing.

## Background: the rungs

On the [role ladder](./kinds_and_roles.md) the cut falls between the strategies and the models.

| Rung | `gaussx-linalg` | `gaussx` |
| --- | --- | --- |
| ⓪ structures | operators, tags, sketches, factor records | none of its own |
| ① primitives | `solve`, `logdet`, `cholesky`, `sqrt`, `trace`, `eig`, `svd`, `range_finder`, `randomized_svd` | densities, KL, entropy, GMRF precision builders, quadrature nodes |
| ② strategies | solvers, log-determinant strategies, preconditioners | integrators |
| ③ models | none | GMRFs, likelihoods, SDE kernels |
| ④ algorithms | none | Kalman filters and smoothers, ensemble updates, Laplace, sites, natural-gradient updates |

`gaussx-linalg` has no model and no algorithm, which is what makes it safe to sit under every solver in the stack.

## Background maths

**Why the linear-algebra half is one piece.** A primitive dispatches on the structure of its operator and, where no structure helps, hands the work to a strategy; a strategy is written in terms of the primitives. For the solve,

```math
\mathbf{x} = \mathrm{solve}(\mathbf{A}, \mathbf{b}) =
\begin{cases}
\text{a closed form of the structure of } \mathbf{A} & \text{(Kronecker, block, low-rank update, …)} \\
\mathrm{strategy.solve}(\mathbf{A}, \mathbf{b}) & \text{otherwise}
\end{cases}
```

and a strategy such as BBMM computes $\mathbf{b}^\top \mathbf{A}^{-1} \mathbf{b}$ and $\log\det\mathbf{A}$ together by calling the primitives on a preconditioned operator. The operators call the primitives too: a `KroneckerSum` solves through `eig` of its factors.

**Why the randomized methods are a leaf.** They reach a matrix $\mathbf{A} \in \mathbb{R}^{M \times N}$ only through products with it. The range finder of Halko, Martinsson and Tropp draws a test matrix $\boldsymbol{\Omega} \in \mathbb{R}^{N \times (k+p)}$ and orthonormalises

```math
\mathbf{Y} = (\mathbf{A}\mathbf{A}^\top)^{q}\, \mathbf{A}\, \boldsymbol{\Omega}, \qquad \mathbf{Y} = \mathbf{Q}\mathbf{R},
```

with rank k, oversampling p and q power iterations. The truncated SVD is the SVD of the small matrix $\mathbf{B} = \mathbf{Q}^\top \mathbf{A} \in \mathbb{R}^{(k+p) \times N}$,

```math
\mathbf{B} = \tilde{\mathbf{U}}\, \mathbf{S}\, \mathbf{V}^\top, \qquad \mathbf{A} \approx (\mathbf{Q}\tilde{\mathbf{U}})\, \mathbf{S}\, \mathbf{V}^\top .
```

It costs 2(q + 1) passes over $\mathbf{A}$ with k + p vectors each, against the O(T N min(T, N)) of the economy SVD that `eof_basis` takes today. No solve, log-determinant or strategy is needed, so nothing in it has to call back into the dispatch.

**The EOF basis is this problem.** With the centred and weighted data $\mathbf{X}\mathbf{W}^{1/2} = \mathbf{U}\mathbf{S}\mathbf{V}^\top$, the EOFs are $\boldsymbol{\Phi} = \mathbf{W}^{-1/2}\mathbf{V}$ and only the leading M rows of $\mathbf{V}^\top$ are kept, so a truncated SVD of rank M gives the same patterns when the spectrum decays.

## Background: dependencies

**The import cycle inside the linear-algebra half.** On `origin/main`, at module scope or inside functions:

| Edge | Example |
| --- | --- |
| `_primitives` → `_strategies` | `_inv_quad_logdet.py` imports `AutoSolver`, `BBMMSolver`, `DenseSolver` |
| `_strategies` → `_primitives` | `_dense.py`, `_dispatch.py` import `solve`, `logdet` |
| `_operators` → `_primitives` | `_sum_kronecker.py` imports `eig`, `cholesky`, `sqrt` |
| `_primitives` → `_operators` | 81 imports |
| `_linalg` → `_strategies` | `_diag_inv.py`, `_linalg.py` import `dispatch_solve` |
| `_strategies` → `_preconditioners` → `_primitives` | `_cg.py`; `_nystrom.py` imports `matrix_free_diag` |
| `_primitives` → `_sparse` → `_primitives` | `_cholesky.py` imports `sparse_cholesky` |

gaussx's own [architecture page](https://github.com/jejjohnson/gaussx/blob/main/docs/architecture.md) calls this the dispatch core, and `tests/test_lazy_imports.py` lists each in-function import that closes it.

**The edges of the randomized code.** `_sketching` (7 files, 37 KB) imports JAX, Equinox, lineax, einx and `gaussx._einx`, and nothing else. `_randomized` (7 files, 50 KB) adds three edges into the rest:

| Module | Imports | From |
| --- | --- | --- |
| `_svd.py`, `_nystrom.py` | `symmetrize` | `_linalg/_symmetrize.py`, itself a leaf with no gaussx imports |
| `_nystrom.py` | `LowRankUpdate`, `svd_low_rank_plus_diag` | `_operators` (the return type of `randomized_nystrom`) |
| `_trace.py` | `resolve_sampler` | `_primitives/_samplers.py`, which imports matfree |

Four modules of the dispatch core import the randomized code back (`_primitives` for `eig`, `svd`, `root` and `trace`; `_strategies` and `_preconditioners` for Nyström and partial Cholesky).

**The Gaussian half.** Inside it the edges point one way, with `_inference` on top:

| Subpackage | Imports, inside the Gaussian half |
| --- | --- |
| `_gmrf` | none |
| `_distributions` | `_gmrf` |
| `_expfam`, `_gp`, `_quadrature` | `_distributions` |
| `_ssm` | `_distributions`, `_quadrature` |
| `_inference` | `_distributions`, `_gmrf`, `_gp`, `_quadrature`, `_ssm` |

**The graph after the split.** Both packages sit at Core tier 0, and the graph allows an edge inside one repository to stay level, so geostack's tier tables do not change under the recommended options.

| Package | Layer, tier | Imports (ours) |
| --- | --- | --- |
| `gaussx-linalg` | Core, 0 | none |
| `gaussx` | Core, 0 | `gaussx-linalg` |
| functax | Core, 0 | none |
| argminax, integrix, `gauss-flows-maps` | Core, 1 | as today |

## What moves

| From `src/gaussx/` | To |
| --- | --- |
| `_operators`, `_primitives`, `_strategies`, `_preconditioners`, `_linalg`, `_sparse`, `_randomized`, `_sketching` | `packages/gaussx-linalg/src/gaussx_linalg/` |
| `_solve_frontend.py`, `_tags.py`, `_known_values.py`, `_einx.py`, `_testing.py`, `_deprecation.py` | `packages/gaussx-linalg/src/gaussx_linalg/` |
| `_distributions`, `_expfam`, `_gmrf`, `_gp`, `_quadrature`, `_ssm`, `_inference` | `packages/gaussx/src/gaussx/` |
| `__init__.py` | split in two; gaussx's re-exports `gaussx_linalg` |

Tests follow their subpackage, and the 22 repository-wide test files stay at the workspace root.
Nothing leaves gaussx for another repository on this page.

**Three small changes make the randomized code a leaf**, before anything moves:

1. `randomized_nystrom` is divided into a function that returns the factors (U, γ̂) and stays in `_randomized`, and the wrapper that builds the `LowRankUpdate`, which moves beside the operator. The public name and its result are unchanged.
2. `hutchpp_trace` moves from `_randomized/_trace.py` to `_primitives`, next to the trace primitive that is its only caller, taking the matfree sampler with it.
3. A guard test allows `_sketching` and `_randomized` to import only JAX, Equinox, lineax, einx, jaxtyping, `_einx` and `_linalg/_symmetrize.py`.

After these, the 13 remaining files could be lifted into a package of their own without touching a line (GX-O2).

## Background numerics

**Nothing computes differently.** The split moves modules; no operator, solve, density or filter changes, and the public names of 0.8.4 are the public names after it (gate GX-G2).

**One `jit` boundary.** Neither package jits internally; the caller jits once at the top, as in the rest of the stack.

**The randomized SVD needs power iterations on slowly decaying spectra.** On a toy data matrix (T = 200, N = 2,000, twenty modes with singular values 10 · 0.6ᵃ plus noise of standard deviation 10⁻³, float64, gaussx 0.8.4, functax 0.0.15, JAX 0.12.1), the leading five EOFs from `gaussx.randomized_svd` against those of `eof_basis`:

| `n_power_iter` | Largest relative error of the singular values | Sine of the largest principal angle |
| --- | --- | --- |
| 0 | 1.1 × 10⁻² | 2.4 × 10⁻² |
| 2 (the default) | 8.8 × 10⁻¹⁴ | 3.3 × 10⁻⁸ |

So a truncated SVD is not a drop-in for the exact one: the caller chooses the rank, the oversampling and q, and a random key. That is the case for making it an argument of `eof_basis` rather than its default.

**NumPy.** `eof_basis` returns arrays of its input's namespace. A strategy argument keeps that: a NumPy caller passes a NumPy routine, a JAX caller passes gaussx's.

## API proposal

### The workspace

```toml
# gaussx/pyproject.toml (the workspace root; no package of its own)
[tool.uv.workspace]
members = ["packages/*"]

# packages/gaussx-linalg/pyproject.toml
[project]
name = "gaussx-linalg"
dependencies = ["jax", "jaxlib", "equinox", "lineax", "matfree", "jaxtyping",
                "einx", "optimistix", "scipy"]

# packages/gaussx/pyproject.toml
[project]
name = "gaussx"
dependencies = ["gaussx-linalg", "jax", "jaxlib", "equinox", "lineax", "matfree",
                "jaxtyping", "einx", "optimistix"]
```

Version floors are those of gaussx 0.8.4.
scipy is new on the list: `_sparse` imports `scipy.sparse` today, and gaussx gets it only because JAX depends on it.
Each package gets its own release-please component and tag (`gaussx-linalg-vX.Y.Z`, `gaussx-vX.Y.Z`), as the members of pyrox, pipekit and gauss_flows do, and `gaussx` pins the `gaussx-linalg` release it was tested with.

### `gaussx_linalg`

```python
# proposed (GX-D1; today gaussx): the same names, a second door
from gaussx_linalg import (
    Kronecker, BlockDiag, LowRankUpdate, MaskedOperator,     # ⓪ operators
    solve, logdet, cholesky, sqrt, trace, eig, svd,          # ① primitives
    CGSolver, DenseSolver, AutoSolver, BBMMSolver,           # ② strategies
    NystromPreconditioner, MultigridPreconditioner,          # ② preconditioners
    linear_solve_with_info, as_linear_operator,              # the front door
    GaussianSketch, SRHTSketch, range_finder, qb,            # sketches and the range finder
    randomized_svd, randomized_eigh, rp_cholesky, column_id, cur,
)
```

All 171 public names of the linear-algebra half, unchanged.

### `gaussx`

```python
# proposed (GX-D2): gaussx/__init__.py
from gaussx_linalg import *                                   # every linear-algebra name, for good
from gaussx._distributions import gaussian_log_prob, GaussianMRF, ...
from gaussx._ssm import kalman_filter, rts_smoother, ...
```

`set(gaussx.__all__)` is the same set before and after.

### functax: the truncated SVD as a strategy (GX-O1, option A)

```python
# proposed (GX-O1 A; today functax.basis.eigen.eof_basis has no `svd`)
# X W^½ ≈ U S Vᵀ of rank M, by the caller's routine
# (T, N), M → Φ (N, M), σ (M,)
def eof_basis(
    data: Float[Array, "T N"],
    n_modes: int,
    *,
    center: bool = True,
    weights: Float[Array, " N"] | None = None,
    svd: Callable[[Float[Array, "T N"], int], tuple[Any, Float[Array, " M"], Float[Array, "M N"]]] | None = None,
) -> tuple[Float[Array, "N M"], Float[Array, " M"]]: ...
```

`svd=None` is today's economy SVD. A given `svd` is called as `svd(matrix, n_modes)` on the centred and weighted matrix and returns (U, S, Vᵀ) with M rows in Vᵀ; functax imports nothing new.

### What the consumers change

| Consumer | Change | When |
| --- | --- | --- |
| all fourteen | none | at the split |
| gridax, sesmax, spectraldiffx, somax, manipy, optax_bayes | the dependency becomes `gaussx-linalg`, imports become `gaussx_linalg` | when each next moves its pin |
| pyrox | two private imports (`gaussx._deprecation.GaussxDeprecationWarning`, `gaussx._linalg._diag_inv._diag_inv_structured`) get public homes | before the split |
| integrix | drops a dependency it does not import | any time |
| geostack | the graph lists two packages for gaussx; the guards are regenerated | with the split |

## API usage examples

**A solver consumer, on the light package.**

```python
# Shapes: N = 4,096 grid cells

# today (gridax, through gaussx)
# A = −∇² on the wet cells, as a lineax operator
# (N,) → (N,)
A = as_linear_operator(apply_laplacian, in_structure)

# proposed (GX-D1; today gaussx.linear_solve_with_info)
# x = A⁻¹ b by conjugate gradients
# (N,), (N,) → (N,), info
from gaussx_linalg import CGSolver, linear_solve_with_info
x, info = linear_solve_with_info(A, b, solver=CGSolver())
```

`apply_laplacian`, `in_structure` and `b` are the caller's; the arguments of `as_linear_operator` are sketched.

**A Gaussian consumer, unchanged.**

```python
# Shapes: T = 100 steps; D = 2 state dims

# today (gaussx)
# p(x_{1:T} | y_{1:T}) of a linear Gaussian state-space model
import gaussx
filtered = gaussx.kalman_filter(...)
```

**EOFs by a randomized SVD.** The first two calls ran on 2 Dec 2026 and gave the numbers of the table above; the third is the proposal.

```python
# Shapes: T = 200 samples; N = 2,000 grid points; M = 5 modes

# today (functax)
# X − x̄ = U S Vᵀ, the economy SVD; Φ = V[:, :M]
# (T, N) → (N, M), (M,)
Phi, sigma = eof_basis(X, 5)

# today (gaussx)
# Y = (A Aᵀ)² A Ω, Q R = Y, Qᵀ A = Ũ S Vᵀ
# (T, N) → (T, M), (M,), (M, N)
A = lx.MatrixLinearOperator(X - X.mean(0, keepdims=True))
U, s, Vt = gaussx.randomized_svd(A, rank=5, n_power_iter=2, key=key)

# proposed (GX-O1 A)
# the same patterns through eof_basis, with its centring and weights
# (T, N) → (N, M), (M,)
def truncated(matrix, n_modes):
    return gaussx.randomized_svd(lx.MatrixLinearOperator(matrix), rank=n_modes, key=key)

Phi, sigma = eof_basis(X, 5, svd=truncated)
```

## Gates

| Gate | Passes when |
| --- | --- |
| GX-G1 cut | `gaussx_linalg` imports nothing from `gaussx` |
| GX-G2 names | the public names of gaussx are those of 0.8.4 |
| GX-G3 leaf | the randomized modules import only what the guard allows |
| GX-G4 light | importing `gaussx_linalg` loads no Gaussian module |
| GX-G5 consumers | the fourteen consumers' tests pass with no source change |
| GX-G6 graph | geostack's dependency check passes |

**GX-G1 cut.** A test in `gaussx-linalg` fails if any module under `src/gaussx_linalg` imports `gaussx`, and its tests and doctests run in an environment without `gaussx` installed.

**GX-G2 names.** `set(gaussx.__all__)` equals a snapshot taken from v0.8.4, and for every name of the linear-algebra half `gaussx.name is gaussx_linalg.name`.

**GX-G3 leaf.** The guard of "What moves" passes: no module of `_sketching` or `_randomized` imports another gaussx module except `_einx` and `_linalg/_symmetrize.py`, or matfree.

**GX-G4 light.** After `import gaussx_linalg` in a fresh interpreter, no module of `sys.modules` starts with `gaussx.` (today `import gaussx` loads 100 such modules of the Gaussian half).

**GX-G5 consumers.** Each consumer's test suite passes against the first split release with its source untouched; the six linear-algebra-only consumers pass again with `gaussx` uninstalled once they import `gaussx_linalg`.

**GX-G6 graph.** `tests/test_dependency_graph.py` in geostack passes with two packages in gaussx at Core tier 0, and the regenerated guards of gaussx's consumers list the edges they use.

## Options

### GX-O1: how functax gets a truncated SVD

- **(A) A strategy argument, `eof_basis(..., svd=...)`. Recommended.** functax imports nothing new and stays a Core tier 0 library with no stack imports; NumPy callers keep working; the caller owns the rank, the power iterations and the key, which the numerics above show it must. It costs every caller one small function, and functax cannot make a randomized SVD its default.
- **(B) functax imports a randomized leaf package.** The leaf of GX-O2 becomes `gaussx-sketch` at Core tier 0; gaussx and functax move to tier 1 and argminax, integrix and `gauss-flows-maps` to tier 2, so Core has three tiers. functax's `AGENTS.md` rule changes to allow one stack library, under its `jax` extra, and the randomized path of `eof_basis` is JAX-only. It costs a tier renumbering in geostack and a first exception to functax's rule, for one call site today.

A second place in functax that needs a truncated factorisation (its mesh and graph Laplacian bases and Slepian bases take dense `eigh` today) would be a reason to look at (B) again.

### GX-O2: are the randomized methods their own package

- **(A) A guarded leaf inside `gaussx-linalg`. Recommended.** The three changes of "What moves" and gate GX-G3. No new package, release train or docs section, and (B) stays a packaging step with no code change.
- **(B) A third package, `gaussx-sketch`, now.** Needed only if GX-O1 goes to (B), since every other user of the randomized code (kernellib, radtrax, argminax) also uses the dispatch core and would install `gaussx-linalg` anyway.

### GX-O3: a finer cut of the Gaussian half

Deferred, with the facts for a later page. `_ssm` is the largest subpackage (442 KB, 55 names) and is used by pyrox, filterax and gauss_flows. `_inference` (272 KB) holds two unrelated families: the ensemble updates (`_enkf.py`, `_etkf.py`, `_eki.py`, `_ensemble_smoother.py`, `_ensemble_stats.py`, `_inflation.py`, `_localization.py`), of which filterax imports 21 names, and the Laplace, site, natural-gradient and variational updates, which argminax and pyrox import. `_inference` imports every other Gaussian subpackage, so it cannot be cut out without first separating those two families.

### GX-O4: the names

`gaussx-linalg` says what it holds and keeps the family name. `gaussx` keeps its name for the whole library, so nothing downstream is renamed. The alternative, a new name for the Gaussian half with `gaussx` as an empty umbrella, renames the package most consumers depend on and is not recommended.

## Risks

- **The workspace conversion is a migration.** CI, release-please, the docs site, the plugin skill and geostack's submodule all change for gaussx. Mitigation: one PR does the move with no behaviour change, after the leaf changes have merged on their own.
- **Two release trains.** A change that touches both halves (seven of the last twelve releases) becomes two releases in order, `gaussx-linalg` first. Mitigation: `gaussx` pins `gaussx-linalg` exactly, so a consumer of `gaussx` still moves one pin.
- **A permanent re-export hides which half a name is in.** Mitigation: the docs list each name under its package, and gate GX-G2 keeps the two namespaces identical object for object.
- **Private imports break.** pyrox imports two private paths. Mitigation: they get public homes before the split.

## Follow-up issues

None is filed. Each would be written to be self-contained.

| Step | Repository | Does | Gate |
| --- | --- | --- | --- |
| X1 | gaussx | the three leaf changes and the guard test | GX-G3 |
| X2 | pyrox, gaussx | public homes for the two private imports | GX-G5 |
| X3 | gaussx | the workspace conversion, with no behaviour change | GX-G1, GX-G2, GX-G4 |
| X4 | geostack | two packages in the graph, guards regenerated, pins moved | GX-G6 |
| X5 | functax | `eof_basis(..., svd=...)` | the table of Background numerics, as a test |
| X6 | the six linear-algebra-only consumers, integrix | the dependency line, one PR each | GX-G5 |

X1, X2 and X5 are independent of each other and of the split; X3 needs X1 and X2; X4 and X6 need X3's release.

## Decisions

| ID | Decision | Status |
| --- | --- | --- |
| GX-D1 | gaussx becomes a uv workspace of `gaussx-linalg` and `gaussx`, cut between the linear-algebra and the Gaussian subpackages | open (proposed 2 Dec 2026) |
| GX-D2 | `gaussx` re-exports every public name of `gaussx_linalg`, for good | open (proposed 2 Dec 2026) |
| GX-D3 | the linear-algebra half is not cut further: it is one import cycle | open (proposed 2 Dec 2026) |
| GX-O1 | functax gets a truncated SVD through a strategy argument (A), or by importing a leaf package with Core renumbered (B) | open; (A) recommended |
| GX-O2 | the randomized methods are a guarded leaf inside `gaussx-linalg` (A), or a third package now (B) | open; (A) recommended |
| GX-O3 | a finer cut of the Gaussian half | deferred |
| GX-O4 | the names `gaussx-linalg` and `gaussx` | open; as written |

## References

- Halko, N., Martinsson, P.-G. & Tropp, J. A. (2011). Finding structure with randomness: probabilistic algorithms for constructing approximate matrix decompositions. SIAM Review 53(2), 217–288 [@halko2011randomness]. Algorithms 4.4 and 5.1 are the range finder and the SVD of `gaussx._randomized`.
- Beckers, J.-M. & Rixen, M. (2003). EOF calculations and data filling from incomplete oceanographic datasets. Journal of Atmospheric and Oceanic Technology 20(12), 1839–1856 [@beckers2003eof]. The reference of `eof_basis`.
- The role ladder: [Kinds and roles](./kinds_and_roles.md).
- The rules of the graph: [the dependency graph page](../api/dependency_graph.md).
- The same kind of split, decided and built: [gauss_flows layout](./gauss_flows_layout.md).
- gaussx's layers and its dispatch core: [gaussx architecture](https://github.com/jejjohnson/gaussx/blob/main/docs/architecture.md).
