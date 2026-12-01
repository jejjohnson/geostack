---
title: "gauss_flows layout: gauss-flows-maps in Core, gauss-flows-models in GeoML"
subtitle: "Design · gauss_flows, geonnax, argminax, gaussx, pyrox, sesmax and the dependency graph"
short_title: gauss_flows layout
description: "gauss_flows becomes a uv workspace of two packages, cut along the role ladder. gauss-flows-maps (Core, tier 1) holds the structures, primitives and strategies of invertible and conditioned maps: bijections, surjections, reparametrisations, conditioners and monotone inverses. gauss-flows-models (GeoML, tier 0) holds the models and algorithms: flows, distributions, filters, training and information theory. geonnax, argminax, sesmax and pyrox import the maps package, and the import cycles found on the four companion pages disappear. Surveyed on origin/main on 1 December 2026."
date: 2026-12-01
keywords:
  - gauss_flows
  - package layout
  - role ladder
  - dependency graph
  - bijections
  - conditioning
  - reparametrisation
numbering:
  heading_1: true
  heading_2: true
  figure: true
  table: true
  code: true
---

1 Dec 2026 · decided by the owner on 1 Dec 2026; issues not yet filed

- **Status:** decided 1 Dec 2026 (the split, the names and per-package layers)
- **Repositories:** gauss_flows (split into two packages), geonnax, argminax, gaussx, pyrox, sesmax (consumers and donors), geostack (the dependency graph)
- **Supersedes:** where the four companion pages put things: [Shared conditioning](./shared_conditioning.md) (conditioners in geonnax, and its tier move S1), [Reparametrisation](./reparametrisation.md) (the contract in `argminax.reparam`, RP-O1 and RP-O2), and the destination of [gauss_flows#166](https://github.com/jejjohnson/gauss_flows/issues/166) (filed as argminax#110). The maths, gates and API of those pages stand; only the package that owns each name changes.

## Decision

gauss_flows becomes a uv workspace of two packages, cut along the [role ladder](./kinds_and_roles.md):

| Package | Layer, tier | Rungs | Holds |
| --- | --- | --- | --- |
| `gauss-flows-maps` | Core, 1 | ⓪ ① ② and setup | invertible and conditioned maps |
| `gauss-flows-models` | GeoML, 0 | ③ ④ and setup | flows, distributions, filters, training |

`gauss-flows-maps` (imported as `gauss_flows_maps`) holds the nouns, verbs and adverbs of the stack's parameterised maps: the bijection, surjection and injection contract with its log-determinants; the elementwise and structured reparametrisations and their paramax storage; the conditioners; the monotone inverse and its root finder; and the bijection layers built from them.
`gauss-flows-models` (imported as `gauss_flows_models`) holds the noun phrases and sentences built from them: flows, distributions, filters, continuous-time flows, training, initialisation and information theory.

geonnax, argminax, sesmax and pyrox import the maps package, which collects names that today live in geonnax, argminax, gaussx and sesmax.
Nothing imports `gauss-flows-models` except pyrox.

What does not change: the maths, gates and APIs of the four companion pages, flowjax as the base of every bijection, paramax as the storage of unconditional parameters, and functax and gaussx as the homes of interpolation and Gaussian algebra.

## Motivation

**The four companion pages left three conflicts.**

1. **gauss_flows and geonnax.** The conditioning page put conditioners in geonnax and moved gauss_flows a tier up to import them, although conditioners are about producing a map's parameters, which is gauss_flows's subject.
2. **gauss_flows and argminax.** gauss_flows was to import argminax (`monotone_inverse`, the reparametrisation contract), and the owner's wish that argminax use gauss_flows's bijections would have closed a cycle.
3. **Weight and layer.** argminax is Core; gauss_flows is GeoML and brings flowjax, diffrax, scikit-learn and (until [gauss_flows#165](https://github.com/jejjohnson/gauss_flows/issues/165)) numpyro, so argminax could not import it whole.

**The role ladder cuts gauss_flows where the layers need it cut.** Its bijections, surjections, reparametrisations and conditioners are ⓪ structures with ① primitives and ② strategies, which the libraries below and beside gauss_flows need. Its flows, distributions and filters are ③ models and ④ algorithms, which only gauss_flows's own users and pyrox need.

**The cut is clean in the code.** On `origin/main` (1 Dec 2026), no module of `transforms/`, `nn/time_net.py`, `conditioning.py`, `_protocols.py` or `utils.py` imports `distributions/`, `flows/`, `inference/`, `init/` or `info_theory.py` at runtime; only two docstring examples (`transforms/stochastic/vae.py` and `transforms/surjections/pool.py`) import `SurVAEFlow` and `VAE` from the top level, and they move to the models package's docs. The other direction is used: `flows/gaussianization.py`, `flows/survae.py`, `flows/class_cond_flow.py`, `distributions/sphere.py` and `init/rbig.py` import from `transforms/`.

**There are no users, so there is no compatibility to keep** (the owner, 1 Dec 2026).

## User stories

> As a library author below GeoML (argminax, a solver, a reparametrised model), I want bijections and positive maps from a light Core package, so that I do not install flows, distributions and their dependencies to get a softplus with an inverse.

> As a neural-field author in geonnax, I want FiLM and hypernetworks from the same package that gives gauss_flows its conditioners, so that both start from the same initialisation rules.

> As a flow author, I want the parts I compose (layers, conditioners, maps) separate from the models I fit, so that each has one obvious home.

## The rungs

Each piece of the four companion pages sits on one rung and in one package.

| Piece | Rung | Package | Comes from |
| --- | --- | --- | --- |
| bijection, surjection, injection contract | ⓪ structure | maps | gauss_flows `transforms/base.py`, flowjax |
| elementwise maps (exp, softplus, sigmoid, composed) | ⓪ structure | maps | argminax `Reparametrised` |
| structured maps (Cholesky factor, simplex) | ⓪ structure | maps | new (Reparametrisation page R2) |
| bijection layers: affine, coupling, linear, normalisation, periodic, reshape, classic | ⓪ structure | maps | gauss_flows `transforms/bijections/` |
| spline and histogram bijections, on functax | ⓪ structure | maps | gauss_flows `elementwise/`, `coupling/` |
| surjections and stochastic transforms | ⓪ structure | maps | gauss_flows `transforms/surjections/`, `stochastic/` |
| conditioners: `AffineModulation`, `ConcatConditioner`, `HyperLinear` | ⓪ structure | maps | geonnax `conditioning/` |
| time gates (`TimeFourier`, `TimeTanh`, `TimeIdentity`) | ⓪ structure | maps | gauss_flows `nn/time_net.py` |
| `forward`, `inverse`, `log_det`, `parameter()`, `zero_readout`, `pack_time_control` | ① primitive | maps | several |
| `monotone_inverse` | ① primitive | maps | gaussx `mixture_quantile` |
| `Chandrupatla` | ② strategy | maps | gaussx |
| identity-at-init, hyperfan calibration | setup | maps | Shared conditioning page B1, B3 |
| flows (`Transformed` builders, Gaussianization, RBIG, SurVAE, class-conditional) | ③ model | models | gauss_flows `flows/` |
| distributions (`LowRankGaussian`, `StructuredGaussian`, `GMRFBase`, `LinearGaussianSSM`, mixtures, conditional Gaussians, sphere) | ③ model | models | gauss_flows `distributions/`, Gaussians page |
| continuous-time flows (FFJORD) and their vector-field nets | ④ algorithm over a ⓪ field | models | gauss_flows `transforms/bijections/continuous/`, `nn/diffeq_nets.py`, `_divergence.py` |
| `normalizing_kalman_filter`, transform and conjugate filters | ③ model, ④ algorithm | models | gauss_flows `flows/` |
| information theory, training, RBIG initialisation | ④ algorithm, setup | models | gauss_flows `info_theory.py`, `inference/train.py`, `init/` |

**Continuous-time flows go to the models package.** A continuous flow's forward map is an ODE solve and its log-determinant a stochastic trace, so it is an algorithm over a vector field rather than a layer; it is also the only part of the maps side that needs diffrax and matfree. Moving it keeps the maps package's third-party dependencies to jax, jaxtyping, equinox, einops, einx, paramax, flowjax and optimistix, plus functax for the spline and histogram bijections.

**geonnax keeps the models built from conditioners.** `ConditionedINR` and `HyperSIREN` are ③ models over geonnax's SIREN; they import their conditioners from the maps package.

**argminax keeps the algorithms over maps.** The Laplace push-forward and sampling through a map are ④ algorithms; they take any object with `forward` through a `Protocol`, so argminax does not import the maps package.

## Dependencies

| Package | Layer, tier | Imports (ours) |
| --- | --- | --- |
| gaussx | Core, 0 | none |
| functax | Core, 0 | none |
| `gauss-flows-maps` | Core, 1 | functax |
| argminax | Core, 1 | gaussx; maps only through a `Protocol` |
| `gauss-flows-models` | GeoML, 0 | `gauss-flows-maps`, functax, gaussx |
| geonnax | GeoML, 0 | `gauss-flows-maps`, functax |
| kernellib | GeoML, 1 | geonnax, gaussx |
| pyrox (pyrox-flows, -nn, -gp, -ssm, -gauss) | GeoML, 2 | `gauss-flows-models`, `gauss-flows-maps`, geonnax, kernellib, argminax, gaussx |
| sesmax | GeoModels | `gauss-flows-maps`, argminax and others |

Every edge points down a tier or a layer.
The three conflicts are gone:

1. **gauss_flows and geonnax.** Neither imports the other; both import the maps package, so they stay side by side at GeoML tier 0 and the conditioning page's tier move S1 is dropped.
2. **gauss_flows and argminax.** The models package needs nothing from argminax, because `monotone_inverse` is in the maps package and a flow already is a map; argminax needs nothing from gauss_flows, because it types maps with a `Protocol`. Neither imports the other.
3. **gaussx.** `mixture_quantile` and `Chandrupatla` move up into the maps package, which gaussx never imports.

**Why the maps package is Core tier 1, not 0.** Its spline and histogram bijections are built on functax's interpolants (Core tier 0), and the graph forbids imports within a tier. At tier 1 it sits beside argminax and integrix, which is why argminax reaches it through a `Protocol` rather than an import.

## What moves

| From | Names | To |
| --- | --- | --- |
| geonnax `conditioning` | `AbstractConditioner`, `ConcatConditioner`, `AffineModulation` (`FiLM`), `HyperLinear` | maps |
| argminax `solve` | `Reparametrised` | maps |
| gaussx `_primitives` | `mixture_quantile` (as `monotone_inverse`), `Chandrupatla` | maps |
| sesmax-core | `positive`, `interval` | maps (`Reparametrised(...).parameter`) |
| gauss_flows | everything in the rung table above | maps or models |

geonnax keeps `ConditionedINR`, `GeneratedSiren` and `HyperSIREN`; argminax keeps `Laplace`, `laplace_mode` and its push-forward and sampling; gaussx keeps `mixture_quantile_gaussian_approx`.
Every move drops the old name with no deprecation window, and each PR body lists the old and new paths.
pyrox-nn's Bayesian conditioners swap the fields `proj` and `generator` by name; the fields keep their names, and only pyrox-nn's import path changes.

## The graph needs per-package layers

geostack's `scripts/dependency_graph.py` gives each repository one layer (the `CORE` set, or the folder under `references/`), and lets a workspace package take a different tier inside that layer (`PACKAGE_TIERS`, used for pyrox-gauss and pyrox-xtreme).
`gauss-flows-maps` needs a different layer from the rest of its repository.
The script gains a `PACKAGE_LAYERS` table, `{"gauss_flows": {"gauss-flows-maps": ("core", 1)}}`, read wherever it now reads the repository's layer, and its rules and generated guards treat the package as a Core repository of tier 1.
Recommended over giving the maps package its own repository, because workspaces are where the stack is heading ([geostack#252](https://github.com/jejjohnson/geostack/issues/252), [geostack#253](https://github.com/jejjohnson/geostack/issues/253)).

## API proposal

```python
# gauss_flows_maps
#   bijections     the contract, layers, spline and histogram bijections, time gates
#   surjections    surjections and stochastic transforms
#   reparam        Reparametrised, Composed, CholeskyFactor, Simplex, parameter()
#   conditioning   AbstractConditioner, ConcatConditioner, AffineModulation, HyperLinear,
#                  zero_readout, Conditioner (a conditioned bijection)
#   monotone       monotone_inverse, Chandrupatla
#
# gauss_flows_models
#   flows          Gaussianization, RBIG, SurVAE, class-conditional and continuous-time flows
#   distributions  LowRankGaussian, StructuredGaussian, GMRFBase, LinearGaussianSSM, mixtures
#   filters        normalizing_kalman_filter, transform and conjugate filters
#   inference      training and RBIG initialisation
#   info_theory    entropy, total correlation, mutual information, KL
```

```python
# argminax: the algorithms over maps, with no import of gauss_flows_maps
class Reparametrisation(Protocol):
    def forward(self, u): ...
    def inverse(self, x): ...

def push_forward(reparam: Reparametrisation, posterior: Laplace) -> Laplace: ...
def sample(reparam: Reparametrisation, posterior: Laplace, n: int, *, key) -> Array: ...
```

The module names are proposed; the issue that creates each package settles them.

## Gates

| Gate | Passes when |
| --- | --- |
| GL-G1 cut | maps imports nothing from models |
| GL-G2 graph | geostack's dependency check passes with the new layers |
| GL-G3 protocol | argminax samples through a maps object it never imported |
| GL-G4 weight | installing maps pulls no diffrax, matfree, scikit-learn or numpyro |
| GL-G5 consumers | geonnax, argminax, sesmax and pyrox tests pass |

**GL-G1 cut.** A test in the maps package fails if any module under `src/gauss_flows_maps` imports `gauss_flows_models`, and its doctests run without the models package installed.

**GL-G2 graph.** `tests/test_dependency_graph.py` in geostack passes with `gauss-flows-maps` at Core tier 1 and `gauss-flows-models` at GeoML tier 0, and the generated guards of gauss_flows, geonnax and argminax list the new edges.

**GL-G3 protocol.** argminax's `sample` and `push_forward`, given a `gauss_flows_maps.reparam.Reparametrised` and a `Laplace`, equal the results of today's `Reparametrised.sample` and `push_forward` to 1e-12 in float64, in a test that imports the maps package only in the test.

**GL-G4 weight.** `uv pip install gauss-flows-maps` in a clean environment installs none of diffrax, matfree, scikit-learn or numpyro.

**GL-G5 consumers.** geonnax's conditioning tests, argminax's reparametrisation tests, sesmax-core's tests and pyrox-nn's conditioning tests pass against the first maps release, with only import paths changed.

## Risks

- **The workspace split is a migration.** CI, release-please, the docs site and geostack's submodule change for gauss_flows. Mitigation: one issue does the split with no behaviour change, before anything moves in.
- **flowjax in Core.** The maps package brings flowjax, and through it optax, lineax, paramax and tqdm, into Core. They are third-party and small; accepted.
- **Many repositories move at once.** Mitigation: the order below adds each name to the maps package before its donor removes it, so no consumer is ever without a home.

## Follow-up issues

Each issue is written to be self-contained when filed.

| ID | Repo | Title |
| --- | --- | --- |
| L1 | geostack | `feat(dependency-graph): per-package layers, with gauss-flows-maps in Core tier 1` |
| L2 | gauss_flows | `build: a uv workspace of gauss-flows-maps and gauss-flows-models, with no behaviour change` |
| L3 | gauss_flows | [gauss_flows#166](https://github.com/jejjohnson/gauss_flows/issues/166): `feat(maps): monotone_inverse and Chandrupatla` (filed as argminax#110, transferred 1 Dec 2026) |
| L4 | gauss_flows | `feat(maps): reparametrisations: Reparametrised, Composed, CholeskyFactor, Simplex and parameter()` |
| L5 | gauss_flows | `feat(maps): conditioners with identity at init and hyperfan calibration` |
| L6 | argminax | `refactor!: Reparametrised leaves for gauss-flows-maps; push_forward and sample take a Protocol` |
| L7 | geonnax | `refactor!: conditioners come from gauss-flows-maps; ConditionedINR and HyperSIREN stay` |
| L8 | sesmax | `refactor(sesmax-core): positive and interval from gauss-flows-maps` |

[gaussx#905](https://github.com/jejjohnson/gaussx/issues/905) (gaussx drops `mixture_quantile`) and [pyrox#590](https://github.com/jejjohnson/pyrox/issues/590) (pyrox-nn's exact quantiles) point at L3 instead of argminax. The models-side issues of the [Gaussians](./gauss_flows_gaussians.md) and [Monotone maps](./monotone_maps.md) pages land in `gauss-flows-models` or `gauss-flows-maps` by the rung table, and the conditioning page's gauss_flows issues F1 to F4 land in the maps package.

**Order.** L1 and L2 go first and in parallel. L3, L4 and L5 follow L2. L6 follows L4, L7 follows L5, and L8 follows L4. gaussx#905 follows L3.

```mermaid
flowchart TD
  L1["L1 graph layers"] --> L3["L3 monotone"]
  L2["L2 workspace"] --> L3
  L2 --> L4["L4 reparam"]
  L2 --> L5["L5 conditioners"]
  L4 --> L6["L6 argminax"]
  L5 --> L7["L7 geonnax"]
  L4 --> L8["L8 sesmax"]
  L3 --> X905["gaussx#905"]
  L3 --> P590["pyrox#590"]
```

## Decisions

| ID | Decision | Status |
| --- | --- | --- |
| GL-D1 | gauss_flows splits into `gauss-flows-maps` (Core 1) and `gauss-flows-models` (GeoML 0) along the role ladder | decided 1 Dec 2026 |
| GL-D2 | the names: `gauss-flows-maps` (not `-ops`, which means pipekit Operators in this stack) and `gauss-flows-models` | decided 1 Dec 2026 |
| GL-D3 | geostack's graph gains per-package layers, rather than a separate repository for the maps package | decided 1 Dec 2026 |
| GL-D4 | continuous-time flows go to the models package, so the maps package needs neither diffrax nor matfree | proposed |

GL-D4 follows from the rung table and the measured imports but was not asked about; it is the one call on this page the owner has not yet made.

## References

- The role ladder: [Kinds and roles](./kinds_and_roles.md).
- The rules of the graph: [the dependency graph page](../api/dependency_graph.md).
