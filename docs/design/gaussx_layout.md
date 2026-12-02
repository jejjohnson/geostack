---
title: "gaussx layout: gaussx-sketch, gaussx-linalg and gaussx-dist"
subtitle: "Design · gaussx, its fourteen consumers, functax and the dependency graph"
short_title: gaussx layout
description: "gaussx becomes a uv workspace of three packages. gaussx-sketch holds the random sketches and the randomized factorisations; gaussx-linalg holds the operators, primitives, solver strategies, preconditioners and sparse factorisations; gaussx-dist holds the Gaussian distributions, GMRFs, quadrature, GP and state-space recipes and the inference updates. functax moves one tier up in Core and may import gaussx-sketch behind an extra, as it imports SciPy, so its EOF basis can take a randomized SVD that jits with the rest of a chain. Surveyed on origin/main on 2 December 2026."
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

2 Dec 2026 · the split, the three names and functax's import decided by the owner on 2 Dec 2026; no issue is filed

- **Status:** decided 2 Dec 2026 (GX-D1 to GX-D3); GX-D4 proposed; GX-O1 and GX-O2 open; GX-O3 deferred
- **Repositories:** gaussx (split into three packages), functax (one extra, one argument), geostack (the dependency graph and Core's tiers), and gaussx's fourteen consumers
- **Surveyed:** `origin/main` of every repository named here, fetched on 2 Dec 2026; gaussx at v0.8.4

## Decision

gaussx becomes a uv workspace of three packages, each importing only the ones above it in this table:

| Package | Import name | Holds |
| --- | --- | --- |
| `gaussx-sketch` | `gaussx_sketch` | random sketches, randomized factorisations |
| `gaussx-linalg` | `gaussx_linalg` | operators, primitives, solvers, preconditioners |
| `gaussx-dist` | `gaussx_dist` | Gaussians and what is built on them |

`gaussx-sketch` holds everything randomized: the sketches (Gaussian, orthonormal, SRHT, sparse sign, row sampling), the range finder, and the randomized SVD, eigendecomposition, Nyström factors, pivoted Cholesky and CUR. It reaches a matrix only through products with it, and needs JAX, Equinox, lineax, einx and jaxtyping and nothing else.
`gaussx-linalg` holds structured linear algebra that knows nothing about probability: the lineax operators and their tags, the dispatching primitives (`solve`, `logdet`, `cholesky`, `sqrt`, `trace`, `eig`, `svd`), the solver and log-determinant strategies, the preconditioners and the sparse Cholesky.
`gaussx-dist` holds what is built on it: Gaussian densities and GMRFs, the exponential family, quadrature and likelihoods, GP and state-space recipes, and the ensemble, Laplace and site updates.

functax may import `gaussx-sketch` behind an extra, as it imports SciPy behind one (GX-D3). For that, all of gaussx stays at Core tier 0 and functax moves to Core tier 1.

Two things are left open. Whether the name `gaussx` stays as a fourth, thin package that re-exports the three, so that `import gaussx` keeps working (GX-O1, recommended), and the name of functax's extra and the form of its argument (GX-O2).
One thing is deliberately not done: `gaussx-linalg` is not cut further, because it is one import cycle (GX-D4).

What does not change: every public name and signature of gaussx 0.8.4 and every number it computes.

## Motivation

**gaussx is two libraries of equal size under one name, with a small third inside the first.** On `origin/main` it is 213 source files (2.6 MB), 229 test files and 389 public names.

| Part | Subpackages | Source | Public names | Test files |
| --- | --- | --- | --- | --- |
| Sketch | `_sketching`, `_randomized` | 87 KB | 17 | 8 |
| Linear algebra | `_operators`, `_primitives`, `_strategies`, `_preconditioners`, `_linalg`, `_sparse`, `_solve_frontend`, `_tags`, `_known_values` | 1.2 MB | 154 | 100 |
| Gaussian | `_distributions`, `_expfam`, `_gmrf`, `_gp`, `_quadrature`, `_ssm`, `_inference` | 1.3 MB | 218 | 98 |

The remaining 22 test files check the repository as a whole (docs, naming, doctests, the import guard).

**The cut between linear algebra and Gaussians is clean in the code.** No module of the sketch or linear-algebra parts imports a module of the Gaussian part, at module scope or inside a function, and every Gaussian subpackage imports the linear-algebra part. No Gaussian subpackage imports `_sketching` or `_randomized` directly.

**The cut under the sketch part is three edges from clean.** `_sketching` imports nothing else of gaussx but the einx wrappers. `_randomized` imports three things from the linear-algebra part ("Background: dependencies"), and each has a small fix ("What moves").

**Six of fourteen consumers use only the sketch and linear-algebra parts.** The table counts the public names each consumer's source imports (tests and docs left out).

| Consumer | Sketch and linear algebra | Gaussian | After the split, needs |
| --- | --- | --- | --- |
| gridax | 9 | 0 | `gaussx-linalg` |
| sesmax | 4 | 0 | `gaussx-linalg` |
| spectraldiffx | 7 | 0 | `gaussx-linalg` |
| somax | 1 | 0 | `gaussx-linalg` |
| manipy | 3 | 0 | `gaussx-linalg` |
| optax_bayes | 4 | 0 | `gaussx-linalg` |
| kernellib | 22 | 3 | `gaussx-dist` (three names short) |
| radtrax | 7 | 3 | `gaussx-dist` (three names short) |
| plumax | 4 | 3 | `gaussx-dist` |
| vardax | 15 | 5 | `gaussx-dist` |
| argminax | 16 | 9 | `gaussx-dist` |
| gauss_flows | 5 | 14 | `gaussx-dist` |
| filterax | 7 | 30 | `gaussx-dist` |
| pyrox | 37 | 83 | `gaussx-dist` |

kernellib's three are `fem_matrices`, `fem_projector` and `generalized_variance_scale`; radtrax's are `gaussian_log_prob`, `quadratic_form` and `sample_mvn`.
Three consumers import sketch names today, and each also imports the linear-algebra part: kernellib (`randomized_eigh`, `rp_cholesky`, `hadamard_transform`), radtrax (`randomized_svd`) and argminax (`randomized_eigh`).
integrix declares gaussx (at v0.6.12) and imports nothing from it.

**A release of one part is a release of the others.** gaussx tagged twelve releases between 6 and 28 November 2026 (v0.6.11 to v0.8.4). Four of them (v0.6.12 to v0.6.15) changed only Gaussian source files, one (v0.6.16) only linear-algebra files, and seven changed both. The consumers' pins run from v0.6.5 (manipy, somax) to v0.8.4 (pyrox, filterax, gauss_flows). A solver consumer such as gridax or sesmax reads every Kalman and GP changelog entry to decide whether to move its pin.

**functax cannot use the randomized code today.** Its EOF basis takes a full SVD and keeps the leading rows, and three things stop it from taking gaussx's randomized one.

1. **The tier rule.** functax and gaussx are both Core tier 0, and two repositories of one tier never import each other ([the dependency graph](../api/dependency_graph.md)).
2. **functax's own rule.** Its `AGENTS.md` lets it import NumPy, JAX, Equinox, lineax, einx and jaxtyping, and no stack library.
3. **Weight.** gaussx as one package brings matfree, optimistix and 210 modules for a routine that needs none of them.

The sketch package removes the third, and the owner's decision GX-D3 changes the first two: a randomized factorisation packaged for JAX is to functax what a SciPy routine is, an optional numerical dependency, with the difference that it traces, so a chain that contains it can be jitted and differentiated as one function.

**Install weight is a reason for the sketch package only.** `gaussx-sketch` needs exactly the third-party packages of functax's `jax` extra. `gaussx-linalg` and `gaussx-dist` need the same ones as each other (matfree is imported by `_primitives`, `_strategies`, `_linalg` and `_gp`; optimistix by `_primitives` and `_ssm`), so the cut between them saves import work, not installs: `import gaussx` loads 210 gaussx modules, 100 of them in the Gaussian part, and takes 0.69 s after JAX, lineax, Equinox and einx are loaded (one run on the shared VM).

The other libraries that do not import gaussx today (geonnax, xtremax, tracerax, geophysix, radiomax, diagnostix) all sit in layers above Core and may import it already; nothing in the graph stops them.

## User stories

> As the author of functax's EOF basis, I want the leading M patterns of a T × N data matrix without a full SVD, from a package no heavier than functax's own JAX extra, so that the cost follows M and not min(T, N) and the call still jits inside a larger chain.

> As the author of a solver library (gridax, sesmax, spectraldiffx), I want CG, multigrid and structured operators from a package whose changelog is only linear algebra, so that I move my pin when a solver changes and not when a Kalman filter does.

> As a contributor to gaussx's linear algebra, I want to run the tests of the operators and solvers without the GP, state-space and ensemble tests, so that a change to a preconditioner is checked by the files that can see it.

> As a user of pyrox or filterax, I want the split to cost me at most a dependency line, and nothing if `import gaussx` is kept.

## Background: the rungs

On the [role ladder](./kinds_and_roles.md) the cuts fall under the operators and between the strategies and the models.

| Rung | `gaussx-sketch` | `gaussx-linalg` | `gaussx-dist` |
| --- | --- | --- | --- |
| ⓪ structures | sketches, factor records (`CUR`, `ColumnID`) | operators, tags | none of its own |
| ① primitives | `range_finder`, `qb`, `randomized_svd`, `randomized_eigh`, `rp_cholesky`, `column_id`, `cur` | `solve`, `logdet`, `cholesky`, `sqrt`, `trace`, `eig`, `svd` | densities, KL, entropy, GMRF precision builders, quadrature nodes |
| ② strategies | none | solvers, log-determinant strategies, preconditioners | integrators |
| ③ models | none | none | GMRFs, likelihoods, SDE kernels |
| ④ algorithms | none | none | Kalman filters and smoothers, ensemble updates, Laplace, sites, natural-gradient updates |

Neither lower package has a model or an algorithm, which is what makes them safe to sit under every solver and every basis in the stack.

## Background maths

**Why the randomized methods are a package of their own.** They reach a matrix $\mathbf{A} \in \mathbb{R}^{M \times N}$ only through products with it. The range finder of Halko, Martinsson and Tropp draws a test matrix $\boldsymbol{\Omega} \in \mathbb{R}^{N \times (k+p)}$ and orthonormalises

```math
\mathbf{Y} = (\mathbf{A}\mathbf{A}^\top)^{q}\, \mathbf{A}\, \boldsymbol{\Omega}, \qquad \mathbf{Y} = \mathbf{Q}\mathbf{R},
```

with rank k, oversampling p and q power iterations. The truncated SVD is the SVD of the small matrix $\mathbf{B} = \mathbf{Q}^\top \mathbf{A} \in \mathbb{R}^{(k+p) \times N}$,

```math
\mathbf{B} = \tilde{\mathbf{U}}\, \mathbf{S}\, \mathbf{V}^\top, \qquad \mathbf{A} \approx (\mathbf{Q}\tilde{\mathbf{U}})\, \mathbf{S}\, \mathbf{V}^\top .
```

It costs 2(q + 1) passes over $\mathbf{A}$ with k + p vectors each, against the O(T N min(T, N)) of the economy SVD that `eof_basis` takes today. No solve, log-determinant or strategy is needed, so nothing in it has to call back into the dispatch below.

**The EOF basis is this problem.** With the centred and weighted data $\mathbf{X}\mathbf{W}^{1/2} = \mathbf{U}\mathbf{S}\mathbf{V}^\top$, the EOFs are $\boldsymbol{\Phi} = \mathbf{W}^{-1/2}\mathbf{V}$ and only the leading M rows of $\mathbf{V}^\top$ are kept, so a truncated SVD of rank M gives the same patterns when the spectrum decays.

**Why the linear-algebra package is one piece.** A primitive dispatches on the structure of its operator and, where no structure helps, hands the work to a strategy; a strategy is written in terms of the primitives. For the solve,

```math
\mathbf{x} = \mathrm{solve}(\mathbf{A}, \mathbf{b}) =
\begin{cases}
\text{a closed form of the structure of } \mathbf{A} & \text{(Kronecker, block, low-rank update, …)} \\
\mathrm{strategy.solve}(\mathbf{A}, \mathbf{b}) & \text{otherwise}
\end{cases}
```

and a strategy such as BBMM computes $\mathbf{b}^\top \mathbf{A}^{-1} \mathbf{b}$ and $\log\det\mathbf{A}$ together by calling the primitives on a preconditioned operator. The operators call the primitives too: a `KroneckerSum` solves through `eig` of its factors.

## Background: dependencies

**The edges of the sketch part.** `_sketching` (7 files, 37 KB) imports JAX, Equinox, lineax, einx and `gaussx._einx`, and nothing else. `_randomized` (7 files, 50 KB) adds three edges into the linear-algebra part:

| Module | Imports | From |
| --- | --- | --- |
| `_svd.py`, `_nystrom.py` | `symmetrize` | `_linalg/_symmetrize.py`, itself a leaf with no gaussx imports |
| `_nystrom.py` | `LowRankUpdate`, `svd_low_rank_plus_diag` | `_operators` (the return type of `randomized_nystrom`) |
| `_trace.py` | `resolve_sampler` | `_primitives/_samplers.py`, which imports matfree |

The linear-algebra part imports the sketch part in eight modules (`_primitives` for `eig`, `svd`, `root` and `trace`; `_strategies` for the Nyström log-determinant and the sketch preconditioner; `_preconditioners` for Nyström and partial Cholesky), which is the direction the packages keep.

**The import cycle inside the linear-algebra part.** On `origin/main`, at module scope or inside functions:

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

**The Gaussian part.** Inside it the edges point one way, with `_inference` on top:

| Subpackage | Imports, inside the Gaussian part |
| --- | --- |
| `_gmrf` | none |
| `_distributions` | `_gmrf` |
| `_expfam`, `_gp`, `_quadrature` | `_distributions` |
| `_ssm` | `_distributions`, `_quadrature` |
| `_inference` | `_distributions`, `_gmrf`, `_gp`, `_quadrature`, `_ssm` |

## The graph after the split

**Inside Core.** The graph lets an edge inside one repository stay level, so the three packages share gaussx's tier. functax moves up one tier to import the sketch package, and the two Core libraries that import functax move with it.

| Package | Layer, tier today | After | Imports (ours) |
| --- | --- | --- | --- |
| pipekit | Core, 0 | Core, 0 | none |
| `gaussx-sketch` | Core, 0 (in gaussx) | Core, 0 | none |
| `gaussx-linalg` | Core, 0 (in gaussx) | Core, 0 | `gaussx-sketch` |
| `gaussx-dist` | Core, 0 (in gaussx) | Core, 0 | `gaussx-linalg` |
| functax | Core, 0 | Core, 1 | `gaussx-sketch`, behind an extra |
| argminax | Core, 1 | Core, 1 | `gaussx-dist`; it does not import functax |
| integrix | Core, 1 | Core, 2 | functax |
| `gauss-flows-maps` | Core, 1 | Core, 2 | functax |

In `scripts/dependency_graph.py` this is `functax: 1` and `integrix: 2` in `TIERS["core"]`, `("core", 2)` for `gauss-flows-maps` in `PACKAGE_LAYERS`, and a third entry in `TIER_ROLES["core"]`. No layer changes, and no library above Core changes its tier, since every layer above may import any tier of Core.

**Every package that imports gaussx.** Nineteen packages in fourteen repositories import gaussx in their source today, and functax becomes the twentieth. Each edge of the figure is the highest gaussx package a consumer imports from; a consumer of `gaussx-dist` reaches the other two through it.

```mermaid
flowchart BT
  subgraph gx["gaussx · Core 0"]
    sketch["gaussx-sketch"]
    linalg["gaussx-linalg"]
    dist["gaussx-dist"]
    linalg --> sketch
    dist --> linalg
  end
  subgraph core["Core"]
    functax["functax"]
    argminax["argminax"]
  end
  subgraph numerics["GeoNumerics"]
    spectraldiffx["spectraldiffx"]
    gridax["gridax"]
  end
  subgraph geoml["GeoML"]
    gfmodels["gauss-flows-models"]
    kernellib["kernellib"]
    pyroxgauss["pyrox-gauss"]
    filterax["filterax"]
    manipy["manipy"]
    pyroxgp["pyrox-gp"]
    pyroxlgm["pyrox-lgm"]
    pyroxnn["pyrox-nn"]
    pyroxssm["pyrox-ssm"]
    vardax["vardax"]
  end
  subgraph geomodels["GeoModels"]
    radtrax["radtrax"]
    sesmaxcore["sesmax-core"]
    sesmaxocean["sesmax-ocean"]
    plumax["plumax"]
  end
  subgraph outside["Not in geostack's graph"]
    somax["somax"]
    optaxbayes["optax_bayes"]
  end
  functax -.-> sketch
  spectraldiffx --> linalg
  gridax --> linalg
  manipy --> linalg
  sesmaxcore --> linalg
  sesmaxocean --> linalg
  somax --> linalg
  optaxbayes --> linalg
  argminax --> dist
  gfmodels --> dist
  kernellib --> dist
  pyroxgauss --> dist
  filterax --> dist
  pyroxgp --> dist
  pyroxlgm --> dist
  pyroxnn --> dist
  pyroxssm --> dist
  vardax --> dist
  radtrax --> dist
  plumax --> dist
```

The dashed edge is the new one, behind functax's extra.

**What each one imports.** The counts are the public names its source imports from each of the three packages (tests and docs left out; `randomized_nystrom` counted with the linear algebra, where it stays). The graph asks that every import be declared, so a package declares each gaussx package it imports from by name, not only the highest.

| Package | Layer, tier | Sketch | Linear algebra | Gaussian | Declares after the split |
| --- | --- | --- | --- | --- | --- |
| functax | Core, 1 | 1 (new) | 0 | 0 | `gaussx-sketch` (extra) |
| argminax | Core, 1 | 1 | 15 | 9 | all three |
| spectraldiffx | GeoNumerics, 0 | 0 | 7 | 0 | `gaussx-linalg` |
| gridax | GeoNumerics, 1 | 0 | 9 | 0 | `gaussx-linalg` |
| `gauss-flows-models` | GeoML, 0 | 0 | 5 | 14 | `gaussx-linalg`, `gaussx-dist` |
| kernellib | GeoML, 1 | 3 | 19 | 3 | all three |
| `pyrox-gauss` | GeoML, 1 | 0 | 13 | 14 | `gaussx-linalg`, `gaussx-dist` |
| filterax | GeoML, 2 | 0 | 7 | 30 | `gaussx-linalg`, `gaussx-dist` |
| manipy | GeoML, 2 | 0 | 3 | 0 | `gaussx-linalg` |
| `pyrox-gp` | GeoML, 3 | 0 | 24 | 33 | `gaussx-linalg`, `gaussx-dist` |
| `pyrox-lgm` | GeoML, 3 | 0 | 8 | 30 | `gaussx-linalg`, `gaussx-dist` |
| `pyrox-nn` | GeoML, 3 | 0 | 6 | 1 | `gaussx-linalg`, `gaussx-dist` |
| `pyrox-ssm` | GeoML, 3 | 0 | 5 | 33 | `gaussx-linalg`, `gaussx-dist` |
| vardax | GeoML, 3 | 0 | 15 | 5 | `gaussx-linalg`, `gaussx-dist` |
| radtrax | GeoModels, 0 | 1 | 6 | 3 | all three |
| `sesmax-core` | GeoModels, 0 | 0 | 4 | 0 | `gaussx-linalg` |
| `sesmax-ocean` | GeoModels, 0 | 0 | 3 | 0 | `gaussx-linalg` |
| plumax | GeoModels, 1 | 0 | 4 | 3 | `gaussx-linalg`, `gaussx-dist` |
| somax | not in the graph | 0 | 1 | 0 | `gaussx-linalg` |
| optax_bayes | not in the graph | 0 | 4 | 0 | `gaussx-linalg` |

The sketch names imported directly are `randomized_eigh` (argminax), `randomized_eigh`, `rp_cholesky` and `hadamard_transform` (kernellib) and `randomized_svd` (radtrax). `pyrox-nn`'s one Gaussian name and the three of kernellib, radtrax and plumax are what keeps each of them on `gaussx-dist`.

**Declared and not imported.** Five `pyproject.toml` files list gaussx while no source file under them imports it: integrix, `gauss-flows-maps`, and the workspace roots of pyrox, sesmax and gridax. Each drops the line or, for a workspace root that only pins its members' version, renames it.

**No package of the stack imports gaussx in the other layers.** pipekit, geotoolz, geophysix, radiomax, tracerax, diagnostix, geonnax and xtremax have no import of gaussx; the split changes nothing for them, and they gain three smaller packages they could import.

## What moves

| From `src/gaussx/` | To |
| --- | --- |
| `_sketching`, `_randomized` (without `_trace.py`) | `packages/gaussx-sketch/src/gaussx_sketch/` |
| `_operators`, `_primitives`, `_strategies`, `_preconditioners`, `_linalg`, `_sparse`, `_solve_frontend.py`, `_tags.py`, `_known_values.py`, `_testing.py`, `_deprecation.py` | `packages/gaussx-linalg/src/gaussx_linalg/` |
| `_distributions`, `_expfam`, `_gmrf`, `_gp`, `_quadrature`, `_ssm`, `_inference` | `packages/gaussx-dist/src/gaussx_dist/` |
| `__init__.py` | split in three |

Tests follow their subpackage, and the 22 repository-wide test files stay at the workspace root.
Nothing leaves gaussx for another repository on this page.

**Four changes cut the sketch part free**, and can merge before anything moves:

1. **Nyström.** `randomized_nystrom` is divided into `nystrom_factors`, which returns (U, γ̂) and goes to the sketch package, and the wrapper that builds the `LowRankUpdate`, which stays with the operator in `gaussx-linalg` under the name `randomized_nystrom`. Its result is unchanged.
2. **Hutch++.** `hutchpp_trace` moves from `_randomized/_trace.py` to `_primitives`, next to the trace primitive that is its only caller, taking the matfree sampler with it. It is a trace estimator, not a factorisation, and it is what would bring matfree into the sketch package.
3. **`symmetrize`.** The two sketch modules that call it take a private one-line helper of their own; the public `symmetrize` stays in `gaussx-linalg`.
4. **Pivoted Cholesky.** `_preconditioners/_partial_cholesky.py` imports the private `_pivoted_cholesky` of `_randomized/_rpcholesky.py`. It gets a public name in the sketch package, so that no package imports a private module of another.

**The einx wrappers** (`_einx.py`, four functions, 4 KB) are used by all three packages. Each package carries its own copy, and a test at the workspace root asserts that the three files are identical, so no package imports a private module of another.

## Background numerics

**Nothing computes differently.** The split moves modules; no operator, solve, density or filter changes (gate GX-G2).

**One `jit` boundary.** No package jits internally; the caller jits once at the top, as in the rest of the stack.

**The randomized SVD traces.** Its shapes are fixed by the rank and the oversampling, so a chain that centres the data, takes a randomized SVD, projects on the EOFs and returns the unexplained variance compiles under one `jax.jit` and has a finite gradient with respect to the data. On the toy matrix below it returns an unexplained variance of 8.513 × 10⁻³ for five modes, the value of the exact SVD to the four digits printed (gaussx 0.8.4).

**It needs power iterations on slowly decaying spectra.** On a toy data matrix (T = 200, N = 2,000, twenty modes with singular values 10 · 0.6ᵃ plus noise of standard deviation 10⁻³, float64, gaussx 0.8.4, functax 0.0.15, JAX 0.12.1), the leading five EOFs from `gaussx.randomized_svd` against those of `eof_basis`:

| `n_power_iter` | Largest relative error of the singular values | Sine of the largest principal angle |
| --- | --- | --- |
| 0 | 1.1 × 10⁻² | 2.4 × 10⁻² |
| 2 (the default) | 8.8 × 10⁻¹⁴ | 3.3 × 10⁻⁸ |

So the exact SVD stays the default of `eof_basis`, and the randomized one is asked for by name, with its rank, oversampling, power iterations and key in the caller's hands.

**NumPy.** `eof_basis` runs on NumPy alone today and returns arrays of its input's namespace. That stays for the exact path. The randomized path is JAX-only: it needs the `jax` extra and the new one, and raises `MissingExtraError` without them, as the SciPy-backed schemes do.

## API proposal

### The workspace

```toml
# gaussx/pyproject.toml (the workspace root; no package of its own)
[tool.uv.workspace]
members = ["packages/*"]

# packages/gaussx-sketch/pyproject.toml
[project]
name = "gaussx-sketch"
dependencies = ["jax", "jaxlib", "equinox", "lineax", "jaxtyping", "einx"]

# packages/gaussx-linalg/pyproject.toml
[project]
name = "gaussx-linalg"
dependencies = ["gaussx-sketch", "jax", "jaxlib", "equinox", "lineax", "matfree",
                "jaxtyping", "einx", "optimistix", "scipy"]

# packages/gaussx-dist/pyproject.toml
[project]
name = "gaussx-dist"
dependencies = ["gaussx-linalg", "jax", "jaxlib", "equinox", "lineax", "matfree",
                "jaxtyping", "einx", "optimistix"]
```

Version floors are those of gaussx 0.8.4.
scipy is new on the list: `_sparse` imports `scipy.sparse` today, and gaussx gets it only because JAX depends on it.
Each package gets its own release-please component and tag (`gaussx-sketch-vX.Y.Z` and so on), as the members of pyrox, pipekit and gauss_flows do, and each pins the release of the package below it that it was tested with.

### `gaussx_sketch`

```python
# proposed (GX-D1; today gaussx): 16 of today's names, and one new
from gaussx_sketch import (
    AbstractSketch, GaussianSketch, OrthonormalSketch,       # ⓪ sketches
    SRHTSketch, SparseSignSketch, RowSamplingSketch,
    hadamard_transform,
    range_finder, qb,                                         # ① the range finder
    randomized_svd, randomized_eigh, rp_cholesky,             # ① factorisations
    column_id, cur, ColumnID, CUR,
    nystrom_factors,                                          # new: (U, γ̂) of randomized_nystrom
)
```

### `gaussx_linalg`

```python
# proposed (GX-D1; today gaussx): the same names
from gaussx_linalg import (
    Kronecker, BlockDiag, LowRankUpdate, MaskedOperator,     # ⓪ operators
    solve, logdet, cholesky, sqrt, trace, eig, svd,          # ① primitives
    CGSolver, DenseSolver, AutoSolver, BBMMSolver,           # ② strategies
    NystromPreconditioner, MultigridPreconditioner,          # ② preconditioners
    linear_solve_with_info, as_linear_operator,              # the front door
    randomized_nystrom,                                      # the LowRankUpdate wrapper
)
```

The 154 public names of the linear-algebra part, and `randomized_nystrom`.

### `gaussx_dist`

```python
# proposed (GX-D1; today gaussx): the same names
from gaussx_dist import (
    gaussian_log_prob, gaussian_kl, sample_mvn, GaussianMRF,  # densities and GMRFs
    GaussHermiteIntegrator, GaussianLikelihood,               # quadrature and likelihoods
    kalman_filter, rts_smoother, SDEKernel,                   # state space
    enkf_analysis, laplace_model, site_posterior,             # inference
)
```

The 218 public names of the Gaussian part.

### `gaussx`, if it is kept (GX-O1)

```python
# proposed (GX-O1 A): packages/gaussx/src/gaussx/__init__.py, the whole of the package
from gaussx_sketch import *
from gaussx_linalg import *
from gaussx_dist import *
```

`set(gaussx.__all__)` is then the set of 0.8.4.

### functax

```toml
# proposed (GX-D3, GX-O2): functax/pyproject.toml
[project.optional-dependencies]
jax = ["jax>=0.4.35", "equinox", "lineax", "einx", "jaxtyping"]      # today
scipy = ["scipy>=1.14"]                                               # today
sketch = ["functax[jax]", "gaussx-sketch"]                            # proposed
```

```python
# proposed (GX-O2; today functax.basis.eigen.eof_basis has no `method`)
# X W^½ ≈ U S Vᵀ of rank M: "exact" by the economy SVD, "randomized" by the range finder
# (T, N), M → Φ (N, M), σ (M,)
def eof_basis(
    data: Float[Array, "T N"],
    n_modes: int,
    *,
    center: bool = True,
    weights: Float[Array, " N"] | None = None,
    method: Literal["exact", "randomized"] = "exact",
    key: PRNGKeyArray | None = None,
    oversample: int = 10,
    n_power_iter: int = 2,
) -> tuple[Float[Array, "N M"], Float[Array, " M"]]: ...
```

`method="exact"` is today's code, on NumPy or JAX. `method="randomized"` calls `gaussx_sketch.randomized_svd` on the centred and weighted matrix, with the import inside the branch so that functax still imports without the extra.
functax's `AGENTS.md` rule gains one name: `gaussx-sketch`, behind the `sketch` extra, and no other stack library.

### What the consumers change

| Consumer | With `gaussx` kept (GX-O1 A) | Without it (GX-O1 B) |
| --- | --- | --- |
| the six linear-algebra-only consumers | nothing at the split; `gaussx-linalg` when each next moves its pin | `gaussx-linalg` and its import name, at the split |
| the eight others | nothing | `gaussx-dist` and up to three import names, at the split |
| pyrox | two private imports (`gaussx._deprecation.GaussxDeprecationWarning`, `gaussx._linalg._diag_inv._diag_inv_structured`) get public homes first | the same |
| integrix | drops a dependency it does not import; moves to Core tier 2 | the same |
| functax | the `sketch` extra and `method`; moves to Core tier 1 | the same |
| geostack | three or four packages for gaussx in the graph, Core's tiers, guards regenerated | the same |

## API usage examples

**EOFs by a randomized SVD, in one jitted chain.** The first two calls ran on 2 Dec 2026 and gave the numbers of "Background numerics"; the third is the proposal.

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

# proposed (GX-D3, GX-O2)
# the same patterns through eof_basis, then the share of variance left out, as one compiled function
# (T, N) → ()
@jax.jit
def unexplained(X, key):
    Phi, sigma = eof_basis(X, 5, method="randomized", key=key)
    anomaly = X - X.mean(0, keepdims=True)
    return jnp.sum((anomaly - anomaly @ Phi @ Phi.T) ** 2) / jnp.sum(anomaly ** 2)
```

**A solver consumer, on the linear-algebra package.**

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

**A Gaussian consumer.**

```python
# Shapes: T = 100 steps; D = 2 state dims

# proposed (GX-D1; today gaussx.kalman_filter, which GX-O1 A keeps working)
# p(x_{1:T} | y_{1:T}) of a linear Gaussian state-space model
from gaussx_dist import kalman_filter
filtered = kalman_filter(...)
```

## Gates

| Gate | Passes when |
| --- | --- |
| GX-G1 cut | no package imports one below it in the table of "Decision" |
| GX-G2 names | the public names of 0.8.4 are all still importable, as the same objects |
| GX-G3 sketch | `gaussx-sketch` installs and imports with functax's `jax` extra alone |
| GX-G4 light | importing a package loads no module of a package below it in the table |
| GX-G5 consumers | the fourteen consumers' tests pass |
| GX-G6 graph | geostack's dependency check passes with Core's new tiers |
| GX-G7 functax | the randomized EOFs match the exact ones, and jit |

**GX-G1 cut.** A test in each package fails if `gaussx_sketch` imports `gaussx_linalg` or `gaussx_dist`, or `gaussx_linalg` imports `gaussx_dist`; the sketch package's tests and doctests run with neither of the others installed, and the linear-algebra package's without `gaussx-dist`.

**GX-G2 names.** A snapshot of `gaussx.__all__` at v0.8.4 is the union of the three packages' `__all__` less `nystrom_factors`, with no name in two packages.

**GX-G3 sketch.** `uv pip install gaussx-sketch` in a clean environment installs none of matfree, optimistix or SciPy beyond what JAX brings, and `import gaussx_sketch` succeeds there.

**GX-G4 light.** After `import gaussx_sketch` in a fresh interpreter no module of `gaussx_linalg` or `gaussx_dist` is in `sys.modules`, and after `import gaussx_linalg` none of `gaussx_dist` (today `import gaussx` loads 210 gaussx modules).

**GX-G5 consumers.** Each consumer's test suite passes against the first split release: with its source untouched if `gaussx` is kept, with only its dependency line and import names changed if not.

**GX-G6 graph.** `tests/test_dependency_graph.py` in geostack passes with functax at Core tier 1 and integrix and `gauss-flows-maps` at Core tier 2, and the regenerated guards of gaussx, functax and gaussx's consumers list the edges they use.

**GX-G7 functax.** On the toy matrix of "Background numerics", `eof_basis(..., method="randomized")` with the default two power iterations matches `method="exact"` to 10⁻¹⁰ in the singular values, the function runs under `jax.jit`, `import functax` succeeds without the `sketch` extra, and `method="randomized"` without it raises `MissingExtraError`.

## Open questions

### GX-O1: is the name `gaussx` kept

- **(A) A fourth, thin package `gaussx` that depends on the three and re-exports them. Recommended.** `import gaussx` means what it means today, the fourteen consumers change nothing when the split lands, and each moves to the smaller package it needs when it next moves its pin. It costs a fourth release component and a namespace that does not say which package a name is in.
- **(B) No `gaussx` package.** Three names and nothing else; every consumer changes its dependency line and its imports with the split release, in fourteen PRs. It is the stack's usual choice of no compatibility layer, and the right one if the name should stop meaning "all of it".

### GX-O2: the extra and the argument in functax

Proposed as written above: an extra `sketch`, and `method="exact" | "randomized"` with `key`, `oversample` and `n_power_iter` on `eof_basis`. The alternatives are to put `gaussx-sketch` in the `jax` extra, so every JAX user of functax has it, and to take a callable `svd=` in place of `method`, which would also let a NumPy caller pass a routine of its own.

With all of gaussx below functax in the graph, the graph would also allow functax to import `gaussx-linalg` (its projection, kriging and fill routines call `lx.linear_solve` today). This page does not propose it; functax's rule names the sketch package only, and widening it is a decision of its own.

### GX-O3: a finer cut of the Gaussian package

Deferred, with the facts for a later page. `_ssm` is the largest subpackage (442 KB, 55 names) and is used by pyrox, filterax and gauss_flows. `_inference` (272 KB) holds two unrelated families: the ensemble updates (`_enkf.py`, `_etkf.py`, `_eki.py`, `_ensemble_smoother.py`, `_ensemble_stats.py`, `_inflation.py`, `_localization.py`), of which filterax imports 21 names, and the Laplace, site, natural-gradient and variational updates, which argminax and pyrox import. `_inference` imports every other Gaussian subpackage but `_expfam`, so it cannot be cut out without first separating those two families.
The name `gaussx-dist` covers more than distributions for the same reason: `_ssm` and `_inference` are 54% of its source.

## Risks

- **The workspace conversion is a migration.** CI, release-please, the docs site, the plugin skill and geostack's submodule all change for gaussx. Mitigation: one PR does the move with no behaviour change, after the four sketch changes have merged on their own.
- **Three release trains.** A change that touches linear algebra and Gaussians (seven of the last twelve releases) becomes two releases in order. Mitigation: each package pins the one below it exactly, so a consumer still moves one pin.
- **functax gains its first stack dependency.** A break in `gaussx-sketch` can now break functax, which thirteen repositories of the stack import. Mitigation: it is behind an extra and imported inside one branch, and gate GX-G7 checks that functax imports without it.
- **Core gets a third tier.** integrix and `gauss-flows-maps` move up; anything that later wants to sit beside functax and import it cannot. Accepted with GX-D3.
- **Private imports break.** pyrox imports two private paths. Mitigation: they get public homes before the split.

## Follow-up issues

None is filed. Each would be written to be self-contained.

| Step | Repository | Does | Gate |
| --- | --- | --- | --- |
| X1 | gaussx | the four changes that cut the sketch part free, with a guard test | GX-G1 for the sketch modules |
| X2 | pyrox, gaussx | public homes for the two private imports | GX-G5 |
| X3 | gaussx | the workspace conversion, with no behaviour change | GX-G1 to GX-G4 |
| X4 | geostack | the packages in the graph, Core's tiers, guards regenerated, pins moved | GX-G6 |
| X5 | functax | the `sketch` extra, `eof_basis(..., method=...)`, the rule in `AGENTS.md` | GX-G7 |
| X6 | the consumers, integrix | the dependency line, one PR each | GX-G5 |

X1 and X2 are independent of each other; X3 needs both; X4 needs X3's release; X5 needs X4, because functax's guard forbids the import until the tiers move; X6 needs X3's release.

## Decisions

| ID | Decision | Status |
| --- | --- | --- |
| GX-D1 | gaussx becomes a uv workspace of three packages: sketch, linear algebra and Gaussians | decided 2 Dec 2026 |
| GX-D2 | the names `gaussx-sketch`, `gaussx-linalg` and `gaussx-dist` | decided 2 Dec 2026 |
| GX-D3 | functax may import `gaussx-sketch` behind an extra, as it imports SciPy; functax moves to Core tier 1, integrix and `gauss-flows-maps` to Core tier 2 | decided 2 Dec 2026 (the import); the tier move follows from it |
| GX-D4 | `gaussx-linalg` is not cut further: it is one import cycle | open (proposed 2 Dec 2026) |
| GX-O1 | the name `gaussx` is kept as a thin package that re-exports the three (A), or dropped (B) | open; (A) recommended |
| GX-O2 | functax's extra is `sketch` and `eof_basis` takes `method`, `key`, `oversample` and `n_power_iter` | open (proposed) |
| GX-O3 | a finer cut of the Gaussian package | deferred |

GX-D1 to GX-D3 were decided by the owner on 2 Dec 2026, with the reason for GX-D3 that a packaged JAX routine is an optional numerical dependency like a SciPy one, and that being in JAX lets a chain of steps be jitted together.

## References

- Halko, N., Martinsson, P.-G. & Tropp, J. A. (2011). Finding structure with randomness: probabilistic algorithms for constructing approximate matrix decompositions. SIAM Review 53(2), 217–288 [@halko2011randomness]. Algorithms 4.4 and 5.1 are the range finder and the SVD of `gaussx._randomized`.
- Beckers, J.-M. & Rixen, M. (2003). EOF calculations and data filling from incomplete oceanographic datasets. Journal of Atmospheric and Oceanic Technology 20(12), 1839–1856 [@beckers2003eof]. The reference of `eof_basis`.
- The role ladder: [Kinds and roles](./kinds_and_roles.md).
- The rules of the graph: [the dependency graph page](../api/dependency_graph.md).
- The same kind of split, decided and built: [gauss_flows layout](./gauss_flows_layout.md).
- gaussx's layers and its dispatch core: [gaussx architecture](https://github.com/jejjohnson/gaussx/blob/main/docs/architecture.md).
