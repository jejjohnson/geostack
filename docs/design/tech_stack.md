---
title: "The GeoStack tech stack: what exists, and how it links to the courses"
subtitle: "GeoStack · read from the repos on 5 December 2026"
short_title: "Tech stack"
description: "Every library in the stack as read from its repository on 5 December 2026: its layer, its planned repo, what it builds on, and the courses and campaign phases that use it."
label: "design-tech-stack"
date: "2026-12-05"
keywords: ["tech stack", "libraries", "layers", "repositories", "courses"]
numbering:
  table: true
---

+++ {"part": "abstract"}

Every library in the stack, read from its repository today: its layer, the repo it is planned to live in, its packages and version, what it builds on, and which courses and campaign phases use it. It reads top to bottom, from the third-party foundations to the applications. The design behind it is on the GeoStack site; the teaching is on the [course overview](xref:geoknowledge#course-hub) and the [capstone bank](xref:geoknowledge#course-capstone-bank).

+++

(design-tech-stack-glance)=
## The stack at a glance

Six layers. The rule is that a library imports only from its own layer or the ones above it on this page; three Core libraries break it today (see the loose ends). Twenty-four libraries have code, meshax since 22 December 2026; GeoBench is planned. Tap a chip for its card.

(fig-design-tech-stack-layers)=
::::{div}
:class: gs-figure

<div class="gs-ts-key"><span class="gs-ts-chip gs-ts-s-released">released, active</span><span class="gs-ts-chip gs-ts-s-early">early (0.0.x)</span><span class="gs-ts-chip gs-ts-s-planned">planned, no code</span><span class="gs-ts-chip gs-ts-s-behind">behind the decisions</span></div>
<div class="gs-ts-stack" aria-label="The six layers of the stack, foundations first">
<div class="gs-ts-layer gs-co-pro"><span class="gs-ts-lname">Foundations</span><span class="gs-ts-lsub">third-party libraries the stack builds on and does not contribute to</span><div class="gs-ts-chips"><span class="gs-ts-chip">JAX</span><span class="gs-ts-chip">Equinox</span><span class="gs-ts-chip">lineax</span><span class="gs-ts-chip">optimistix</span><span class="gs-ts-chip">diffrax</span><span class="gs-ts-chip">optax</span><span class="gs-ts-chip">NumPyro</span><span class="gs-ts-chip">einx</span><span class="gs-ts-chip">matfree</span><span class="gs-ts-chip">flowjax</span><span class="gs-ts-chip">xarray</span><span class="gs-ts-chip">coordax</span><span class="gs-ts-chip">georeader</span><span class="gs-ts-chip">Grain</span><span class="gs-ts-chip">Icechunk (planned)</span></div></div>
<div class="gs-ts-down">↓ used by</div>
<div class="gs-ts-layer gs-co-inv"><span class="gs-ts-lname">Core</span><span class="gs-ts-lsub">maths and plumbing that know no geography</span><div class="gs-ts-chips"><a class="gs-ts-chip gs-ts-s-released" href="#design-tech-stack-lib-gaussx">gaussx <span class="gs-ts-ver">0.11</span></a><a class="gs-ts-chip gs-ts-s-released" href="#design-tech-stack-lib-functax">functax <span class="gs-ts-ver">0.0.18</span></a><a class="gs-ts-chip gs-ts-s-released" href="#design-tech-stack-lib-integrix">integrix <span class="gs-ts-ver">0.0.18</span></a><a class="gs-ts-chip gs-ts-s-released" href="#design-tech-stack-lib-kernellib">kernellib <span class="gs-ts-ver">0.0.24</span></a><a class="gs-ts-chip gs-ts-s-released" href="#design-tech-stack-lib-geonnax">geonnax <span class="gs-ts-ver">0.2</span></a><a class="gs-ts-chip gs-ts-s-released" href="#design-tech-stack-lib-pipekit">pipekit <span class="gs-ts-ver">0.3</span></a><a class="gs-ts-chip gs-ts-s-released" href="#design-tech-stack-lib-argminax">argminax <span class="gs-ts-ver">0.1.2</span></a><a class="gs-ts-chip gs-ts-s-released" href="#design-tech-stack-lib-filterax">filterax <span class="gs-ts-ver">0.0.10</span></a><a class="gs-ts-chip gs-ts-s-released" href="#design-tech-stack-lib-vardax">vardax <span class="gs-ts-ver">0.5.1</span></a><a class="gs-ts-chip gs-ts-s-released" href="#design-tech-stack-lib-gauss_flows">gauss_flows <span class="gs-ts-ver">0.3</span></a><a class="gs-ts-chip gs-ts-s-released" href="#design-tech-stack-lib-manipy">manipy <span class="gs-ts-ver">0.1.1</span></a><a class="gs-ts-chip gs-ts-s-released" href="#design-tech-stack-lib-pyrox">pyrox <span class="gs-ts-ver">0.3</span></a></div></div>
<div class="gs-ts-down">↓ used by</div>
<div class="gs-ts-layer gs-co-dif"><span class="gs-ts-lname">GeoNumerics</span><span class="gs-ts-lsub">geophysical maths on plain arrays</span><div class="gs-ts-chips"><a class="gs-ts-chip gs-ts-s-early" href="#design-tech-stack-lib-geophysix">geophysix <span class="gs-ts-ver">0.0.13</span></a><a class="gs-ts-chip gs-ts-s-released" href="#design-tech-stack-lib-gridax">gridax <span class="gs-ts-ver">0.4.6</span></a><a class="gs-ts-chip gs-ts-s-released" href="#design-tech-stack-lib-spectraldiffx">spectraldiffx <span class="gs-ts-ver">0.1.3</span></a><a class="gs-ts-chip gs-ts-s-early" href="#design-tech-stack-lib-diagnostix">diagnostix <span class="gs-ts-ver">0.0.13</span></a><a class="gs-ts-chip gs-ts-s-early" href="#design-tech-stack-lib-radiomax">radiomax <span class="gs-ts-ver">0.0.17</span></a><a class="gs-ts-chip gs-ts-s-released" href="#design-tech-stack-lib-tracerax">tracerax <span class="gs-ts-ver">0.2.1</span></a><a class="gs-ts-chip gs-ts-s-released" href="#design-tech-stack-lib-meshax">meshax <span class="gs-ts-ver">0.1</span></a></div></div>
<div class="gs-ts-down">↓ used by</div>
<div class="gs-ts-layer gs-co-comp"><span class="gs-ts-lname">GeoStack</span><span class="gs-ts-lsub">the geotoolz repo: carriers, real data, operators on both lanes</span><div class="gs-ts-chips"><a class="gs-ts-chip gs-ts-s-released" href="#design-tech-stack-lib-geotoolz">geotoolz <span class="gs-ts-ver">0.14</span></a></div></div>
<div class="gs-ts-down">↓ used by</div>
<div class="gs-ts-layer gs-co-sol"><span class="gs-ts-lname">GeoModels</span><span class="gs-ts-lsub">the physics: transport, radiative transfer, simple Earth-system models</span><div class="gs-ts-chips"><a class="gs-ts-chip gs-ts-s-released" href="#design-tech-stack-lib-plumax">plumax <span class="gs-ts-ver">0.7.1</span></a><a class="gs-ts-chip gs-ts-s-released" href="#design-tech-stack-lib-radtrax">radtrax <span class="gs-ts-ver">0.2.3</span></a><a class="gs-ts-chip gs-ts-s-released" href="#design-tech-stack-lib-sesmax">sesmax <span class="gs-ts-ver">0.3.1 (core)</span></a></div></div>
<div class="gs-ts-down">↓ used by</div>
<div class="gs-ts-layer gs-co-per"><span class="gs-ts-lname">GeoBench and GeoApps</span><span class="gs-ts-lsub">the runs and the applications on top</span><div class="gs-ts-chips"><a class="gs-ts-chip gs-ts-s-planned" href="#design-tech-stack-lib-geobench">GeoBench</a><a class="gs-ts-chip gs-ts-s-behind" href="#design-tech-stack-lib-geoapps">geoapps <span class="gs-ts-ver">0.0.1</span></a></div></div>
</div>

:::{div}
:class: gs-figcap
The six layers, foundations first; each library with its version, coloured by status. Choose a library to read its card.
:::
::::

(design-tech-stack-repos)=
## Repos: today and the plan

Today every library is its own repository, most of them uv workspaces with several packages. The plan, decided on 14 December 2026, groups them into nine repos by shelf, the shelves of the five lenses: describe, fit, physics, data, assemble and orchestrate. A repo is named after its base package (the one the others in it build on) unless it has none, and imports only from repos above it in this table (pipekit imports neither gaussx nor functax).

:::{table} Repos: today and the plan.
:label: tbl-design-tech-stack-repos
| Planned repo | Layer · shelf | Libraries | Note |
| --- | --- | --- | --- |
| **gaussx** | Core · describe | [gaussx](#design-tech-stack-lib-gaussx) 0.11 | already one repo; inherits lineax |
| **functax** | Core · describe | [functax](#design-tech-stack-lib-functax) 0.0.18, [integrix](#design-tech-stack-lib-integrix) 0.0.18, [kernellib](#design-tech-stack-lib-kernellib) 0.0.24, [gauss_flows](#design-tech-stack-lib-gauss_flows) 0.3, [geonnax](#design-tech-stack-lib-geonnax) 0.2 | the functax repo becomes the workspace; inherits diffrax |
| **pipekit** | Core · orchestrate | [pipekit](#design-tech-stack-lib-pipekit) 0.3 | already one repo |
| **inferax** | Core · fit | [argminax](#design-tech-stack-lib-argminax) 0.1.2, [filterax](#design-tech-stack-lib-filterax) 0.0.10, [vardax](#design-tech-stack-lib-vardax) 0.5.1, [manipy](#design-tech-stack-lib-manipy) 0.1.1 | the one new repo in Core; inherits optimistix |
| **pyrox** | Core · fit | [pyrox](#design-tech-stack-lib-pyrox) 0.3 | already one repo |
| **geonumerix** | GeoNumerics · physics | [geophysix](#design-tech-stack-lib-geophysix) 0.0.13, [gridax](#design-tech-stack-lib-gridax) 0.4.6, [spectraldiffx](#design-tech-stack-lib-spectraldiffx) 0.1.3, [diagnostix](#design-tech-stack-lib-diagnostix) 0.0.13, [radiomax](#design-tech-stack-lib-radiomax) 0.0.17, [tracerax](#design-tech-stack-lib-tracerax) 0.2.1, [meshax](#design-tech-stack-lib-meshax) 0.1 | geogrids and geofields folded into one; named after its layer, since geophysix, its base, is a small part of it |
| **geotoolz** | GeoStack · data | [geotoolz](#design-tech-stack-lib-geotoolz) 0.14 | already one repo, xrtoolz inside |
| **geomodels** | GeoModels · assemble | [plumax](#design-tech-stack-lib-plumax) 0.7.1, [radtrax](#design-tech-stack-lib-radtrax) 0.2.3, [sesmax](#design-tech-stack-lib-sesmax) 0.3.1 (core) |  |
| **geobench** | GeoBench | [GeoBench](#design-tech-stack-lib-geobench) | no repo yet |
:::

(design-tech-stack-libs)=
## Libraries

One card per library: what it owns, its packages, what it builds on in the stack, and which courses teach with it. Versions are the umbrella or main package on the main branch; line counts are Python source outside tests and docs, to the nearest thousand.

### Core

(design-tech-stack-lib-gaussx)=
#### gaussx

*released, active* · v0.11 · last commit 2026-12-05 · 74k lines · planned repo: gaussx · [GitHub](https://github.com/jejjohnson/gaussx) · [docs](https://jejjohnson.github.io/gaussx)

structured linear algebra and Gaussian inference: sketches, structured operators and their solvers, Kalman filters and GP primitives

Packages
: `gaussx` `gaussx-sketch` `gaussx-linalg` `gaussx-infer`

Imports
: nothing else in the stack

Courses
: [Operators](xref:geoknowledge#course-operators) · [Numerical methods](xref:geoknowledge#course-numerical-methods) · [Scientific ML](xref:geoknowledge#course-scientific-ml) · [Algorithms](xref:geoknowledge#course-algorithms)

(design-tech-stack-lib-functax)=
#### functax

*released, active* · v0.0.18 · last commit 2026-12-05 · 33k lines · planned repo: functax · [GitHub](https://github.com/jejjohnson/functax) · [docs](https://jejjohnson.github.io/functax)

function approximation: bases, interpolation plans with adjoints, quadrature rules and transforms

Packages
: `functax`

Imports
: nothing else in the stack

Courses
: [Maths for Earth Scientists](xref:geoknowledge#course-maths) · [Operators](xref:geoknowledge#course-operators) · [Numerical methods](xref:geoknowledge#course-numerical-methods) · [Scientific ML](xref:geoknowledge#course-scientific-ml)

(design-tech-stack-lib-integrix)=
#### integrix

*released, active* · v0.0.18 · last commit 2026-12-05 · 13k lines · planned repo: functax · [GitHub](https://github.com/jejjohnson/integrix) · [docs](https://jejjohnson.github.io/integrix)

integration of every kind: quadrature sums, running integrals, time steppers, adjoints, expectations

Packages
: `integrix`

Imports
: [functax](#design-tech-stack-lib-functax) 0.0.18 [gaussx](#design-tech-stack-lib-gaussx) 0.11

Courses
: [Maths for Earth Scientists](xref:geoknowledge#course-maths) · [Numerical methods](xref:geoknowledge#course-numerical-methods) · [Operators](xref:geoknowledge#course-operators)

(design-tech-stack-lib-kernellib)=
#### kernellib

*released, active* · v0.0.24 · last commit 2026-12-05 · 30k lines · planned repo: functax · [GitHub](https://github.com/jejjohnson/kernellib) · [docs](https://jejjohnson.github.io/kernellib)

kernels and scalable kernel methods: operators that are never formed, random and Nyström features, HSIC

Packages
: `kernellib`

Imports
: [functax](#design-tech-stack-lib-functax) 0.0.18 [gaussx](#design-tech-stack-lib-gaussx) 0.11 [geophysix](#design-tech-stack-lib-geophysix) 0.0.13

Courses
: [Scientific ML](xref:geoknowledge#course-scientific-ml) · [Operators](xref:geoknowledge#course-operators)

(design-tech-stack-lib-geonnax)=
#### geonnax

*released, active* · v0.2 · last commit 2026-12-05 · 18k lines · planned repo: functax · [GitHub](https://github.com/jejjohnson/geonnax) · [docs](https://jejjohnson.github.io/geonnax)

networks, neural operators and basis functions for fields on the plane and the sphere

Packages
: `geonnax`

Imports
: [functax](#design-tech-stack-lib-functax) 0.0.18 [gauss_flows](#design-tech-stack-lib-gauss_flows) 0.3

Courses
: [Scientific ML](xref:geoknowledge#course-scientific-ml) · [Operators](xref:geoknowledge#course-operators)

(design-tech-stack-lib-pipekit)=
#### pipekit

*released, active* · v0.3 · last commit 2026-12-05 · 37k lines · planned repo: pipekit · [GitHub](https://github.com/jejjohnson/pipekit) · [docs](https://jejjohnson.github.io/pipekit)

composable scientific pipelines: every step an operator, from reading a scene to training, assimilating, scoring and registering

Packages
: `pipekit` `pipekit-ops` `pipekit-array` `pipekit-jax` `pipekit-train` `pipekit-cycle` `pipekit-evaluate` `pipekit-experiment`

Imports
: nothing else in the stack

Courses
: [Orchestration](xref:geoknowledge#course-orchestration) · [Data structures](xref:geoknowledge#course-data-structures) · [Engineering](xref:geoknowledge#course-engineering) · [Scientific ML](xref:geoknowledge#course-scientific-ml)

(design-tech-stack-lib-argminax)=
#### argminax

*released, active* · v0.1.2 · last commit 2026-12-05 · 8k lines · planned repo: inferax · [GitHub](https://github.com/jejjohnson/argminax) · [docs](https://jejjohnson.github.io/argminax)

optimisation with uncertainty at the minimum: solvers, curvature, retrieval diagnostics, minimiser adjoints, Bayesian optimisers (absorbed optax_bayes)

Packages
: `argminax`

Imports
: [gaussx](#design-tech-stack-lib-gaussx) 0.11

Courses
: [Numerical methods](xref:geoknowledge#course-numerical-methods) · [Scientific ML](xref:geoknowledge#course-scientific-ml) · [Mathematical modelling](xref:geoknowledge#course-modelling)

(design-tech-stack-lib-filterax)=
#### filterax

*released, active* · v0.0.10 · last commit 2026-12-05 · 14k lines · planned repo: inferax · [GitHub](https://github.com/jejjohnson/filterax) · [docs](https://jejjohnson.github.io/filterax)

ensemble Kalman filters, smoothers and inversion; sequential Monte Carlo

Packages
: `filterax`

Imports
: [diagnostix](#design-tech-stack-lib-diagnostix) 0.0.13 [gaussx](#design-tech-stack-lib-gaussx) 0.11 [geophysix](#design-tech-stack-lib-geophysix) 0.0.13 [integrix](#design-tech-stack-lib-integrix) 0.0.18 [kernellib](#design-tech-stack-lib-kernellib) 0.0.24

Courses
: [Scientific ML](xref:geoknowledge#course-scientific-ml) · [Numerical methods](xref:geoknowledge#course-numerical-methods)

(design-tech-stack-lib-vardax)=
#### vardax

*released, active* · v0.5.1 · last commit 2026-12-05 · 20k lines · planned repo: inferax · [GitHub](https://github.com/jejjohnson/vardax) · [docs](https://jejjohnson.github.io/vardax)

variational data assimilation: seven analysis methods for one cost, from BLUE to amortised posteriors

Packages
: `vardax`

Imports
: [argminax](#design-tech-stack-lib-argminax) 0.1.2 [diagnostix](#design-tech-stack-lib-diagnostix) 0.0.13 [functax](#design-tech-stack-lib-functax) 0.0.18 [gaussx](#design-tech-stack-lib-gaussx) 0.11 [geonnax](#design-tech-stack-lib-geonnax) 0.2 [integrix](#design-tech-stack-lib-integrix) 0.0.18 [pipekit](#design-tech-stack-lib-pipekit) 0.3

Courses
: [Scientific ML](xref:geoknowledge#course-scientific-ml) · [Numerical methods](xref:geoknowledge#course-numerical-methods) · [Operators](xref:geoknowledge#course-operators)

(design-tech-stack-lib-gauss_flows)=
#### gauss_flows

*released, active* · v0.3 · last commit 2026-12-05 · 17k lines · planned repo: functax · [GitHub](https://github.com/jejjohnson/gauss_flows) · [docs](https://jejjohnson.github.io/gauss_flows)

normalizing flows and Gaussianization: invertible maps, flows, filters and information measures

Packages
: `gauss-flows-maps` `gauss-flows-models`

Imports
: [functax](#design-tech-stack-lib-functax) 0.0.18 [gaussx](#design-tech-stack-lib-gaussx) 0.11

Courses
: [Scientific ML](xref:geoknowledge#course-scientific-ml)

(design-tech-stack-lib-manipy)=
#### manipy

*released, active* · v0.1.1 · last commit 2026-12-05 · 4k lines · planned repo: inferax · [GitHub](https://github.com/jejjohnson/manipy)

manifold alignment, dimensionality reduction and hyperspectral workflows

Packages
: `manipy-jax`

Imports
: [gaussx](#design-tech-stack-lib-gaussx) 0.11 [kernellib](#design-tech-stack-lib-kernellib) 0.0.24

Courses
: [Scientific ML](xref:geoknowledge#course-scientific-ml)

(design-tech-stack-lib-pyrox)=
#### pyrox

*released, active* · v0.3 · last commit 2026-12-05 · 63k lines · planned repo: pyrox · [GitHub](https://github.com/jejjohnson/pyrox) · [docs](https://jejjohnson.github.io/pyrox)

probabilistic models as NumPyro models: GPs, Bayesian networks, latent Gaussian and state-space models, extremes (pyrox-xtreme)

Packages
: `pyrox` `pyrox-gauss` `pyrox-gp` `pyrox-nn` `pyrox-lgm` `pyrox-ssm` `pyrox-xtreme` `pyrox-flows`

Imports
: [argminax](#design-tech-stack-lib-argminax) 0.1.2 [functax](#design-tech-stack-lib-functax) 0.0.18 [gauss_flows](#design-tech-stack-lib-gauss_flows) 0.3 [gaussx](#design-tech-stack-lib-gaussx) 0.11 [geonnax](#design-tech-stack-lib-geonnax) 0.2 [integrix](#design-tech-stack-lib-integrix) 0.0.18 [kernellib](#design-tech-stack-lib-kernellib) 0.0.24 [filterax](#design-tech-stack-lib-filterax) 0.0.10

Courses
: [Scientific ML](xref:geoknowledge#course-scientific-ml) · [Mathematical modelling](xref:geoknowledge#course-modelling)

### GeoNumerics

(design-tech-stack-lib-geophysix)=
#### geophysix

*early (0.0.x)* · v0.0.13 · last commit 2026-12-05 · 3k lines · planned repo: geonumerix · [GitHub](https://github.com/jejjohnson/geophysix)

the physical Earth on any array library: constants, the ellipsoid, rotation, air thermodynamics, sea water, column units

Packages
: `geophysix`

Imports
: [pipekit](#design-tech-stack-lib-pipekit) 0.3

Courses
: [Geospatial foundations](xref:geoknowledge#course-geospatial) · [Maths for Earth Scientists](xref:geoknowledge#course-maths) · [Mathematical modelling](xref:geoknowledge#course-modelling)

(design-tech-stack-lib-gridax)=
#### gridax

*released, active* · v0.4.6 · last commit 2026-12-05 · 27k lines · planned repo: geonumerix · [GitHub](https://github.com/jejjohnson/gridax) · [docs](https://jejjohnson.github.io/gridax)

Arakawa C-grids, land and ocean masks and the finite-volume operators on them (once finitevolX)

Packages
: `gridax`

Imports
: [geophysix](#design-tech-stack-lib-geophysix) 0.0.13 [pipekit](#design-tech-stack-lib-pipekit) 0.3 [gaussx](#design-tech-stack-lib-gaussx) 0.11 [integrix](#design-tech-stack-lib-integrix) 0.0.18 [spectraldiffx](#design-tech-stack-lib-spectraldiffx) 0.1.3

Courses
: [Numerical methods](xref:geoknowledge#course-numerical-methods) · [Operators](xref:geoknowledge#course-operators) · [Geospatial foundations](xref:geoknowledge#course-geospatial) · [Data structures](xref:geoknowledge#course-data-structures)

(design-tech-stack-lib-spectraldiffx)=
#### spectraldiffx

*released, active* · v0.1.3 · last commit 2026-12-05 · 13k lines · planned repo: geonumerix · [GitHub](https://github.com/jejjohnson/spectraldiffx) · [docs](https://jejjohnson.github.io/spectraldiffx)

pseudospectral differentiation, filtering and PDE solvers: Fourier, Chebyshev, spherical harmonics

Packages
: `spectraldiffx`

Imports
: [functax](#design-tech-stack-lib-functax) 0.0.18 [gaussx](#design-tech-stack-lib-gaussx) 0.11

Courses
: [Numerical methods](xref:geoknowledge#course-numerical-methods) · [Operators](xref:geoknowledge#course-operators)

(design-tech-stack-lib-diagnostix)=
#### diagnostix

*early (0.0.x)* · v0.0.13 · last commit 2026-12-05 · 12k lines · planned repo: geonumerix · [GitHub](https://github.com/jejjohnson/diagnostix)

diagnostics of fields on any array library: kinematics, columns, budgets, climatologies, spectra, EOFs, skill scores

Packages
: `diagnostix`

Imports
: [functax](#design-tech-stack-lib-functax) 0.0.18 [geophysix](#design-tech-stack-lib-geophysix) 0.0.13 [gridax](#design-tech-stack-lib-gridax) 0.4.6 [pipekit](#design-tech-stack-lib-pipekit) 0.3

Courses
: [Algorithms](xref:geoknowledge#course-algorithms) · [Scientific ML](xref:geoknowledge#course-scientific-ml) · [Visualisation & Communication](xref:geoknowledge#course-visualisation)

(design-tech-stack-lib-radiomax)=
#### radiomax

*early (0.0.x)* · v0.0.17 · last commit 2026-12-05 · 6k lines · planned repo: geonumerix · [GitHub](https://github.com/jejjohnson/radiomax)

observation geometry and radiometry: angles, counts to reflectance, Planck, air-mass factors, empirical retrievals

Packages
: `radiomax`

Imports
: [geophysix](#design-tech-stack-lib-geophysix) 0.0.13 [pipekit](#design-tech-stack-lib-pipekit) 0.3

Courses
: [Geospatial foundations](xref:geoknowledge#course-geospatial) · [Operators](xref:geoknowledge#course-operators)

(design-tech-stack-lib-tracerax)=
#### tracerax

*released, active* · v0.2.1 · last commit 2026-11-28 · 6k lines · planned repo: geonumerix · [GitHub](https://github.com/jejjohnson/tracerax)

Lagrangian particles: advection, dispersion, binning, footprints, residence and connectivity

Packages
: `tracerax`

Imports
: [functax](#design-tech-stack-lib-functax) 0.0.18 [geophysix](#design-tech-stack-lib-geophysix) 0.0.13 [integrix](#design-tech-stack-lib-integrix) 0.0.18 [pipekit](#design-tech-stack-lib-pipekit) 0.3

Courses
: [Numerical methods](xref:geoknowledge#course-numerical-methods) · [Algorithms](xref:geoknowledge#course-algorithms)

(design-tech-stack-lib-meshax)=
#### meshax

*released, active* · v0.1.0 · last commit 2026-12-22 · 4k lines · planned repo: geonumerix · [GitHub](https://github.com/jejjohnson/meshax) · [docs](https://jejjohnson.github.io/meshax)

triangle meshes of a sea or a sphere and conservative finite-volume operators on them, the mesh twin of gridax

Packages
: `meshax`

Imports
: [functax](#design-tech-stack-lib-functax) [gaussx](#design-tech-stack-lib-gaussx) [geophysix](#design-tech-stack-lib-geophysix) [pipekit](#design-tech-stack-lib-pipekit)

Courses
: [Numerical methods](xref:geoknowledge#course-numerical-methods)

### GeoStack

(design-tech-stack-lib-geotoolz)=
#### geotoolz

*released, active* · v0.14 · last commit 2026-12-05 · 150k lines · planned repo: geotoolz · [GitHub](https://github.com/jejjohnson/geotoolz) · [docs](https://jejjohnson.github.io/geotoolz)

carriers and real data on two lanes: geoarray and geoops on arrays, xrops on xarray; the catalog, patcher and cloud I/O; readers for GOES, Himawari and Carbon Mapper data, and for the CMEMS, CDS and AEMET portals

Packages
: `geotoolz` `geotoolz-array` `geotoolz-ops` `geotoolz-catalog` `geotoolz-patcher` `geotoolz-cloud` `geotoolz-products` `xrtoolz` `xrtoolz-ops` `xrtoolz-products`

Imports
: [diagnostix](#design-tech-stack-lib-diagnostix) 0.0.13 [functax](#design-tech-stack-lib-functax) 0.0.18 [geophysix](#design-tech-stack-lib-geophysix) 0.0.13 [gridax](#design-tech-stack-lib-gridax) 0.4.6 [pipekit](#design-tech-stack-lib-pipekit) 0.3 [radiomax](#design-tech-stack-lib-radiomax) 0.0.17 [pyrox](#design-tech-stack-lib-pyrox) 0.3

Courses
: [Geospatial foundations](xref:geoknowledge#course-geospatial) · [Data structures](xref:geoknowledge#course-data-structures) · [Algorithms](xref:geoknowledge#course-algorithms) · [Databases](xref:geoknowledge#course-databases) · [Orchestration](xref:geoknowledge#course-orchestration) · [Visualisation & Communication](xref:geoknowledge#course-visualisation)

### GeoModels

(design-tech-stack-lib-plumax)=
#### plumax

*released, active* · v0.7.1 · last commit 2026-12-05 · 38k lines · planned repo: geomodels · [GitHub](https://github.com/jejjohnson/plumax)

where the plume is, how much comes out, where from, how often: Gaussian plume and puff, Lagrangian, LES finite volumes, matched filter, vetting, priors

Packages
: `plumax`

Imports
: [diagnostix](#design-tech-stack-lib-diagnostix) 0.0.13 [functax](#design-tech-stack-lib-functax) 0.0.18 [gaussx](#design-tech-stack-lib-gaussx) 0.11 [geophysix](#design-tech-stack-lib-geophysix) 0.0.13 [gridax](#design-tech-stack-lib-gridax) 0.4.6 [integrix](#design-tech-stack-lib-integrix) 0.0.18 [kernellib](#design-tech-stack-lib-kernellib) 0.0.24 [pipekit](#design-tech-stack-lib-pipekit) 0.3 [radtrax](#design-tech-stack-lib-radtrax) 0.2.3 [tracerax](#design-tech-stack-lib-tracerax) 0.2.1 [argminax](#design-tech-stack-lib-argminax) 0.1.2 [geotoolz](#design-tech-stack-lib-geotoolz) 0.14 [pyrox](#design-tech-stack-lib-pyrox) 0.3 [vardax](#design-tech-stack-lib-vardax) 0.5.1

Courses
: [Mathematical modelling](xref:geoknowledge#course-modelling) · [Operators](xref:geoknowledge#course-operators) · [Scientific ML](xref:geoknowledge#course-scientific-ml)

(design-tech-stack-lib-radtrax)=
#### radtrax

*released, active* · v0.2.3 · last commit 2026-12-05 · 18k lines · planned repo: geomodels · [GitHub](https://github.com/jejjohnson/radtrax) · [docs](https://jejjohnson.github.io/radtrax)

differentiable radiative transfer for methane and multi-gas remote sensing: forward model, instrument, retrieval

Packages
: `radtrax`

Imports
: [argminax](#design-tech-stack-lib-argminax) 0.1.2 [functax](#design-tech-stack-lib-functax) 0.0.18 [gaussx](#design-tech-stack-lib-gaussx) 0.11 [geophysix](#design-tech-stack-lib-geophysix) 0.0.13 [radiomax](#design-tech-stack-lib-radiomax) 0.0.17 [geotoolz](#design-tech-stack-lib-geotoolz) 0.14 [pipekit](#design-tech-stack-lib-pipekit) 0.3

Courses
: [Operators](xref:geoknowledge#course-operators) · [Mathematical modelling](xref:geoknowledge#course-modelling) · [Maths for Earth Scientists](xref:geoknowledge#course-maths)

(design-tech-stack-lib-sesmax)=
#### sesmax

*released, active* · v0.3.1 (core) · last commit 2026-12-05 · 40k lines · planned repo: geomodels · [GitHub](https://github.com/jejjohnson/sesmax) · [docs](https://jejjohnson.github.io/sesmax)

simple Earth-system models as cheap, differentiable priors for short-window data assimilation: QG and shallow water, forcing, scenarios (replaces somax)

Packages
: `sesmax` `sesmax-core` `sesmax-ocean` `sesmax-param` `sesmax-experiment` `sesmax-testing`

Imports
: [argminax](#design-tech-stack-lib-argminax) 0.1.2 [diagnostix](#design-tech-stack-lib-diagnostix) 0.0.13 [functax](#design-tech-stack-lib-functax) 0.0.18 [gauss_flows](#design-tech-stack-lib-gauss_flows) 0.3 [gaussx](#design-tech-stack-lib-gaussx) 0.11 [geophysix](#design-tech-stack-lib-geophysix) 0.0.13 [gridax](#design-tech-stack-lib-gridax) 0.4.6 [integrix](#design-tech-stack-lib-integrix) 0.0.18 [pipekit](#design-tech-stack-lib-pipekit) 0.3 [spectraldiffx](#design-tech-stack-lib-spectraldiffx) 0.1.3 [filterax](#design-tech-stack-lib-filterax) 0.0.10 [vardax](#design-tech-stack-lib-vardax) 0.5.1

Courses
: [Numerical methods](xref:geoknowledge#course-numerical-methods) · [Mathematical modelling](xref:geoknowledge#course-modelling) · [Scientific ML](xref:geoknowledge#course-scientific-ml)

### GeoBench and GeoApps

(design-tech-stack-lib-geobench)=
#### GeoBench

*planned, no code* · planned repo: geobench

the benchmark: cards per application, primitives × activities, twin ladder; preliminary code lives in pipekit

Packages
: `geobench-core` `geobench-experiment` `geobench-data` `geobench-suites`

Imports
: nothing else in the stack

Courses
: [Scientific ML](xref:geoknowledge#course-scientific-ml) · [Mathematical modelling](xref:geoknowledge#course-modelling)

(design-tech-stack-lib-geoapps)=
#### geoapps

*behind the decisions* · v0.0.1 · last commit 2026-10-08 · 6k lines · planned repo: geoapps · [GitHub](https://github.com/jejjohnson/geoapps)

a platform for events remote sensing sees intermittently: bring your own data, Postgres, jobs to local or cloud compute

Packages
: `geoapps-core` `geoapps-db` `geoapps-api` `geoapps-workers`

Imports
: nothing else in the stack

Courses
: [Geo-Apps & Serving](xref:geoknowledge#course-geo-apps) · [Databases](xref:geoknowledge#course-databases) · [Visualisation & Communication](xref:geoknowledge#course-visualisation)

(design-tech-stack-courses)=
## Courses and the stack

Where each course meets real code. A course does not depend on a library; these are the libraries whose code a student would read or call while doing the course.

:::{table} Courses and the stack.
:label: tbl-design-tech-stack-courses
| Course | Libraries | Note |
| --- | --- | --- |
| [Maths for Earth Scientists](xref:geoknowledge#course-maths) | [functax](#design-tech-stack-lib-functax) 0.0.18, [integrix](#design-tech-stack-lib-integrix) 0.0.18, [geophysix](#design-tech-stack-lib-geophysix) 0.0.13, [radtrax](#design-tech-stack-lib-radtrax) 0.2.3 | no library of its own: the maths course reaches the stack through functax, integrix and the models. |
| [Geospatial foundations](xref:geoknowledge#course-geospatial) | [geophysix](#design-tech-stack-lib-geophysix) 0.0.13, [gridax](#design-tech-stack-lib-gridax) 0.4.6, [radiomax](#design-tech-stack-lib-radiomax) 0.0.17, [geotoolz](#design-tech-stack-lib-geotoolz) 0.14 |  |
| [Operators](xref:geoknowledge#course-operators) | [gaussx](#design-tech-stack-lib-gaussx) 0.11, [functax](#design-tech-stack-lib-functax) 0.0.18, [integrix](#design-tech-stack-lib-integrix) 0.0.18, [kernellib](#design-tech-stack-lib-kernellib) 0.0.24, [geonnax](#design-tech-stack-lib-geonnax) 0.2, [vardax](#design-tech-stack-lib-vardax) 0.5.1, [gridax](#design-tech-stack-lib-gridax) 0.4.6, [spectraldiffx](#design-tech-stack-lib-spectraldiffx) 0.1.3, [radiomax](#design-tech-stack-lib-radiomax) 0.0.17, [plumax](#design-tech-stack-lib-plumax) 0.7.1, [radtrax](#design-tech-stack-lib-radtrax) 0.2.3 |  |
| [Numerical methods](xref:geoknowledge#course-numerical-methods) | [gaussx](#design-tech-stack-lib-gaussx) 0.11, [functax](#design-tech-stack-lib-functax) 0.0.18, [integrix](#design-tech-stack-lib-integrix) 0.0.18, [argminax](#design-tech-stack-lib-argminax) 0.1.2, [filterax](#design-tech-stack-lib-filterax) 0.0.10, [vardax](#design-tech-stack-lib-vardax) 0.5.1, [gridax](#design-tech-stack-lib-gridax) 0.4.6, [spectraldiffx](#design-tech-stack-lib-spectraldiffx) 0.1.3, [tracerax](#design-tech-stack-lib-tracerax) 0.2.1, [meshax](#design-tech-stack-lib-meshax) 0.1, [sesmax](#design-tech-stack-lib-sesmax) 0.3.1 (core) |  |
| [Mathematical modelling](xref:geoknowledge#course-modelling) | [argminax](#design-tech-stack-lib-argminax) 0.1.2, [pyrox](#design-tech-stack-lib-pyrox) 0.3, [geophysix](#design-tech-stack-lib-geophysix) 0.0.13, [plumax](#design-tech-stack-lib-plumax) 0.7.1, [radtrax](#design-tech-stack-lib-radtrax) 0.2.3, [sesmax](#design-tech-stack-lib-sesmax) 0.3.1 (core), [GeoBench](#design-tech-stack-lib-geobench) |  |
| [Scientific ML](xref:geoknowledge#course-scientific-ml) | [gaussx](#design-tech-stack-lib-gaussx) 0.11, [functax](#design-tech-stack-lib-functax) 0.0.18, [kernellib](#design-tech-stack-lib-kernellib) 0.0.24, [geonnax](#design-tech-stack-lib-geonnax) 0.2, [pipekit](#design-tech-stack-lib-pipekit) 0.3, [argminax](#design-tech-stack-lib-argminax) 0.1.2, [filterax](#design-tech-stack-lib-filterax) 0.0.10, [vardax](#design-tech-stack-lib-vardax) 0.5.1, [gauss_flows](#design-tech-stack-lib-gauss_flows) 0.3, [manipy](#design-tech-stack-lib-manipy) 0.1.1, [pyrox](#design-tech-stack-lib-pyrox) 0.3, [diagnostix](#design-tech-stack-lib-diagnostix) 0.0.13, [plumax](#design-tech-stack-lib-plumax) 0.7.1, [sesmax](#design-tech-stack-lib-sesmax) 0.3.1 (core), [GeoBench](#design-tech-stack-lib-geobench) |  |
| [Data structures](xref:geoknowledge#course-data-structures) | [pipekit](#design-tech-stack-lib-pipekit) 0.3, [gridax](#design-tech-stack-lib-gridax) 0.4.6, [geotoolz](#design-tech-stack-lib-geotoolz) 0.14 |  |
| [Algorithms](xref:geoknowledge#course-algorithms) | [gaussx](#design-tech-stack-lib-gaussx) 0.11, [diagnostix](#design-tech-stack-lib-diagnostix) 0.0.13, [tracerax](#design-tech-stack-lib-tracerax) 0.2.1, [geotoolz](#design-tech-stack-lib-geotoolz) 0.14 |  |
| [Databases](xref:geoknowledge#course-databases) | [geotoolz](#design-tech-stack-lib-geotoolz) 0.14, [geoapps](#design-tech-stack-lib-geoapps) 0.0.1 | geotoolz-catalog is the working catalog; the product catalog and L2 collections (Icechunk) are design pages, not code. |
| [Orchestration](xref:geoknowledge#course-orchestration) | [pipekit](#design-tech-stack-lib-pipekit) 0.3, [geotoolz](#design-tech-stack-lib-geotoolz) 0.14 |  |
| [Engineering](xref:geoknowledge#course-engineering) | [pipekit](#design-tech-stack-lib-pipekit) 0.3 | every repo is the example: uv workspaces, release-please, the templates. Its running example, fusionops, is not a real repo yet. |
| [Visualisation & Communication](xref:geoknowledge#course-visualisation) | [diagnostix](#design-tech-stack-lib-diagnostix) 0.0.13, [geotoolz](#design-tech-stack-lib-geotoolz) 0.14, [geoapps](#design-tech-stack-lib-geoapps) 0.0.1 | geoops.viz and diagnostix (spectra, skill) are the only plotting code; there is no visualisation library. |
| [Geo-Apps & Serving](xref:geoknowledge#course-geo-apps) | [geoapps](#design-tech-stack-lib-geoapps) 0.0.1 | geoapps has four packages from October; the six apps decided since are not in the code yet. |
:::

(design-tech-stack-campaigns)=
## Campaigns and the stack

Each campaign phase, and the libraries it runs on. The apps of every phase are geoapps.

### [Methane campaign](xref:geoknowledge#campaign-methane)

:::{table} [Methane campaign](xref:geoknowledge#campaign-methane).
:label: tbl-design-tech-stack-campaigns
| Phase | Libraries it runs on |
| --- | --- |
| **0 · Explore** | [geotoolz](#design-tech-stack-lib-geotoolz) 0.14, [radtrax](#design-tech-stack-lib-radtrax) 0.2.3, [radiomax](#design-tech-stack-lib-radiomax) 0.0.17, [plumax](#design-tech-stack-lib-plumax) 0.7.1 |
| **1 · Reference** | [geoapps](#design-tech-stack-lib-geoapps) 0.0.1, [geotoolz](#design-tech-stack-lib-geotoolz) 0.14 |
| **2 · Learn** | [geonnax](#design-tech-stack-lib-geonnax) 0.2, [pipekit](#design-tech-stack-lib-pipekit) 0.3, [plumax](#design-tech-stack-lib-plumax) 0.7.1, [pyrox](#design-tech-stack-lib-pyrox) 0.3 |
| **3 · Monitor** | [radtrax](#design-tech-stack-lib-radtrax) 0.2.3, [plumax](#design-tech-stack-lib-plumax) 0.7.1, [radiomax](#design-tech-stack-lib-radiomax) 0.0.17, [argminax](#design-tech-stack-lib-argminax) 0.1.2, [pipekit](#design-tech-stack-lib-pipekit) 0.3 |
| **4 · Attribute** | [tracerax](#design-tech-stack-lib-tracerax) 0.2.1, [plumax](#design-tech-stack-lib-plumax) 0.7.1, [geoapps](#design-tech-stack-lib-geoapps) 0.0.1 |
| **5 · Analyse** | [pyrox](#design-tech-stack-lib-pyrox) 0.3, [plumax](#design-tech-stack-lib-plumax) 0.7.1, [vardax](#design-tech-stack-lib-vardax) 0.5.1, [diagnostix](#design-tech-stack-lib-diagnostix) 0.0.13 |
:::

Referee: plumax (Gaussian plume and puff, Lagrangian, LES), pyrox-xtreme (simulated point processes). Fusion: functax interpolation plans, radiomax spectral responses.

### [Land extremes campaign](xref:geoknowledge#campaign-land-extremes)

:::{table} [Land extremes campaign](xref:geoknowledge#campaign-land-extremes).
:label: tbl-design-tech-stack-campaigns-2
| Phase | Libraries it runs on |
| --- | --- |
| **0 · Explore** | [geotoolz](#design-tech-stack-lib-geotoolz) 0.14, [diagnostix](#design-tech-stack-lib-diagnostix) 0.0.13 |
| **1 · Reference** | [geoapps](#design-tech-stack-lib-geoapps) 0.0.1, [geotoolz](#design-tech-stack-lib-geotoolz) 0.14 |
| **2 · Learn** | [pyrox](#design-tech-stack-lib-pyrox) 0.3, [argminax](#design-tech-stack-lib-argminax) 0.1.2, [kernellib](#design-tech-stack-lib-kernellib) 0.0.24 |
| **3 · Monitor** | [diagnostix](#design-tech-stack-lib-diagnostix) 0.0.13, [pipekit](#design-tech-stack-lib-pipekit) 0.3 |
| **4 · Attribute** | [pyrox](#design-tech-stack-lib-pyrox) 0.3, [argminax](#design-tech-stack-lib-argminax) 0.1.2 |
| **5 · Analyse** | [pyrox](#design-tech-stack-lib-pyrox) 0.3, [diagnostix](#design-tech-stack-lib-diagnostix) 0.0.13, [geotoolz](#design-tech-stack-lib-geotoolz) 0.14 |
:::

Referee: pyrox-xtreme simulations from known GEVs. Readers: AEMET and CDS in xrtoolz-products.

### [Ocean surface campaign](xref:geoknowledge#campaign-ocean-surface)

:::{table} [Ocean surface campaign](xref:geoknowledge#campaign-ocean-surface).
:label: tbl-design-tech-stack-campaigns-3
| Phase | Libraries it runs on |
| --- | --- |
| **0 · Explore** | [geotoolz](#design-tech-stack-lib-geotoolz) 0.14, [geophysix](#design-tech-stack-lib-geophysix) 0.0.13, [radiomax](#design-tech-stack-lib-radiomax) 0.0.17 |
| **1 · Reference** | [geotoolz](#design-tech-stack-lib-geotoolz) 0.14, [pipekit](#design-tech-stack-lib-pipekit) 0.3 |
| **2 · Learn** | [sesmax](#design-tech-stack-lib-sesmax) 0.3.1 (core), [gridax](#design-tech-stack-lib-gridax) 0.4.6, [spectraldiffx](#design-tech-stack-lib-spectraldiffx) 0.1.3, [vardax](#design-tech-stack-lib-vardax) 0.5.1, [filterax](#design-tech-stack-lib-filterax) 0.0.10, [gaussx](#design-tech-stack-lib-gaussx) 0.11, [kernellib](#design-tech-stack-lib-kernellib) 0.0.24, [geonnax](#design-tech-stack-lib-geonnax) 0.2 |
| **3 · Monitor** | [sesmax](#design-tech-stack-lib-sesmax) 0.3.1 (core), [diagnostix](#design-tech-stack-lib-diagnostix) 0.0.13, [functax](#design-tech-stack-lib-functax) 0.0.18, [pipekit](#design-tech-stack-lib-pipekit) 0.3 |
| **4 · Attribute** | [diagnostix](#design-tech-stack-lib-diagnostix) 0.0.13, [gridax](#design-tech-stack-lib-gridax) 0.4.6, [tracerax](#design-tech-stack-lib-tracerax) 0.2.1 |
| **5 · Analyse** | [vardax](#design-tech-stack-lib-vardax) 0.5.1, [diagnostix](#design-tech-stack-lib-diagnostix) 0.0.13, [pyrox](#design-tech-stack-lib-pyrox) 0.3 |
:::

Referee: sesmax-ocean QG and shallow-water twins. Readers: CMEMS in xrtoolz-products; GOES and Himawari SST in geotoolz-products.

(design-tech-stack-gaps)=
## Loose ends

- Three Core libraries import GeoNumerics today: kernellib and filterax import geophysix, filterax and vardax import diagnostix. Either the layer rule bends, or geophysix and the skill scores move down.
- Nothing is on PyPI: repos pin each other by git tag, and the pins drift (filterax and vardax carry comments working round two tags of one repo). The planned monorepos would remove most of this.
- The repos were decided on 14 December 2026 (gaussx, functax, pipekit, inferax, pyrox, geonumerix, geotoolz, geomodels, geobench) and the layer map shows them; the libraries are all still separate repos today.
- GeoBench has no repo yet; its preliminary code is in pipekit (pipekit-evaluate, pipekit-experiment).
- geoapps was last touched on 8 October: four packages at 0.0.1, before the six apps were decided.
- xrcf is designed but has no code. meshax is not a geostack submodule yet.
- somax and the standalone geocatalog are superseded but neither is archived; geonumerix is an empty template.
- gaussx is four packages and gauss_flows two, each drawn as one node on the layer map.
- There is no visualisation library: plotting lives in geoops.viz and diagnostix.
- The engineering course's running example (fusionops) is not a repo; the closest real code is functax's interpolation plans and radiomax.

(design-tech-stack-retired)=
## Retired and superseded

:::{table} Retired and superseded.
:label: tbl-design-tech-stack-retired
| Repo | What happened | Last commit |
| --- | --- | --- |
| **[somax](https://github.com/jejjohnson/somax)** | superseded by sesmax; still public, not archived | 2026-10-17 |
| **[geocatalog (standalone)](https://github.com/jejjohnson/geocatalog)** | superseded by geotoolz-catalog; still public, not archived | 2026-07-11 |
| **[xrtoolz](https://github.com/jejjohnson/xrtoolz)** | archived: moved into the geotoolz repo |  |
| **[xrreader](https://github.com/jejjohnson/xrreader)** | archived: now xrtoolz-products |  |
| **[geopatcher](https://github.com/jejjohnson/geopatcher)** | archived: now geotoolz-patcher |  |
| **[optax_bayes](https://github.com/jejjohnson/optax_bayes)** | archived: absorbed by argminax |  |
| **[geonumerix](https://github.com/jejjohnson/geonumerix)** | an empty template (initial commit 5 Nov): the GeoNumerics monorepo-to-be? | 2026-11-05 |
:::

(design-tech-stack-related)=
## Related repos

Not libraries of the stack, but where its design, history and teaching live.

**geostack**
: the docs site and design pages (layer map, kinds and roles, lenses, applications), with every library as a submodule under references/ · site

**research_notebook**
: research notes; related material for GeoBench · [site](https://jejjohnson.github.io/research_notebook)

**research_journal_v2**
: the earlier research journal

**lectures**
: lecture notes, slide decks and labs; the first course is on probabilistic methods

**jejagents**
: private: the house-style, code-sketch and report skills

**oceanbench**
: OceanBench, SSH edition: the ocean-mapping benchmark before GeoBench (and its 2025 paper repo)

**2022b_qg_mapping**
: the QG mapping data challenge: the twin behind the ocean campaign's referee

**ml4ssh, nerf4ssh, jaxsw**
: neural fields for SSH interpolation and the first simple ocean models in JAX: ancestors of geonnax and sesmax

**st_evt, dynev4eo**
: spatio-temporal and dynamic extreme values: ancestors of pyrox-xtreme and the land campaign

**xrpatcher**
: the xarray patcher, before geotoolz-patcher

**rbig**
: rotation-based iterative Gaussianization (0.1.16, July): a cousin of gauss_flows outside the layer map

**research_template, pypackage_template**
: the templates every repo starts from

:::{admonition} Sources and status
:class: dropdown
From the artifact "The GeoStack tech stack: what exists, and how it links to the courses", 5 December 2026, converted on 8 December 2026. Read from the main branches of the jejjohnson repositories on 5 December 2026: versions from pyproject files, imports from declared dependencies, dates from the last commit. Course and campaign links are this page's own mapping, not something the repos declare.
Every section, library card and table of the artifact is here, in its order; the section links at its top became this page's contents, and the layer diagram is a live figure.
The versions, dates and line counts are as of that day; [CM-Q2](xref:geoknowledge#cm-open) proposes generating this page from the submodules so they stay current.
Not linked, because their pages are not on this site yet: nothing.
:::
