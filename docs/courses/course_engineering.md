---
title: "Engineering: writing, testing, shipping and keeping scientific code that others depend on"
subtitle: "GeoStack · course 11 of 13 · 5 December 2026"
short_title: "11 · Engineering"
description: "The fifth course, after data structures, algorithms, databases and orchestration. Those four follow the data: how it is held, computed, kept and run. This one follows the code itself: how it is versioned, packaged, tested, typed, documented, released, built into images, deployed and shared. Testing numerical and stochastic code gets more room than in any general course, because that is where scientific code differs. The running example is a sensor-fusion library, `fusionops`: the spectral-response, point-spread and sampling operators that fuse EMIT with Sentinel-2, turned from a notebook into a package others can install, trust and deploy."
label: "course-engineering"
date: "2026-12-05"
keywords: ["software engineering", "packaging", "testing", "role ladder", "notebooks"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The fifth course, after data structures, algorithms, databases and orchestration. Those four follow the data: how it is held, computed, kept and run. This one follows the code itself: how it is versioned, packaged, tested, typed, documented, released, built into images, deployed and shared. Testing numerical and stochastic code gets more room than in any general course, because that is where scientific code differs. The running example is a sensor-fusion library, `fusionops`: the spectral-response, point-spread and sampling operators that fuse EMIT with Sentinel-2, turned from a notebook into a package others can install, trust and deploy.

+++

(course-engineering-running-example)=
## The running example: a sensor-fusion library

EMIT sees 285 bands at 60 m; Sentinel-2 sees two SWIR bands at 20 m. Fusing them gives a 20 m hyperspectral cube, and that needs three operators done right: each sensor's spectral response, its point-spread function, and its sampling, each with an adjoint so a variational fusion can run backwards through them. The operators start as a notebook that works once. This course turns them into fusionops, a library other projects can depend on: tested to the last ulp and adjoint, typed, documented, versioned, released, deployed and maintained in the open.

:::{figure} ../images/course_engineering/scene.svg
:label: fig-course-engineering-scene
:alt: A sensor-fusion library: an EMIT hyperspectral cube at 60 m and Sentinel-2 SWIR at 20 m, the spectral-response, point-spread and sampling operators with adjoints, the fused 20 m hyperspectral cube, and the package with its tests, CI and release
:width: 100%

A sensor-fusion library: an EMIT hyperspectral cube at 60 m and Sentinel-2 SWIR at 20 m, the spectral-response, point-spread and sampling operators with adjoints, the fused 20 m hyperspectral cube, and the package with its tests, CI and release.
The numbered markers are the six {term}`stages <stage>` of the running example, listed below.
:::

:::{table} The six stages of the running example, and the chapters that serve each.
:label: tbl-course-engineering-stages
| Stage | What has to be right | Chapters |
| --- | --- | --- |
| 1 · Sensors | EMIT at 60 m and Sentinel-2 at 20 m over one site | [0](#course-engineering-ch0), [11](#course-engineering-ch11) |
| 2 · Operators | Spectral response, point-spread blur and sampling, with adjoints | [4](#course-engineering-ch4), [5](#course-engineering-ch5), [6](#course-engineering-ch6), [8](#course-engineering-ch8), [9](#course-engineering-ch9) |
| 3 · Fused | A 20 m hyperspectral cube by variational fusion | [0](#course-engineering-ch0), [7](#course-engineering-ch7), [18](#course-engineering-ch18) |
| 4 · Tested | Adjoint, property, numerical and statistical tests | [4](#course-engineering-ch4), [5](#course-engineering-ch5), [6](#course-engineering-ch6), [7](#course-engineering-ch7), [13](#course-engineering-ch13), [15](#course-engineering-ch15) |
| 5 · Packaged | Types, API, docs and versions | [1](#course-engineering-ch1), [2](#course-engineering-ch2), [3](#course-engineering-ch3), [8](#course-engineering-ch8), [9](#course-engineering-ch9), [10](#course-engineering-ch10), [11](#course-engineering-ch11), [12](#course-engineering-ch12), [20](#course-engineering-ch20) |
| 6 · Shipped | CI, releases, containers and the supply chain | [13](#course-engineering-ch13), [14](#course-engineering-ch14), [15](#course-engineering-ch15), [16](#course-engineering-ch16), [17](#course-engineering-ch17), [18](#course-engineering-ch18), [19](#course-engineering-ch19), [20](#course-engineering-ch20), [21](#course-engineering-ch21) |
:::

Running-example data: NASA EMIT L1B and L2A; Sentinel-2 L1C and L2A with published spectral responses; GOES ABI for temporal fusion. GeoBench cards: obs.fusion.spatial, obs.fusion.spectral, obs.fusion.spatiospectral. The methane story that began the set is told at the top of the [methane campaign](#campaign-methane).

(course-engineering-plume-watch)=
:::{note} A second, smaller example: the plume watch
Some chapters carry a dropdown titled "The plume watch": a small team's daily methane watch over the Permian, here asking how its configuration and its data layer are designed as code. The example is introduced in the [databases course](#course-databases-plume-watch).
:::

(course-engineering-contents)=
## Twenty-two chapters and a capstone

Read top to bottom: each chapter builds on the ones above it; choose a row to go to its chapter.

(fig-course-engineering-contents)=
::::{div}
:class: gs-figure

<div class="gs-co-strata" aria-label="Chapters in order">
<a class="gs-co-layer gs-co-pro" href="#course-engineering-ch0"><span class="gs-co-n">0</span><span class="gs-co-lt"><span class="gs-co-lname">Why engineering: from a script to a package others depend on</span><span class="gs-co-lshort">the notebook, the package, the people who depend on it</span></span><span class="gs-co-lneeds">start here</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-engineering-ch1"><span class="gs-co-n">1</span><span class="gs-co-lt"><span class="gs-co-lname">Version control: commits, branches, review and history</span><span class="gs-co-lshort">history as the provenance of code</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-engineering-ch2"><span class="gs-co-n">2</span><span class="gs-co-lt"><span class="gs-co-lname">Project layout and packaging</span><span class="gs-co-lshort">pyproject, src layout, entry points</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-engineering-ch3"><span class="gs-co-n">3</span><span class="gs-co-lt"><span class="gs-co-lname">Environments and dependencies</span><span class="gs-co-lshort">lockfiles, uv and pixi, pinning GDAL and CUDA</span></span><span class="gs-co-lneeds">builds on 2</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-engineering-ch4"><span class="gs-co-n">4</span><span class="gs-co-lt"><span class="gs-co-lname">Testing basics</span><span class="gs-co-lshort">pytest, fixtures, unit and integration tests</span></span><span class="gs-co-lneeds">builds on 2</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-engineering-ch5"><span class="gs-co-n">5</span><span class="gs-co-lt"><span class="gs-co-lname">Testing numerical code</span><span class="gs-co-lshort">tolerances, ulps, float64 references, conservation</span></span><span class="gs-co-lneeds">builds on 4</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-engineering-ch6"><span class="gs-co-n">6</span><span class="gs-co-lt"><span class="gs-co-lname">Property-based and differential tests</span><span class="gs-co-lshort">invariants, two implementations, gradient checks</span></span><span class="gs-co-lneeds">builds on 5</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-engineering-ch7"><span class="gs-co-n">7</span><span class="gs-co-lt"><span class="gs-co-lname">Testing stochastic and learned code</span><span class="gs-co-lshort">seeds, tests on distributions, golden outputs</span></span><span class="gs-co-lneeds">builds on 5</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-engineering-ch8"><span class="gs-co-n">8</span><span class="gs-co-lt"><span class="gs-co-lname">Types and contracts</span><span class="gs-co-lshort">jaxtyping, beartype, ruff, pyright</span></span><span class="gs-co-lneeds">builds on 4</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-engineering-ch9"><span class="gs-co-n">9</span><span class="gs-co-lt"><span class="gs-co-lname">API design and the role ladder</span><span class="gs-co-lshort">seven roles, calls down only, pure functions below the carrier</span></span><span class="gs-co-lneeds">builds on 2, 8</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-engineering-ch10"><span class="gs-co-n">10</span><span class="gs-co-lt"><span class="gs-co-lname">Versioning and change</span><span class="gs-co-lshort">semantic versioning, deprecation, changelogs</span></span><span class="gs-co-lneeds">builds on 1, 9</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-engineering-ch11"><span class="gs-co-n">11</span><span class="gs-co-lt"><span class="gs-co-lname">Errors, logging and configuration</span><span class="gs-co-lshort">exceptions, structured logs, validated configs</span></span><span class="gs-co-lneeds">builds on 9</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-engineering-ch12"><span class="gs-co-n">12</span><span class="gs-co-lt"><span class="gs-co-lname">Documentation</span><span class="gs-co-lshort">docstrings, MyST and mkdocs, notebooks that run in CI</span></span><span class="gs-co-lneeds">builds on 9</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-engineering-ch13"><span class="gs-co-n">13</span><span class="gs-co-lt"><span class="gs-co-lname">Continuous integration</span><span class="gs-co-lshort">test matrices, caching, GPU runners, test tiers</span></span><span class="gs-co-lneeds">builds on 1, 4</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-engineering-ch14"><span class="gs-co-n">14</span><span class="gs-co-lt"><span class="gs-co-lname">Release and publishing</span><span class="gs-co-lshort">wheels, PyPI and conda-forge, tags, release notes</span></span><span class="gs-co-lneeds">builds on 2, 10, 13</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-engineering-ch15"><span class="gs-co-n">15</span><span class="gs-co-lt"><span class="gs-co-lname">Performance in CI</span><span class="gs-co-lshort">benchmarks, so a slowdown fails the build</span></span><span class="gs-co-lneeds">builds on 13</span></a>
<a class="gs-co-layer gs-co-int" href="#course-engineering-ch16"><span class="gs-co-n">16</span><span class="gs-co-lt"><span class="gs-co-lname">Containers</span><span class="gs-co-lshort">images for geospatial stacks, multi-stage builds, reproducible builds</span></span><span class="gs-co-lneeds">builds on 3</span></a>
<a class="gs-co-layer gs-co-int" href="#course-engineering-ch17"><span class="gs-co-n">17</span><span class="gs-co-lt"><span class="gs-co-lname">Infrastructure as code</span><span class="gs-co-lshort">Terraform or Bicep, dev, staging and production, secrets</span></span><span class="gs-co-lneeds">builds on 16</span></a>
<a class="gs-co-layer gs-co-int" href="#course-engineering-ch18"><span class="gs-co-n">18</span><span class="gs-co-lt"><span class="gs-co-lname">Continuous deployment</span><span class="gs-co-lshort">promoting a detector version, canary releases, rollback</span></span><span class="gs-co-lneeds">builds on 14, 16, 17</span></a>
<a class="gs-co-layer gs-co-int" href="#course-engineering-ch19"><span class="gs-co-n">19</span><span class="gs-co-lt"><span class="gs-co-lname">Security and the supply chain</span><span class="gs-co-lshort">pinning, SBOMs, secret scanning, least privilege</span></span><span class="gs-co-lneeds">builds on 3, 16</span></a>
<a class="gs-co-layer gs-co-par" href="#course-engineering-ch20"><span class="gs-co-n">20</span><span class="gs-co-lt"><span class="gs-co-lname">Many packages</span><span class="gs-co-lshort">monorepo or many repos, CI across repos, compatibility matrices</span></span><span class="gs-co-lneeds">builds on 10, 13</span></a>
<a class="gs-co-layer gs-co-par" href="#course-engineering-ch21"><span class="gs-co-n">21</span><span class="gs-co-lt"><span class="gs-co-lname">Open source</span><span class="gs-co-lshort">licences, contribution guides, triage, governance</span></span><span class="gs-co-lneeds">builds on 1, 12</span></a>
<a class="gs-co-layer gs-co-cap" href="#course-engineering-capstone"><span class="gs-co-n">C</span><span class="gs-co-lt"><span class="gs-co-lname">fusionops 1.0</span><span class="gs-co-lshort">The capstone</span></span><span class="gs-co-lneeds">builds on every chapter</span></a>
</div>

<div class="gs-legend" aria-label="Parts">
<div><span class="gs-chip gs-co-pro"></span><span class="gs-who">Part I · Foundations</span></div>
<div><span class="gs-chip gs-co-dif"></span><span class="gs-who">Part II · Correctness</span></div>
<div><span class="gs-chip gs-co-cov"></span><span class="gs-who">Part III · Design</span></div>
<div><span class="gs-chip gs-co-lin"></span><span class="gs-who">Part IV · Automation</span></div>
<div><span class="gs-chip gs-co-int"></span><span class="gs-who">Part V · Deployment</span></div>
<div><span class="gs-chip gs-co-par"></span><span class="gs-who">Part VI · Many people, many packages</span></div>
<div><span class="gs-chip gs-co-cap"></span><span class="gs-who">Capstone</span></div>
</div>

:::{div}
:class: gs-figcap
The chapters and the capstone in reading order, coloured by part; the right-hand column names the chapters each one builds on.
:::
::::

(course-engineering-chain)=
## The chain

(fig-course-engineering-chain)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-flow gs-co-chain

:::{div}
:class: gs-step gs-co-step gs-co-pro
{span .gs-name}`A notebook that works once` {span .gs-lvl}`ch. 0` {span .gs-q}`fuse(emit, s2)`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-pro
{span .gs-name}`History and a package` {span .gs-lvl}`ch. 1–3` {span .gs-q}`git, src layout, lockfile`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`Operators tested` {span .gs-lvl}`ch. 4–7` {span .gs-q}`sums to one; adjoints; properties`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`Typed, laddered, documented` {span .gs-lvl}`ch. 8, 9, 12` {span .gs-q}`dims in signatures; one role per name`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-int
{span .gs-name}`Change without breaking` {span .gs-lvl}`ch. 10, 11` {span .gs-q}`semver, deprecation, errors`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-int
{span .gs-name}`Automated` {span .gs-lvl}`ch. 13, 15` {span .gs-q}`CI matrix, benchmarks`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-par
{span .gs-name}`Released and deployed` {span .gs-lvl}`ch. 14, 16–18` {span .gs-q}`wheels, containers, infrastructure, canaries`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-par
{span .gs-name}`Trusted and shared` {span .gs-lvl}`ch. 19–21` {span .gs-q}`SBOM, signatures, many packages, open source`
:::

<div class="gs-arrow"></div>
<div class="gs-co-handover">and once it is built and deployed</div>
<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-comp gs-step-dashed
{span .gs-name}`Then run and served` {span .gs-lvl}`orchestration, visualisation` {span .gs-q}`fusion jobs in pipelines; products in viewers`
:::
::::

:::{div}
:class: gs-figcap
Each box is one step in turning the fusion notebook into a library others depend on, coloured by its part and labelled with the chapter that teaches it.
The dashed box is where this course hands over.
:::
:::::

(course-engineering-how-to-read)=
## How to read a chapter

The chain above is the Permian detector on its way from a notebook to a deployed, open package. Each box names the chapter that teaches the step.

Every chapter below has the same parts.

Heading line
: Whether the chapter is **core** or *elective*, its one-line gist, and the {term}`stages <stage>` of the running example it serves.

Lead
: One plain paragraph on what the chapter is for.

Builds on
: The chapters to read first.

Concepts, trade-offs, geoscience, ML
: What the chapter teaches, what each choice costs, and where it is used on real data and in machine learning.

Toolbox, GeoStack, the other courses and scale
: Folded: the libraries to use, where the topic stands in GeoStack today, the chapters of the other courses it touches, and how it changes at scale.

Pitfall
: What goes wrong on real data.

Build and sketch
: The {term}`build step` that adds the chapter's piece to the running example, and its {term}`sketch` in code, folded until you open it: a sentence defining the symbols, then a shapes header and, above each line, its equation in Unicode with its units in brackets, then its shape.
This is where the maths lives.

**core** chapters form the course for anyone whose code others run; the rest are electives.

Every card says where its topic stands in GeoStack today, and links the chapters of the other four courses it touches.

(course-engineering-ladder)=
## The role ladder

From the GeoStack [role-ladder page](#bg-role-ladder), taught in chapter 9. Every public name has one rung, and calls go only down; rungs ⓪–④ take arrays, so they trace under jit. Setup builds model state once, outside jit; orchestration runs recipes and never changes what they compute.

| Rung | What it is | Permian example | GeoStack example |
| --- | --- | --- | --- |
| **⓪ Structure** | a thing the others act on | radiance cube; event catalogue; $\Sigma_y$ | GeoArray, gaussx Kronecker |
| **① Primitive** | one call, no state | target_signature | gaussx solve, logdet |
| **② Strategy** | settings for how, no data | LedoitWolf, LognormalMark | CGSolver, NystromPreconditioner |
| **③ Model** | meaning plus fitted state, built by setup | Background ($\mu_y$, $\Sigma_y$) | MultivariateNormal, LGSSM |
| **④ Algorithm** | a method over models; arrays in, arrays out | matched_filter, fit_poisson_rate | kalman_filter, etkf_transform |
| **⑤ Step** | one transformation of a carrier, with its config | MethaneRetrieval, Persistency | geoops MatchedFilter, Reproject |
| **⑥ Recipe** | ordered steps for one job | plume_recipe, persistency_recipe | pipekit Sequential, Graph; DACycle |

(course-engineering-toolbox)=
## The reference toolbox

The tools the sketches use. Each has alternatives, named in the cards.

:::{table} The reference toolbox.
:label: tbl-course-engineering-toolbox
| Tool | Role | Use |
| --- | --- | --- |
| **git and GitHub** | History and review | Branches, pull requests, Actions. |
| **uv and pixi** | Environments | Python packages with uv; GDAL, PROJ and CUDA from conda-forge with pixi. |
| **pytest and Hypothesis** | Tests | Fixtures, markers, property-based tests. |
| **jaxtyping, beartype, ruff, pyright** | Contracts and static checks | Shapes at run time, types and lint statically. |
| **mkdocs and MyST** | Documentation | Sites from docstrings; executed notebooks. |
| **Docker** | Images | Multi-stage builds on GDAL and CUDA bases. |
| **Terraform or Bicep** | Infrastructure | Storage, compute and identities as code. |
| **syft, grype, Renovate** | Supply chain | SBOMs, scanning, dependency updates. |
:::

(course-engineering-steps)=
## Where GeoStack meets this course

GeoStack is a stack of packages, so it is this course's own case study: every library, the docs site and the CI in each repository.

:::{table} Where GeoStack meets this course.
:label: tbl-course-engineering-steps
| Part of the stack | What | Chapters | What this course adds |
| --- | --- | --- | --- |
| Libraries | **geotoolz, xrtoolz, plumax, gaussx, pipekit…** | [2](#course-engineering-ch2), [9](#course-engineering-ch9), [10](#course-engineering-ch10), [14](#course-engineering-ch14), [20](#course-engineering-ch20) | Packaging, interfaces, versions and releases for each library. |
| Docs | **The GeoStack docs site and design pages** | [12](#course-engineering-ch12) | Documentation built and checked in CI. |
| CI | **GitHub Actions in each repository** | [13](#course-engineering-ch13), [15](#course-engineering-ch15) | Tiers, matrices, GPU runners and benchmarks. |
| Deployment | **Applications built on the stack** | [16](#course-engineering-ch16), [19](#course-engineering-ch19) | Images, infrastructure, promotion and supply chain: not yet in the docs. |
:::

(course-engineering-trad)=
## From a traditional course to our chapters

Where each topic of a standard software-engineering or DevOps course lands here, with a free resource to read alongside. The last row lists the chapters a general course does not cover.

:::{table} From a traditional course to our chapters.
:label: tbl-course-engineering-trad
| Traditional topic | Here | Free resource |
| --- | --- | --- |
| Version control | [1](#course-engineering-ch1) | [Chacon and Straub, Pro Git](https://git-scm.com/book/en/v2) |
| Packaging and environments | [2](#course-engineering-ch2), [3](#course-engineering-ch3) | [Python Packaging User Guide](https://packaging.python.org/) |
| Testing and specifications | [4](#course-engineering-ch4), [8](#course-engineering-ch8) | [MIT 6.031 Software Construction](https://web.mit.edu/6.031/www/sp22/) |
| Property-based testing | [6](#course-engineering-ch6) | [Hypothesis documentation](https://hypothesis.readthedocs.io/) |
| Floating point in tests | [5](#course-engineering-ch5) | [Goldberg, What every computer scientist should know about floating-point arithmetic](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html) |
| API design and change | [9](#course-engineering-ch9), [10](#course-engineering-ch10) | [Semantic Versioning 2.0.0](https://semver.org/) |
| Documentation | [12](#course-engineering-ch12) | [Diátaxis, a framework for documentation](https://diataxis.fr/) |
| Continuous integration and release | [13](#course-engineering-ch13), [14](#course-engineering-ch14) | [GitHub Actions documentation](https://docs.github.com/en/actions) |
| Containers | [16](#course-engineering-ch16) | [Docker documentation: build best practices](https://docs.docker.com/build/building/best-practices/) |
| Infrastructure as code | [17](#course-engineering-ch17) | [Terraform tutorials](https://developer.hashicorp.com/terraform/tutorials) |
| Deployment and reliability | [18](#course-engineering-ch18) | [Google, Site Reliability Engineering](https://sre.google/sre-book/table-of-contents/) |
| Supply-chain security | [19](#course-engineering-ch19) | [SLSA supply-chain framework](https://slsa.dev/) |
| Reproducible research | [0](#course-engineering-ch0), [3](#course-engineering-ch3) | [The Turing Way](https://book.the-turing-way.org/) |
| Open source | [21](#course-engineering-ch21) | [Fogel, Producing Open Source Software](https://producingoss.com/) |
| Testing stochastic code, performance in CI, many packages | [7](#course-engineering-ch7), [15](#course-engineering-ch15), [20](#course-engineering-ch20) |  |
:::

(course-engineering-code-conventions)=
## Code conventions

Each card's sketch is its build step on fusionops: a paragraph defining every symbol, a shapes header, then above each line the equation or rule it applies, with units in brackets where there are units, as in `# ⟨𝒮ℬx, y⟩ = ⟨x, ℬᵀ𝒮ᵀy⟩ [–]`, and the shape it produces. Configuration that is not Python (TOML, YAML, Dockerfiles, Terraform, shell) sits in strings or in comments. Library calls use the public APIs of the packages imported below, unchecked against any version; helpers the sketches name but do not define are left for the student to write. Nothing has been run. `[–]` marks a dimensionless quantity.

```{code-block} python
:caption: The imports every sketch assumes.
import hashlib
import importlib.metadata
import math
import subprocess
import tomllib
import warnings
from pathlib import Path
from typing import Literal

import einx
import equinox as eqx
import jax
import lineax as lx
import numpy as np
import pandas as pd
import pytest
from beartype import beartype
from hypothesis import given, strategies as st
from jax.test_util import check_grads
from jaxtyping import Array, Float, TypeCheckError, jaxtyped
from pydantic import BaseModel, PositiveFloat, confloat
```

(course-engineering-part-1)=
## Part I · Foundations

From a notebook to a package with a history and an environment that anyone can rebuild.

(course-engineering-ch0)=
### 0 · Why engineering: from a script to a package others depend on

**Core** · the notebook, the package, the people who depend on it · stages 1 · Sensors, 3 · Fused

A recipe scribbled on a napkin works for the cook who wrote it. A cookbook has to work for strangers, in other kitchens, years later. Engineering turns the napkin into the cookbook.

Builds on
: nothing: start here

Concepts
: scripts, notebooks, modules and packages; who depends on the code; the cost of a rerun by someone else; the ladder from a notebook to a library to a service; what this course owns (the code) and what the other four own (data held, computed, kept and run).

Trade-offs
: Every practice here costs time now to save time later; adopt each when a second person, a second machine or a second year makes its absence hurt.

Geoscience
: A notebook fuses one EMIT scene with Sentinel-2 over one site and works once. Methane retrieval at 20 m, SST fusion and GeoBench's fusion cards all want it; that is when it must become a package.

ML
: A training notebook and a training package differ in exactly the same way.

:::{dropdown} Toolbox, GeoStack, the other courses and scale
Toolbox
: Python packages, git, pytest, uv or pixi.

In GeoStack
: Every GeoStack library is already a package; this course explains why, and what each one should have.

Data structures
: [0 · Geoscience data](#course-data-structures-ch0)

Algorithms
: [0 · Cost models](#course-algorithms-ch0)

Databases
: [0 · Why databases](#course-databases-ch0)

Orchestration
: [0 · Why orchestration](#course-orchestration-ch0)

At scale
: One author, one team, one community: each step up needs more of this course.
:::

:::{caution} Pitfall
Notebooks with hidden state that only run top to bottom on one machine; rates nobody can trace to code.
:::

::::{exercise} Build
:label: course-engineering-build-0
:nonumber:
List what the fusion notebook would need to be used by three other projects.
::::

::::{solution} course-engineering-build-0
:class: dropdown
The notebook's core: fusing an EMIT hyperspectral cube with Sentinel-2's sharper SWIR bands. $\mathcal{S}$ samples, $\mathcal{B}$ blurs by the point-spread function, $\mathcal{C}$ applies the spectral response, $R$ is a regulariser with weight $\lambda$.

```python
# Shapes: EMIT cube (N_e = 285, H, W) at 60 m; Sentinel-2 SWIR (2, 3H, 3W) at 20 m

# the notebook's one function: fuse hyperspectral with sharper multispectral
# x̂ = argmin ‖y_e − 𝒮 ℬ x‖² + ‖y_s − 𝒞 x‖² + λ R(x)   [µW cm⁻² sr⁻¹ nm⁻¹]
fused = fuse(emit_cube, s2_swir, psf=emit_psf, srf=s2_srf, factor=3)

# who depends on it once it works: count them   [–]
dependants = ["methane retrieval at 20 m", "SST fusion", "GeoBench obs.fusion.*"]
```
::::

(course-engineering-ch1)=
### 1 · Version control: commits, branches, review and history

**Core** · history as the provenance of code · stages 5 · Packaged

A lab notebook records every change with a date and a reason, and never tears out a page. Version control is that notebook for code.

Builds on
: [0 · Why engineering: from a script to a package others depend on](#course-engineering-ch0)

Concepts
: commits as content-addressed snapshots; branches and merges; pull requests and code review; rebasing versus merging; tags; bisect to find the commit that changed a result; what not to commit (data, secrets, notebooks with outputs).

Trade-offs
: Small commits are easy to review and revert but clutter history; squash on merge keeps main readable at the cost of detail.

Geoscience
: A fix to the PSF's normalisation on a branch, reviewed in a pull request; git bisect finds the commit that broke the adjoint test.

ML
: Model code, configs and evaluation scripts are versioned the same way; the weights are data and live elsewhere.

:::{dropdown} Toolbox, GeoStack, the other courses and scale
Toolbox
: git, GitHub pull requests, pre-commit.

In GeoStack
: Each GeoStack package lives in its own repository on GitHub.

Data structures
: [12 · Hash tables](#course-data-structures-ch12)

Algorithms
: [3 · Strings and hashing](#course-algorithms-ch3)

Databases
: [18 · Versioning](#course-databases-ch18)

Orchestration
: [16 · Reproducibility](#course-orchestration-ch16)

At scale
: History grows linearly; bisect stays logarithmic.
:::

:::{caution} Pitfall
Committing data, secrets or notebook outputs; one giant commit per week; force-pushing shared branches.
:::

::::{exercise} Build
:label: course-engineering-build-1
:nonumber:
Fix the PSF normalisation on a branch through a pull request, and bisect a broken adjoint test.
::::

::::{solution} course-engineering-build-1
:class: dropdown
Version control for one fix.

```python
# Shapes: one repository; one bug in the blur's normalisation

# a branch, a fix, a review: history that explains itself
commands = [
    "git switch -c fix/psf-normalisation",
    "git commit -am 'Normalise PSF kernels to unit sum; adjoint test tolerance 1e-6'",
    "git push -u origin fix/psf-normalisation  # then open a pull request",
]

# find the commit that broke the adjoint test by bisection: O(log N) builds
bisect = ["git bisect start HEAD v0.3.0", "git bisect run pytest tests/test_adjoint.py"]
```
::::

(course-engineering-ch2)=
### 2 · Project layout and packaging

**Core** · pyproject, src layout, entry points · stages 5 · Packaged

A toolbox with labelled drawers is faster than a bag of tools. A package is code with drawers, a label on the box and instructions for installing it.

Builds on
: [0 · Why engineering: from a script to a package others depend on](#course-engineering-ch0)

Concepts
: modules and packages; the src layout; `pyproject.toml` (metadata, dependencies, optional extras, entry points); build backends; editable installs; namespace packages; one package or several.

Trade-offs
: One package is simpler to install; several let users take only what they need, at the cost of versioning them together.

Geoscience
: fusionops in a src layout, with jax, equinox and lineax as dependencies and geo extras for carriers.

ML
: Model definitions, training loops and data loaders as separate modules, so inference does not import training.

:::{dropdown} Toolbox, GeoStack, the other courses and scale
Toolbox
: `pyproject.toml`, hatchling, uv.

In GeoStack
: GeoStack packages follow the src layout with pyproject metadata.

Data structures
: none

Algorithms
: none

Databases
: none

Orchestration
: [11 · Pipelines](#course-orchestration-ch11)

At scale
: One module, one package, a stack of packages.
:::

:::{caution} Pitfall
A flat layout where tests import the folder, not the installed package; heavy imports at package import time.
:::

::::{exercise} Build
:label: course-engineering-build-2
:nonumber:
Package fusionops in a src layout with a pyproject.
::::

::::{solution} course-engineering-build-2
:class: dropdown
The package's metadata and layout.

```python
# Shapes: one package, src layout

pyproject = """
[project]
name = "fusionops"
version = "0.4.0"
requires-python = ">=3.11"
dependencies = ["jax>=0.4.30", "equinox", "lineax", "jaxtyping"]

[project.optional-dependencies]
geo = ["rioxarray", "pyproj"]

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"
"""
layout = ["src/fusionops/operators.py", "src/fusionops/fuse.py", "tests/"]
```
::::

(course-engineering-ch3)=
### 3 · Environments and dependencies

**Core** · lockfiles, uv and pixi, pinning GDAL and CUDA · stages 5 · Packaged

A recipe that says "flour" works until someone uses a different flour. A lockfile names the brand, the batch and the bag.

Builds on
: [2 · Project layout and packaging](#course-engineering-ch2)

Concepts
: version ranges versus pins; resolution and lockfiles; virtual environments; uv for Python packages and pixi or conda for C libraries (GDAL, PROJ, CUDA); platform-specific wheels; reproducing an environment years later.

Trade-offs
: Tight pins reproduce exactly but rot; loose ranges stay current but drift. Lock for applications, range for libraries.

Geoscience
: One lockfile, CPU and CUDA variants, the same import everywhere.

ML
: CUDA, cuDNN and JAX versions must match; a lock records the combination that worked.

:::{dropdown} Toolbox, GeoStack, the other courses and scale
Toolbox
: uv, pixi, conda-forge.

In GeoStack
: GeoStack packages declare ranges; applications built on them should lock.

Data structures
: none

Algorithms
: none

Databases
: none

Orchestration
: [16 · Reproducibility](#course-orchestration-ch16)

At scale
: One laptop, a CI matrix, a fleet of images: the lockfile is what keeps them the same.
:::

:::{caution} Pitfall
Unpinned applications; pip and conda mixed in one environment; a lockfile nobody updates.
:::

::::{exercise} Build
:label: course-engineering-build-3
:nonumber:
Lock CPU and GPU environments and check the import on both.
::::

::::{solution} course-engineering-build-3
:class: dropdown
Reproducible environments for CPU and GPU.

```python
# Shapes: one lockfile per platform

# a reproducible environment: exact versions, CPU and CUDA variants
commands = [
    "uv lock",  # resolve once, pin every hash
    "uv sync --extra geo",  # CPU
    "uv sync --extra geo --extra cuda12",  # GPU: jax[cuda12]
]

# the import works the same everywhere   [–]
check = "python -c 'import fusionops, jax; print(jax.devices())'"
```
::::

(course-engineering-part-2)=
## Part II · Correctness

How to know the code computes what it claims: tests for ordinary code, for floating point, for invariants, for randomness, and for shapes.

(course-engineering-ch4)=
### 4 · Testing basics

**Core** · pytest, fixtures, unit and integration tests · stages 2 · Operators, 4 · Tested

A pilot runs a checklist before every flight, even after a thousand flights. Tests are the checklist the code runs before every change.

Builds on
: [2 · Project layout and packaging](#course-engineering-ch2)

Concepts
: unit, integration and end-to-end tests; pytest, fixtures and parametrisation; small synthetic data with known answers; markers for slow and GPU tests; coverage as a hint, not a goal; tests as executable documentation.

Trade-offs
: Fast unit tests catch most bugs cheaply; integration tests catch the rest slowly. Keep most tests fast and a few realistic.

Geoscience
: First tests: every spectral response sums to one, every PSF integrates to one.

ML
: A one-batch overfit test and a shape test catch most broken models before training starts.

:::{dropdown} Toolbox, GeoStack, the other courses and scale
Toolbox
: pytest, pytest-xdist.

In GeoStack
: GeoStack packages carry pytest suites; their depth varies by package.

Data structures
: none

Algorithms
: none

Databases
: [19 · Data quality](#course-databases-ch19)

Orchestration
: none

At scale
: Hundreds of fast tests run in seconds; keep the slow ones few and tiered.
:::

:::{caution} Pitfall
Tests that need the network or a 2 GB granule; tests that pass because they assert nothing.
:::

::::{exercise} Build
:label: course-engineering-build-4
:nonumber:
Write the first tests for spectral responses and PSFs.
::::

::::{solution} course-engineering-build-4
:class: dropdown
First tests: a spectral response $r_b$ sums to one; a PSF integrates to one.

```python
# Shapes: N_b bands × N_λ fine wavelengths; one PSF kernel k × k

# Σ_λ r_b(λ) = 1 for every band: a response is a weighted mean   [–]
def test_srf_rows_sum_to_one():
    srf = fusionops.spectral_response("sentinel2b", fine_wavelengths)
    np.testing.assert_allclose(srf.sum(axis=1), 1.0, atol=1e-6)


# ∫ PSF = 1: a blur neither adds nor removes radiance   [–]
def test_psf_conserves_radiance():
    kernel = fusionops.gaussian_psf(fwhm_px=1.2, size=9)
    assert abs(kernel.sum() - 1.0) < 1e-6
```
::::

(course-engineering-ch5)=
### 5 · Testing numerical code

**Core** · tolerances, ulps, float64 references, conservation · stages 2 · Operators, 4 · Tested

Two good bathroom scales rarely agree to the gram. Numerical tests ask whether two answers agree as closely as the arithmetic allows, not whether they are identical.

Builds on
: [4 · Testing basics](#course-engineering-ch4)

Concepts
: absolute and relative tolerances; units of least precision; float32 against float64 references; analytic solutions and manufactured solutions; conservation and symmetry checks; tolerances derived from error analysis, not guessed.

Trade-offs
: Tight tolerances catch real bugs and flake on hardware changes; loose ones pass everything. Derive them from the algorithm's error bound.

Geoscience
: The adjoint (dot-product) test for every operator, with a tolerance set by float32; ulp comparisons against float64.

ML
: Gradients, losses and metrics are compared with tolerances too; a GPU kernel may differ from the CPU in the last bits.

:::{dropdown} Toolbox, GeoStack, the other courses and scale
Toolbox
: `numpy.testing`, `pytest.approx`.

In GeoStack
: Numerical tests in GeoStack packages use `numpy.testing`; conservation tests are rarer.

Data structures
: [1 · Memory and layout](#course-data-structures-ch1)

Algorithms
: [1 · Quantities](#course-algorithms-ch1)

Databases
: none

Orchestration
: none

At scale
: Tolerances that hold for $10^3$ values may not for $10^8$: error grows with size.
:::

:::{caution} Pitfall
Exact equality on floats; tolerances raised until the test passes; comparing float32 with float32.
:::

::::{exercise} Build
:label: course-engineering-build-5
:nonumber:
Add the adjoint test for every operator and a ulp test for the blur.
::::

::::{solution} course-engineering-build-5
:class: dropdown
Numerical tests: the adjoint (dot-product) test and a ulp comparison.

```python
# Shapes: random x (N_e, H, W) and y (N_e, H/3, W/3)

# adjoint (dot-product) test: ⟨𝒮ℬx, y⟩ = ⟨x, ℬᵀ𝒮ᵀy⟩, tolerance set by float32   [–]
def test_downsample_adjoint():
    op = fusionops.Downsample(psf=kernel, factor=3)
    x, y = random_like(op.in_shape), random_like(op.out_shape)
    lhs = jnp.vdot(op(x), y)
    rhs = jnp.vdot(x, op.T(y))
    assert abs(lhs - rhs) <= 1e-5 * max(abs(lhs), 1.0)


# float32 against a float64 reference, in units of least precision   [ulp]
def test_blur_ulp():
    np.testing.assert_array_max_ulp(blur32(x).astype(np.float64), blur64(x), maxulp=8)
```
::::

(course-engineering-ch6)=
### 6 · Property-based and differential tests

**Core** · invariants, two implementations, gradient checks · stages 2 · Operators, 4 · Tested

Instead of checking a few answers, you state rules that every answer must obey and let a machine search for one that breaks them.

Builds on
: [5 · Testing numerical code](#course-engineering-ch5)

Concepts
: properties and invariants (linearity, symmetry, idempotence, conservation); Hypothesis and shrinking to a minimal failing case; differential testing of two implementations; metamorphic testing; gradient checks against finite differences.

Trade-offs
: Properties find bugs no example thought of, but each one takes thought to state; differential tests need a second implementation you trust.

Geoscience
: Properties for every operator: constants preserved, linearity, sampling after upsampling is the identity.

ML
: Equivariance tests for convolutions and rotations, and gradient checks for custom layers.

:::{dropdown} Toolbox, GeoStack, the other courses and scale
Toolbox
: Hypothesis, `jax.test_util.check_grads`.

In GeoStack
: Property-based tests are not yet common across GeoStack; differential tests appear where a dense and an operator version coexist.

Data structures
: [7 · Sparse and structured](#course-data-structures-ch7)

Algorithms
: [19 · Iterative solvers](#course-algorithms-ch19); [20 · Optimisation](#course-algorithms-ch20)

Databases
: none

Orchestration
: none

At scale
: Each property test runs a hundred cases by default; raise it nightly.
:::

:::{caution} Pitfall
Properties so weak they always hold; finite differences with a step too small for float32.
:::

::::{exercise} Build
:label: course-engineering-build-6
:nonumber:
Add property tests for constants and linearity.
::::

::::{solution} course-engineering-build-6
:class: dropdown
Property-based tests with hypothesis: constants preserved, linearity.

```python
# Shapes: any image drawn by hypothesis

# blur of a constant is the constant; downsample of a constant is the constant
@given(c=st.floats(-1e3, 1e3), shape=st.tuples(st.integers(9, 64), st.integers(9, 64)))
def test_constant_preserved(c, shape):
    image = jnp.full(shape, c)
    np.testing.assert_allclose(fusionops.blur(image, kernel), c, rtol=1e-5)


# linearity: 𝒜(a x + y) = a 𝒜x + 𝒜y for every operator
@given(a=st.floats(-10, 10))
def test_linear(a):
    np.testing.assert_allclose(op(a * x + y), a * op(x) + op(y), rtol=1e-4, atol=1e-5)
```
::::

(course-engineering-ch7)=
### 7 · Testing stochastic and learned code

**Core** · seeds, tests on distributions, golden outputs · stages 3 · Fused, 4 · Tested

You cannot test a die by rolling it once. You roll it many times and check the counts are about right, and you write down the seed so a strange run can be repeated.

Builds on
: [5 · Testing numerical code](#course-engineering-ch5)

Concepts
: explicit random keys; seeds in tests; tests on distributions with error bars; golden outputs and when to update them; testing trained models by behaviour, not weights; flaky tests and how to fix rather than retry them.

Trade-offs
: Statistical tests need many draws and an error rate; golden outputs are quick but must be reviewed whenever they change.

Geoscience
: A learned fuser tested statistically over seeds against the variational baseline.

ML
: Model regression tests on a fixed evaluation set, with a tolerance on each metric.

:::{dropdown} Toolbox, GeoStack, the other courses and scale
Toolbox
: JAX random keys, numpy Generator, pytest.

In GeoStack
: GeoStack uses explicit JAX keys throughout, which makes this kind of test possible.

Data structures
: none

Algorithms
: [22 · Monte Carlo](#course-algorithms-ch22)

Databases
: none

Orchestration
: [18 · Evaluation runs](#course-orchestration-ch18)

At scale
: Statistical tests need more draws for tighter error bars: $N$ grows as $1/\varepsilon^2$.
:::

:::{caution} Pitfall
Tests without seeds; retrying flaky tests instead of fixing them; updating golden files without review.
:::

::::{exercise} Build
:label: course-engineering-build-7
:nonumber:
Test a learned fuser over 20 seeds against the variational baseline.
::::

::::{solution} course-engineering-build-7
:class: dropdown
Testing a learned fuser statistically over seeds.

```python
# Shapes: K = 20 seeds; a learned fusion network

# a learned fuser is tested statistically, not by one output
# mean error over seeds within its 95 % interval of the baseline   [reflectance]
errors = jnp.array([rmse(train_and_fuse(seed=k), truth) for k in range(20)])
mean, half_width = errors.mean(), 1.96 * errors.std(ddof=1) / jnp.sqrt(20)
assert mean + half_width < baseline_rmse

# fixed seeds make one run reproducible, not correct
key = jax.random.PRNGKey(0)
```
::::

(course-engineering-ch8)=
### 8 · Types and contracts

**Core** · jaxtyping, beartype, ruff, pyright · stages 2 · Operators, 5 · Packaged

A plug only fits the socket it was made for. Types and shape annotations make code refuse the wrong input at the door instead of failing deep inside.

Builds on
: [4 · Testing basics](#course-engineering-ch4)

Concepts
: type hints; static checkers (pyright, mypy); array shape and dtype annotations with jaxtyping; run-time checks with beartype; linters (ruff); pre- and postconditions; when to check at run time.

Trade-offs
: Run-time shape checks cost microseconds and catch the commonest bug in array code; static types catch more but need annotations everywhere.

Geoscience
: Signatures that carry dims (band, y, x) and fail at the call, not three functions later.

ML
: Shape-annotated layers catch a transposed batch before the loss turns to NaN.

:::{dropdown} Toolbox, GeoStack, the other courses and scale
Toolbox
: jaxtyping, beartype, ruff, pyright.

In GeoStack
: GeoStack style annotates arrays with jaxtyping; the carriers carry their own dims.

Data structures
: [3 · Arrays](#course-data-structures-ch3); [4 · Carriers](#course-data-structures-ch4)

Algorithms
: none

Databases
: none

Orchestration
: [2 · The jit boundary](#course-orchestration-ch2)

At scale
: Checks at the edge cost little; checks in inner loops cost more.
:::

:::{caution} Pitfall
Annotations that are never checked; Any everywhere; shape names that differ between modules.
:::

::::{exercise} Build
:label: course-engineering-build-8
:nonumber:
Type the operators with jaxtyping and check them with beartype.
::::

::::{solution} course-engineering-build-8
:class: dropdown
Shape-typed signatures checked at runtime.

```python
# Shapes: in the signatures

# types carry the shapes and dims; beartype checks them at call time
@jaxtyped(typechecker=beartype)
def apply_srf(
    radiance: Float[Array, "fine y x"], srf: Float[Array, "band fine"]
) -> Float[Array, "band y x"]:
    # L_b = Σ_λ r_b(λ) L(λ)   [µW cm⁻² sr⁻¹ nm⁻¹]
    return einx.dot("b f, f y x -> b y x", srf, radiance)
```
::::

(course-engineering-part-3)=
## Part III · Design

Code that others can call, change and read: interfaces, versions, errors, configuration and documentation.

(course-engineering-ch9)=
### 9 · API design and the role ladder

**Core** · seven roles, calls down only, pure functions below the carrier · stages 2 · Operators, 5 · Packaged

A good tool has one obvious way to hold it. A good codebase gives every name one job: a thing, an action, a setting, a model, a method, a step or a recipe, and lets each call only the jobs below it.

Builds on
: [2 · Project layout and packaging](#course-engineering-ch2); [8 · Types and contracts](#course-engineering-ch8)

Concepts
: the role ladder: ⓪ structure, ① primitive, ② strategy, ③ model, ④ algorithm, ⑤ step, ⑥ recipe, with setup beside it and orchestration above it; its rules (calls go down only; arrays below ⑤ so jit can trace; settings stop at ⑤; composition closes at ⑥; one name, one rung; setup outside jit, and orchestration never changes results); pure functions for jit; configuration as frozen modules and pytrees; keyword-only arguments; the smallest public surface.

Trade-offs
: A strict ladder costs a few extra wrappers and makes every name testable in isolation; a flat API is quicker to write and slowly tangles carriers, settings and numerics together.

Geoscience
: The library on the role ladder: Sensor (⓪), blur (①), FFTConvolution (②), observe (④), ObserveAs (⑤), `simulate_s2_from_emit` (⑥).

ML
: Models as Equinox modules: parameters and configuration in one pytree.

:::{dropdown} Toolbox, GeoStack, the other courses and scale
Toolbox
: Equinox, dataclasses.

In GeoStack
: The GeoStack [role ladder](#bg-role-ladder) places every public name: gaussx solve (①), CGSolver (②), LGSSM (③), `kalman_filter` (④), geoops MatchedFilter (⑤), pipekit Sequential (⑥). The jit boundary in the orchestration course is the line between ④ and ⑤.

Data structures
: [4 · Carriers](#course-data-structures-ch4)

Algorithms
: none

Databases
: none

Orchestration
: [2 · The jit boundary](#course-orchestration-ch2); [11 · Pipelines](#course-orchestration-ch11)

At scale
: The ladder is the same for one function and for a stack of packages: each package sits on a few rungs, and imports point down.
:::

:::{caution} Pitfall
A function that takes a GeoArray and is jitted; a config object passed down into an algorithm; one name doing two roles; a scheduler variable that changes results.
:::

::::{exercise} Build
:label: course-engineering-build-9
:nonumber:
Place every public name on one rung of the role ladder.
::::

::::{solution} course-engineering-build-9
:class: dropdown
The fusion library on the role ladder, from structure to recipe.

```python
# Shapes: N_e fine bands; H × W; factor 3

# ⓪ structure: a sensor's response and PSF
class Sensor(eqx.Module):
    srf: Float[Array, "band fine"]
    psf: Float[Array, "k k"]


# ① primitive: one call, no state; ℬf = k ⋆ f
def blur(image, kernel):
    return jax.scipy.signal.convolve2d(image, kernel, mode="same")


# ② strategy: how to blur, no data
class FFTConvolution(eqx.Module):
    pad: int = 8


# ④ algorithm: arrays in, arrays out; y = 𝒮 ℬ 𝒞 x
def observe(cube, sensor: Sensor, factor: int):
    banded = einx.dot("b f, f y x -> b y x", sensor.srf, cube)
    blurred = jax.vmap(blur, (0, None))(banded, sensor.psf)
    return blurred[:, ::factor, ::factor]


# ⑤ step: on carriers, with its config; ⑥ recipe: steps in order
simulate_s2_from_emit = pipekit.Sequential(
    [ToFineGrid(), ObserveAs(s2_sensor), Write()]
)
```
::::

(course-engineering-pw-o9)=
::::::{dropdown} The plume watch · Seams

*Other tools reach the data through protocols* · plume-watch stages: Detect, Report

A wall socket has a shape, not a brand: any plug of that shape works, and the socket knows nothing about the appliance. Libraries define sockets as protocols ("an experiment tracker has `start_run` and `end_run`"; "a model registry has `store`, `load` and `tag`"). The data layer provides plugs of that shape, so the library writes to the campaign database without knowing it exists.

**Concepts**

- **Structural protocols.** A `typing.Protocol` says which methods an object needs; any class with those methods satisfies it, without inheriting from anything. pipekit-experiment's `ExperimentTracker` and `ModelRegistry` are such protocols.
- **Adapters live with the app, not the library.** The plug that writes runs to the campaign's `lineage.run` belongs in the data layer. If it lived in the library, the library would depend on one application's schema.
- **Dependency direction.** Application → library is fine; library → application is a cycle waiting to happen. Seams keep every arrow pointing one way.
- **Composition.** Two trackers behind one interface (a fan-out) let a training run write its record to the database and its curves to MLflow, with one call in the training loop.
- **The seam is where ownership is enforced.** A registry adapter that stores bytes in blob storage and reads promotion from a table makes "Postgres decides what is in production" true for every caller.

**Trade-offs**

| Seam | Gains | Costs |
| --- | --- | --- |
| protocol in the library, adapter in the app | library stays generic; app owns its schema | adapters to write and test |
| library imports the app | no adapter | cycle; the library cannot be reused |
| app re-implements the library's logic | no dependency at all | two implementations drift |
| a service between them (HTTP) | language-neutral | latency; another thing to run |

**Example**

```python
# watchdb/bridges/lineage.py
# proposed: an ExperimentTracker that writes lineage.run
class LineageTracker:
    def __init__(self, engine, *, packages: list[str]):
        self.engine, self.packages = engine, packages

    def start_run(self, name: str, config: dict):
        # today (pipekit-experiment): installed versions, git commit, dirty flag
        host = pe.provenance(self.packages, repo=".")
        with transaction(self.engine, actor=name) as conn:
            run_id = db.lineage.open_run(conn, recipe_id=config["recipe_id"], host=host)
        return pe.Run(id=str(run_id), name=name, config=config)

    def end_run(self, run, status: str) -> None:
        with transaction(self.engine, actor=run.name) as conn:
            db.lineage.close_run(conn, run.id, status)

    def log_metrics(self, run, metrics, step) -> None:
        return None  # curves belong to MLflow, not to the run record

    def log_artifact(self, run, path, name) -> None:
        return None


# the library sees only the protocol
assert isinstance(LineageTracker(engine, packages=[]), pe.ExperimentTracker)
```

:::{caution} Pitfall
An adapter that silently drops calls (as `log_metrics` does here) is only safe when something else receives them. If the training loop is ever given the lineage tracker alone, curves vanish without an error. Compose it with the tracker that owns metrics, and test the composition, not just each part.
:::

::::{exercise} Plume watch
:label: course-engineering-pw-o9-ex
:nonumber:
A model registry protocol has `store`, `load`, `load_weights`, `list`, `tag` and `resolve_tag`. The campaign wants bytes in blob storage (verified by hash on every load) and promotion in `lineage.model_version.status`. Sketch which methods go where.
::::

::::{solution} course-engineering-pw-o9-ex
:class: dropdown
`store`, `load`, `load_weights` and `list` forward to the blob registry, which owns the bytes and checks them against their hash. `tag(hash, "production")` and `resolve_tag("production")` read and write `model_version.status` through the data layer's `promote` and `production_hash` functions, so promotion has one owner and an audit trail. Any other tag name is refused: a second place to record status would be a second owner.
::::

::::::

(course-engineering-ch10)=
### 10 · Versioning and change

**Core** · semantic versioning, deprecation, changelogs · stages 5 · Packaged

A road sign that moves without warning causes crashes. Versions and deprecations are the warnings before an interface moves.

Builds on
: [1 · Version control: commits, branches, review and history](#course-engineering-ch1); [9 · API design and the role ladder](#course-engineering-ch9)

Concepts
: semantic versioning; what counts as a breaking change in numerical code (a different answer is one); deprecation warnings and timelines; changelogs; version numbers in outputs; supporting old run records after an API change.

Trade-offs
: Strict semantic versioning reassures users and slows changes; zero-based versions promise less and are honest early on.

Geoscience
: Renaming `psf_sigma` to psf without breaking users: deprecate for a minor version, remove at 1.0.

ML
: A model's version and its code's version are different things; both go into the prediction's record.

:::{dropdown} Toolbox, GeoStack, the other courses and scale
Toolbox
: semver, towncrier or a hand-kept `CHANGELOG.md`.

In GeoStack
: GeoStack packages are pre-1.0; this chapter is what 1.0 should promise.

Data structures
: none

Algorithms
: none

Databases
: [18 · Versioning](#course-databases-ch18)

Orchestration
: [11 · Pipelines](#course-orchestration-ch11); [16 · Reproducibility](#course-orchestration-ch16)

At scale
: More users make every breaking change more expensive.
:::

:::{caution} Pitfall
A changed default that changes every answer, in a patch release; removing an argument without warning.
:::

::::{exercise} Build
:label: course-engineering-build-10
:nonumber:
Deprecate `psf_sigma` in favour of psf, with a changelog entry.
::::

::::{solution} course-engineering-build-10
:class: dropdown
Deprecating a parameter without breaking users.

```python
# Shapes: one parameter renamed between 0.4 and 0.5

# deprecate, don't break: accept the old name for one minor version
def downsample(cube, *, psf=None, psf_sigma=None, factor=3):
    if psf_sigma is not None:
        warnings.warn(
            "psf_sigma is deprecated; pass psf=gaussian_psf(...)",
            DeprecationWarning,
            stacklevel=2,
        )
        psf = gaussian_psf(sigma_px=psf_sigma)
    return _downsample(cube, psf, factor)


# semver: 0.5.0 adds psf=, 1.0.0 removes psf_sigma; the changelog says so
changelog = "## 0.5.0\n- Added `psf=`. Deprecated `psf_sigma` (removed in 1.0)."
```
::::

(course-engineering-ch11)=
### 11 · Errors, logging and configuration

**Core** · exceptions, structured logs, validated configs · stages 1 · Sensors, 5 · Packaged

A good error message is a note from the code to the person who will debug it at night. A good log is the diary that note refers to.

Builds on
: [9 · API design and the role ladder](#course-engineering-ch9)

Concepts
: specific exception types; failing early and loudly; structured logging (key and value) versus print; log levels; configuration files (TOML, YAML) validated on load; environment variables and secrets kept apart.

Trade-offs
: Validation everywhere is slow to write and catches typos that would otherwise become wrong rates; a single validated config at the edge is the usual balance.

Geoscience
: An error when CRSs or resolution ratios do not match, saying which; structured logs with the version.

ML
: Experiment configs validated before a run that will take a day.

:::{dropdown} Toolbox, GeoStack, the other courses and scale
Toolbox
: pydantic, structlog or logging, tomllib.

In GeoStack
: GeoStack configuration varies by package; pipekit carries configs for pipelines.

Data structures
: none

Algorithms
: none

Databases
: [19 · Data quality](#course-databases-ch19)

Orchestration
: [15 · Failure](#course-orchestration-ch15); [17 · Observability and cost](#course-orchestration-ch17)

At scale
: Structured logs from thousands of runs can be queried; prints cannot.
:::

:::{caution} Pitfall
Catching every exception and carrying on; print instead of logs; secrets in config files.
:::

::::{exercise} Build
:label: course-engineering-build-11
:nonumber:
Raise GridMismatchError for wrong CRS or ratio, and log with structlog.
::::

::::{solution} course-engineering-build-11
:class: dropdown
Errors that say what to do, and structured logs.

```python
# Shapes: two carriers that must share a CRS and resolution ratio

# fail early with an error that says what to do
class GridMismatchError(ValueError):
    pass


def check_grids(coarse, fine, factor):
    if coarse.rio.crs != fine.rio.crs:
        raise GridMismatchError(f"CRS differ: {coarse.rio.crs} vs {fine.rio.crs}")
    ratio = coarse.rio.resolution()[0] / fine.rio.resolution()[0]
    if not np.isclose(ratio, factor):
        raise GridMismatchError(f"resolution ratio {ratio:.3f}, expected {factor}")


log = structlog.get_logger().bind(package="fusionops", version="0.5.0")
```
::::

(course-engineering-pw-v6)=
::::::{dropdown} The plume watch · Configuration as data

*Configuration is data, composed and hashed* · plume-watch stages: all stages

A flight plan is filed before take-off and kept afterwards; nobody reconstructs it from the cockpit's switches. A run's configuration should be the same: composed once at the start, stored with the run, and identified by a hash, rather than spread across defaults, environment variables and command-line flags.

**Concepts**

- **Two kinds of configuration.** *Chain configuration* changes what is computed (filter window, threshold) and belongs inside the pipeline's hash ([Pipelines with a content address](#course-orchestration-ch13-built-identity)). *Deployment configuration* changes what is run where (which sites, which lookback, which model tag) and gets its own hash h(κ).
- **Compose, then freeze.** Config systems like Hydra build one tree from groups and overrides (`sites=watchlist sites.0.tau=0.6`). Compose once at the start of the run, resolve every interpolation, and from then on treat the result as an immutable value.
- **Schemas from signatures.** hydra-zen builds config classes from the functions they configure, so a misspelt parameter fails when the config is built, not in the middle of a run.
- **Hash the resolved value.** With κ the composed, resolved configuration and yaml its serialisation with sorted keys, h(κ) = SHA256(yaml(κ)). Store κ itself with the run as well as its hash: the hash says *whether* two runs differ, the value says *how*.
- **Who owns the CLI.** When an orchestrator owns the entrypoint, compose the config inside the flow with the config library's API rather than its command-line decorator.

**Trade-offs**

| Configuration approach | Gains | Costs |
| --- | --- | --- |
| hydra-zen (Python, from signatures) | typed; refactors break loudly | config readers need Python |
| Hydra YAML groups | editable by anyone | drifts from code signatures |
| pydantic settings, one file | simple validation | no composition or sweeps |
| environment variables | twelve-factor friendly | flat, untyped, invisible in records |

**Example**

```python
# not pinned (hydra-zen)
SiteCfg = builds(Site, populate_full_signature=True)
store(
    [SiteCfg(site_id="permian-01", tau=0.55), SiteCfg(site_id="turkmen-02", tau=0.50)],
    group="sites",
    name="watchlist",
)
MonitorCfg = make_config(
    hydra_defaults=["_self_", {"sites": "watchlist"}], sites=None, lookback_days=7
)


def compose_and_hash(overrides: list[str]) -> tuple[dict, str]:
    # compose once, resolve every interpolation
    cfg = compose("monitor", overrides)
    text = to_yaml(cfg, resolve=True, sort_keys=True)
    # h(κ) = SHA256(yaml(κ))
    return OmegaConf.to_container(cfg, resolve=True), hashlib.sha256(
        text.encode()
    ).hexdigest()
```

:::{caution} Pitfall
A default that lives only in code (`lookback_days: int = 7` in a function signature that the config never sets) is invisible in the composed config, so two runs with different code defaults have the same h(κ). Generate config classes from the signatures so every default appears in the composed tree.
:::

::::{exercise} Plume watch
:label: course-engineering-pw-v6-ex
:nonumber:
For each setting, say whether it belongs in the chain (inside h(p)) or in the deployment configuration (inside h(κ)): the matched-filter window; the list of sites; a site's threshold τ; the lookback window; the number of parallel workers; the model tag to resolve.
::::

::::{solution} course-engineering-pw-v6-ex
:class: dropdown
Chain: the filter window and τ, because they change outputs. Deployment: the sites, the lookback and the model tag, because they change which scenes and which model are used but not how a scene is computed. The number of workers is in neither: it changes speed, not results, so hashing it would make identical work look different.
::::

::::::

(course-engineering-ch12)=
### 12 · Documentation

**Core** · docstrings, MyST and mkdocs, notebooks that run in CI · stages 5 · Packaged

A map nobody can read is as good as no map. Documentation is the map of the code for someone who arrives later.

Builds on
: [9 · API design and the role ladder](#course-engineering-ch9)

Concepts
: docstrings with symbols, shapes and units; reference, tutorial, how-to and explanation (the four kinds); MyST and mkdocs sites built from docstrings; notebooks executed in CI; design documents and decision records.

Trade-offs
: Docs generated from docstrings stay in sync; hand-written tutorials teach better and rot faster unless CI runs them.

Geoscience
: Docstrings with the equation $y = \mathcal{S}\mathcal{B}x$, its adjoint, and a runnable example.

ML
: Model cards and dataset cards are documentation with a fixed form.

:::{dropdown} Toolbox, GeoStack, the other courses and scale
Toolbox
: mkdocs, MyST, nbmake.

In GeoStack
: The GeoStack docs site and the design pages are this chapter in practice.

Data structures
: none

Algorithms
: none

Databases
: [23 · Catalogues](#course-databases-ch23)

Orchestration
: none

At scale
: Generated reference docs scale with the code; tutorials need CI to keep up.
:::

:::{caution} Pitfall
Docs that describe last year's API; notebooks that no longer run.
:::

::::{exercise} Build
:label: course-engineering-build-12
:nonumber:
Write docstrings with the equation and doctests.
::::

::::{solution} course-engineering-build-12
:class: dropdown
A docstring with the equation and a runnable example.

```python
# Shapes: in the docstring


def downsample(cube, *, psf, factor):
    """Blur by the point-spread function, then sample every factor-th pixel.

    Computes y = 𝒮 ℬ x, with ℬ the convolution by ``psf`` and 𝒮 the sampling.
    Its adjoint is ``downsample.T``.

    Example:
        >>> y = downsample(jnp.ones((2, 9, 9)), psf=gaussian_psf(1.0), factor=3)
        >>> y.shape
        (2, 3, 3)
    """
```
::::

(course-engineering-part-4)=
## Part IV · Automation

Let machines run the checks and the releases, so every change is tested the same way and every version is built the same way.

(course-engineering-ch13)=
### 13 · Continuous integration

**Core** · test matrices, caching, GPU runners, test tiers · stages 4 · Tested, 6 · Shipped

A kitchen inspector who visits after every dish catches problems while they are small. CI inspects every change before it joins the main branch.

Builds on
: [1 · Version control: commits, branches, review and history](#course-engineering-ch1); [4 · Testing basics](#course-engineering-ch4)

Concepts
: workflows triggered by pull requests; matrices of Python versions and platforms; caching environments; tiers (fast on every change, slow nightly, GPU on request); required checks; keeping CI fast enough that people wait for it.

Trade-offs
: More jobs catch more problems and cost minutes and money; tiers keep the common path fast.

Geoscience
: CI on three Pythons and two platforms, with the adjoint tests on every pull request.

ML
: Training smoke tests in CI: one step on a tiny batch, checking the loss falls.

:::{dropdown} Toolbox, GeoStack, the other courses and scale
Toolbox
: GitHub Actions, uv cache, self-hosted GPU runners.

In GeoStack
: GeoStack repositories run GitHub Actions; GPU runners are not yet set up.

Data structures
: none

Algorithms
: none

Databases
: none

Orchestration
: [10 · Where it runs](#course-orchestration-ch10)

At scale
: The matrix grows as a product; tiers keep it affordable.
:::

:::{caution} Pitfall
CI so slow that people merge without waiting; a red main that everyone ignores.
:::

::::{exercise} Build
:label: course-engineering-build-13
:nonumber:
Set up a CI matrix running the adjoint tests.
::::

::::{solution} course-engineering-build-13
:class: dropdown
A CI matrix.

```python
# Shapes: a CI matrix of 3 Pythons × 2 platforms

workflow = """
on: [push, pull_request]
jobs:
  test:
    strategy:
      matrix: {python: ["3.11", "3.12", "3.13"], os: [ubuntu-latest, macos-latest]}
    runs-on: ${{ matrix.os }}
    steps:
      - uses: actions/checkout@v4
      - uses: astral-sh/setup-uv@v5
      - run: uv sync --extra geo && uv run pytest -q --durations=10
"""
```
::::

(course-engineering-ch14)=
### 14 · Release and publishing

**Core** · wheels, PyPI and conda-forge, tags, release notes · stages 6 · Shipped

A bakery does not hand out dough. A release is the baked, labelled loaf: built once, the same for everyone who takes it.

Builds on
: [2 · Project layout and packaging](#course-engineering-ch2); [10 · Versioning and change](#course-engineering-ch10); [13 · Continuous integration](#course-engineering-ch13)

Concepts
: source distributions and wheels; building in CI from a tag; trusted publishing to PyPI; conda-forge feedstocks for packages with C libraries; release notes from the changelog; yanking a bad release.

Trade-offs
: Releasing often keeps each release small and safe; releasing rarely means fewer versions to support.

Geoscience
: Wheels built once and published by trusted publishing from a signed tag.

ML
: Model weights published with the code version that produced them.

:::{dropdown} Toolbox, GeoStack, the other courses and scale
Toolbox
: uv build, PyPI trusted publishing, conda-forge.

In GeoStack
: Some GeoStack packages are installed from git today; publishing them is part of reaching 1.0.

Data structures
: none

Algorithms
: none

Databases
: none

Orchestration
: none

At scale
: Automated releases cost the same for the hundredth as for the first.
:::

:::{caution} Pitfall
Releasing from a laptop; tokens in repository secrets; versions that cannot be rebuilt.
:::

::::{exercise} Build
:label: course-engineering-build-14
:nonumber:
Release 0.5.0 by trusted publishing from a signed tag.
::::

::::{solution} course-engineering-build-14
:class: dropdown
Releasing by trusted publishing.

```python
# Shapes: one tagged release

# build once, publish by trusted publishing (no token in CI)
release = """
on: {push: {tags: ["v*"]}}
jobs:
  publish:
    permissions: {id-token: write}
    steps:
      - run: uv build
      - uses: pypa/gh-action-pypi-publish@release/v1
"""
tag = "git tag -s v0.5.0 -m 'fusionops 0.5.0' && git push --tags"
```
::::

(course-engineering-ch15)=
### 15 · Performance in CI

*Elective* · benchmarks, so a slowdown fails the build · stages 4 · Tested, 6 · Shipped

A runner who times every lap notices when they slow down. Benchmarks in CI time every change, so a slowdown is caught the day it is written.

Builds on
: [13 · Continuous integration](#course-engineering-ch13)

Concepts
: micro- and macro-benchmarks; warm-up and compilation; medians and spread; comparing against main; thresholds above noise; tracking over time; benchmarks on fixed hardware.

Trade-offs
: Benchmarks on shared CI runners are noisy; dedicated runners are steady and cost money.

Geoscience
: FFT against direct convolution benchmarked in CI; a 20 % regression fails the build.

ML
: Throughput of the data loader and step time of the model, tracked the same way.

:::{dropdown} Toolbox, GeoStack, the other courses and scale
Toolbox
: pytest-benchmark, asv.

In GeoStack
: Not yet in GeoStack CI; the algorithms course's cost models say what to expect.

Data structures
: none

Algorithms
: [0 · Cost models](#course-algorithms-ch0)

Databases
: none

Orchestration
: [1 · The machine](#course-orchestration-ch1)

At scale
: Benchmarks on dedicated hardware stay comparable over years.
:::

:::{caution} Pitfall
Timing compilation; one noisy run as the baseline; thresholds inside the noise.
:::

::::{exercise} Build
:label: course-engineering-build-15
:nonumber:
Benchmark FFT and direct convolution in CI.
::::

::::{solution} course-engineering-build-15
:class: dropdown
Benchmarks in CI with a regression threshold.

```python
# Shapes: a 285-band cube at 512 × 512

# benchmark FFT against direct convolution; fail CI on a 20 % regression   [s]
def test_blur_fft(benchmark):
    run = lambda: fusionops.blur(cube, kernel, strategy=FFTConvolution())
    benchmark(lambda: run().block_until_ready())


def test_blur_direct(benchmark):
    run = lambda: fusionops.blur(cube, kernel, strategy=DirectConvolution())
    benchmark(lambda: run().block_until_ready())


compare = "pytest --benchmark-compare --benchmark-compare-fail=mean:20%"
```
::::

(course-engineering-part-5)=
## Part V · Deployment

The DevOps part: images, infrastructure as code, promoting versions safely, and keeping the supply chain honest.

(course-engineering-ch16)=
### 16 · Containers

**Core** · images for geospatial stacks, multi-stage builds, reproducible builds · stages 6 · Shipped

A shipping container fits on any ship, train or truck because what is inside is sealed in. An image seals in the code and everything it needs.

Builds on
: [3 · Environments and dependencies](#course-engineering-ch3)

Concepts
: images, layers and caching; base images for GDAL and CUDA; multi-stage builds; installing from the lockfile; non-root users; tagging by version and commit; reproducible builds and digests; image size.

Trade-offs
: Large base images are easy and slow to pull; small ones are fast and fiddly to build.

Geoscience
: A GPU container for fusion jobs, built from the lockfile.

ML
: Training and serving images share a base and differ in their top layers.

:::{dropdown} Toolbox, GeoStack, the other courses and scale
Toolbox
: Docker or Podman, GitHub Container Registry.

In GeoStack
: Not yet described in the GeoStack docs; orchestration chapter 10 runs these images.

Data structures
: none

Algorithms
: none

Databases
: none

Orchestration
: [10 · Where it runs](#course-orchestration-ch10)

At scale
: One image runs on a laptop, a cluster and a cloud pool alike.
:::

:::{caution} Pitfall
Images built from unlocked installs; running as root; tagging everything latest.
:::

::::{exercise} Build
:label: course-engineering-build-16
:nonumber:
Build the GPU container from the lockfile.
::::

::::{solution} course-engineering-build-16
:class: dropdown
A GPU container.

```python
# Shapes: one GPU image

dockerfile = """
FROM nvidia/cuda:12.4.1-runtime-ubuntu22.04
COPY --from=ghcr.io/astral-sh/uv:0.5 /uv /bin/uv
COPY uv.lock pyproject.toml /app/
RUN cd /app && uv sync --frozen --extra cuda12 --extra geo
COPY src /app/src
ENTRYPOINT ["uv", "run", "--project", "/app", "python", "-m", "fusionops.serve"]
"""
```
::::

(course-engineering-ch17)=
### 17 · Infrastructure as code

**Core** · Terraform or Bicep, dev, staging and production, secrets · stages 6 · Shipped

A building is built from drawings, not from memory. Infrastructure as code is the drawing of storage, compute and networks, so it can be built again exactly.

Builds on
: [16 · Containers](#course-engineering-ch16)

Concepts
: declarative infrastructure; plan and apply; state; modules; separate environments (dev, staging, production); secrets in a vault; drift between code and reality.

Trade-offs
: Infrastructure as code is slower than clicking for the first resource and much faster for the tenth and for rebuilding.

Geoscience
: The bucket and the GPU batch queue for fusion jobs as code.

ML
: Training clusters described in code scale to zero when idle.

:::{dropdown} Toolbox, GeoStack, the other courses and scale
Toolbox
: Terraform or OpenTofu, Bicep for Azure, a key vault.

In GeoStack
: Not yet described in GeoStack; the Azure setup behind MARS-style pipelines is this chapter's natural example.

Data structures
: none

Algorithms
: none

Databases
: [20 · Object storage](#course-databases-ch20)

Orchestration
: [10 · Where it runs](#course-orchestration-ch10)

At scale
: The tenth environment costs one variable, not one afternoon.
:::

:::{caution} Pitfall
Clicking changes in the portal that the code then undoes; state files on a laptop; secrets in variables.
:::

::::{exercise} Build
:label: course-engineering-build-17
:nonumber:
Declare the bucket and batch queue as code.
::::

::::{solution} course-engineering-build-17
:class: dropdown
Infrastructure as code for the fusion bucket and batch queue.

```python
# Shapes: one bucket, one batch queue

# infrastructure as code: the bucket and the GPU queue for fusion jobs
terraform = """
resource "google_storage_bucket" "fusion" {
  name = "fusion-products"  location = "EU"  uniform_bucket_level_access = true
}
resource "google_batch_job" "fuse" {
  task_groups { task_spec { runnables { container { image_uri = var.image } } } }
  allocation_policy { instances { policy { machine_type = "g2-standard-8" } } }
}
"""
```
::::

(course-engineering-ch18)=
### 18 · Continuous deployment

*Elective* · promoting a detector version, canary releases, rollback · stages 3 · Fused, 6 · Shipped

A new menu item is offered to a few tables before the whole restaurant. A canary release sends a few granules to the new version first.

Builds on
: [14 · Release and publishing](#course-engineering-ch14); [16 · Containers](#course-engineering-ch16); [17 · Infrastructure as code](#course-engineering-ch17)

Concepts
: continuous delivery versus deployment; environments and promotion; canary and blue–green releases; health checks on scientific outputs, not just uptime; rollback by retagging; feature flags.

Trade-offs
: Deploying often makes each change small; it needs good health checks, and in science a healthy service can still give wrong numbers.

Geoscience
: A new version run beside the old on golden scenes, promoted only if outputs match or the change is intended.

ML
: Shadow deployment of a new model alongside the old one before switching.

:::{dropdown} Toolbox, GeoStack, the other courses and scale
Toolbox
: GitHub environments, Argo CD or Azure ML deployments.

In GeoStack
: Not yet in GeoStack.

Data structures
: none

Algorithms
: none

Databases
: none

Orchestration
: [12 · Orchestration and backfills](#course-orchestration-ch12); [20 · Serving](#course-orchestration-ch20)

At scale
: Canary shares can grow 5 % → 25 % → 100 % as confidence grows.
:::

:::{caution} Pitfall
Health checks that only test uptime while the rates drift; no way back to the previous version.
:::

::::{exercise} Build
:label: course-engineering-build-18
:nonumber:
Run a canary on golden scenes before promoting a release.
::::

::::{solution} course-engineering-build-18
:class: dropdown
A canary comparison on golden scenes.

```python
# Shapes: 20 golden scenes; new and old versions

# canary: run the new version beside the old on golden scenes; promote only if
# every output matches within tolerance or the difference is the intended fix   [–]
diffs = {s: jnp.abs(fuse_v05(s) - fuse_v04(s)).max() for s in golden_scenes}
promote = all(d < 1e-4 for d in diffs.values()) or approved_change("psf-normalisation")
```
::::

(course-engineering-ch19)=
### 19 · Security and the supply chain

*Elective* · pinning, SBOMs, secret scanning, least privilege · stages 6 · Shipped

A kitchen checks where its ingredients came from. The supply chain is every package the code pulls in, and each one is an ingredient someone else made.

Builds on
: [3 · Environments and dependencies](#course-engineering-ch3); [16 · Containers](#course-engineering-ch16)

Concepts
: pinned and hashed dependencies; software bills of materials; vulnerability scanning; secret scanning; signed releases and provenance; least-privilege identities for jobs; dependency update bots.

Trade-offs
: Strict policies slow updates; loose ones let a compromised package in. Automate updates and review them.

Geoscience
: A lockfile with hashes, an SBOM and a signed wheel.

ML
: Model files can carry code; load only formats that cannot execute.

:::{dropdown} Toolbox, GeoStack, the other courses and scale
Toolbox
: pip-audit, syft, grype, gitleaks, Dependabot or Renovate.

In GeoStack
: Not yet in GeoStack.

Data structures
: none

Algorithms
: none

Databases
: [17 · Transactions](#course-databases-ch17)

Orchestration
: none

At scale
: The number of dependencies, and of things to audit, grows with every package.
:::

:::{caution} Pitfall
Hashes that are never checked; scanners whose findings nobody reads; one identity that can do everything.
:::

::::{exercise} Build
:label: course-engineering-build-19
:nonumber:
Produce a hashed lockfile, an SBOM and a signature.
::::

::::{solution} course-engineering-build-19
:class: dropdown
A lockfile with hashes, an SBOM and a signature.

```python
# Shapes: one wheel and its dependencies

# know what is inside, and prove who built it
commands = [
    "uv export --format requirements-txt --hashes > requirements.lock",
    "cyclonedx-py environment -o sbom.json",
    "python -m sigstore sign dist/fusionops-0.5.0-py3-none-any.whl",
]
```
::::

(course-engineering-part-6)=
## Part VI · Many people, many packages

What changes when the code is a stack of packages with many contributors.

(course-engineering-ch20)=
### 20 · Many packages

*Elective* · monorepo or many repos, CI across repos, compatibility matrices · stages 5 · Packaged, 6 · Shipped

A city's buses, trams and trains must agree on timetables. A stack of packages must agree on versions, and someone has to check that they still connect.

Builds on
: [10 · Versioning and change](#course-engineering-ch10); [13 · Continuous integration](#course-engineering-ch13)

Concepts
: monorepos versus many repositories; dependency graphs between your own packages; testing a change against its dependants; compatibility matrices; coordinated releases; shared tooling and templates.

Trade-offs
: A monorepo makes cross-package changes one pull request and grows heavy; many repos stay light and need a matrix to stay compatible.

Geoscience
: fusionops on geoarray and lineax: a tested compatibility matrix, and dependencies that point one way.

ML
: Model code, data loaders and evaluation in one repo or three: the same choice.

:::{dropdown} Toolbox, GeoStack, the other courses and scale
Toolbox
: uv workspaces, GitHub Actions across repositories, copier templates.

In GeoStack
: GeoStack is a stack of many repositories; this chapter is its own case study.

Data structures
: none

Algorithms
: none

Databases
: none

Orchestration
: [11 · Pipelines](#course-orchestration-ch11)

At scale
: Testing against dependants grows with the stack; matrices keep it explicit.
:::

:::{caution} Pitfall
A change in a low package released without testing what depends on it; diamond dependencies on different pins.
:::

::::{exercise} Build
:label: course-engineering-build-20
:nonumber:
Test fusionops against a compatibility matrix of its dependencies.
::::

::::{solution} course-engineering-build-20
:class: dropdown
A compatibility matrix and a dependency boundary.

```python
# Shapes: fusionops and the packages it sits on

# a compatibility matrix tested in CI: each pair that users combine
matrix = {
    "geoarray": [">=0.3,<0.5"],
    "lineax": [">=0.0.7"],
    "jax": ["0.4.35", "0.5.*"],
}

# one boundary: fusionops depends on geoarray for carriers, never the reverse
assert "fusionops" not in importlib.metadata.requires("geoarray") or []
```
::::

(course-engineering-ch21)=
### 21 · Open source

*Elective* · licences, contribution guides, triage, governance · stages 6 · Shipped

A community garden needs rules about who plants what. Open source needs rules about who may use, change and decide.

Builds on
: [1 · Version control: commits, branches, review and history](#course-engineering-ch1); [12 · Documentation](#course-engineering-ch12)

Concepts
: software licences and how they differ from data licences; contribution guides and codes of conduct; issue triage and labels; reviewing others' code; releases others depend on; governance and the bus factor.

Trade-offs
: An open project gains users and contributors and costs time in triage and review.

Geoscience
: A licence, contributing guide with the adjoint-test rule, governance and a citation file.

ML
: Model licences and dataset licences are separate questions from the code licence.

:::{dropdown} Toolbox, GeoStack, the other courses and scale
Toolbox
: GitHub issues and discussions, `choosealicense.com`.

In GeoStack
: GeoStack is open source on GitHub; the databases course treats data licences.

Data structures
: none

Algorithms
: none

Databases
: [23 · Catalogues](#course-databases-ch23)

Orchestration
: none

At scale
: More contributors need more process; the bus factor should grow with them.
:::

:::{caution} Pitfall
No licence, so nobody may legally use the code; issues that pile up untriaged; one maintainer.
:::

::::{exercise} Build
:label: course-engineering-build-21
:nonumber:
Add the files an open-source package needs.
::::

::::{solution} course-engineering-build-21
:class: dropdown
The files an open-source package needs.

```python
# Shapes: one public repository

files = {
    "LICENSE": "Apache-2.0",
    "CONTRIBUTING.md": "how to run tests, the adjoint-test rule, review",
    "CODE_OF_CONDUCT.md": "Contributor Covenant",
    "GOVERNANCE.md": "maintainers, decisions, releases",
    "CITATION.cff": "how to cite fusionops",
}
labels = ["good first issue", "operator request", "adjoint bug", "docs"]
```
::::

(course-engineering-paths)=
## Connections and paths

What each chapter builds on; nothing depends on a later chapter. The first route is the core course; the others serve particular readers.

Core course
: The core chapters in order. [0](#course-engineering-ch0) → [1](#course-engineering-ch1) → [2](#course-engineering-ch2) → [3](#course-engineering-ch3) → [4](#course-engineering-ch4) → [5](#course-engineering-ch5) → [6](#course-engineering-ch6) → [7](#course-engineering-ch7) → [8](#course-engineering-ch8) → [9](#course-engineering-ch9) → [10](#course-engineering-ch10) → [11](#course-engineering-ch11) → [12](#course-engineering-ch12) → [13](#course-engineering-ch13) → [14](#course-engineering-ch14) → [16](#course-engineering-ch16) → [17](#course-engineering-ch17)

Scientist with a notebook
: From a notebook to code others can trust. [0](#course-engineering-ch0) → [1](#course-engineering-ch1) → [2](#course-engineering-ch2) → [3](#course-engineering-ch3) → [4](#course-engineering-ch4) → [5](#course-engineering-ch5) → [7](#course-engineering-ch7) → [12](#course-engineering-ch12)

Library maintainer
: Releasing and keeping a package others depend on. [2](#course-engineering-ch2) → [8](#course-engineering-ch8) → [9](#course-engineering-ch9) → [10](#course-engineering-ch10) → [13](#course-engineering-ch13) → [14](#course-engineering-ch14) → [15](#course-engineering-ch15) → [20](#course-engineering-ch20) → [21](#course-engineering-ch21)

Platform engineer
: The DevOps path. [3](#course-engineering-ch3) → [13](#course-engineering-ch13) → [14](#course-engineering-ch14) → [16](#course-engineering-ch16) → [17](#course-engineering-ch17) → [18](#course-engineering-ch18) → [19](#course-engineering-ch19)

:::{table} What each chapter builds on and what builds on it.
:label: tbl-course-engineering-dependencies
| Chapter | Builds on | Feeds |
| --- | --- | --- |
| [0 · Why engineering: from a script to a package others depend on](#course-engineering-ch0) | — | 1, 2 |
| [1 · Version control: commits, branches, review and history](#course-engineering-ch1) | 0 | 10, 13, 21 |
| [2 · Project layout and packaging](#course-engineering-ch2) | 0 | 3, 4, 9, 14 |
| [3 · Environments and dependencies](#course-engineering-ch3) | 2 | 16, 19 |
| [4 · Testing basics](#course-engineering-ch4) | 2 | 5, 8, 13 |
| [5 · Testing numerical code](#course-engineering-ch5) | 4 | 6, 7 |
| [6 · Property-based and differential tests](#course-engineering-ch6) | 5 | — |
| [7 · Testing stochastic and learned code](#course-engineering-ch7) | 5 | — |
| [8 · Types and contracts](#course-engineering-ch8) | 4 | 9 |
| [9 · API design and the role ladder](#course-engineering-ch9) | 2, 8 | 10, 11, 12 |
| [10 · Versioning and change](#course-engineering-ch10) | 1, 9 | 14, 20 |
| [11 · Errors, logging and configuration](#course-engineering-ch11) | 9 | — |
| [12 · Documentation](#course-engineering-ch12) | 9 | 21 |
| [13 · Continuous integration](#course-engineering-ch13) | 1, 4 | 14, 15, 20 |
| [14 · Release and publishing](#course-engineering-ch14) | 2, 10, 13 | 18 |
| [15 · Performance in CI](#course-engineering-ch15) | 13 | — |
| [16 · Containers](#course-engineering-ch16) | 3 | 17, 18, 19 |
| [17 · Infrastructure as code](#course-engineering-ch17) | 16 | 18 |
| [18 · Continuous deployment](#course-engineering-ch18) | 14, 16, 17 | — |
| [19 · Security and the supply chain](#course-engineering-ch19) | 3, 16 | — |
| [20 · Many packages](#course-engineering-ch20) | 10, 13 | — |
| [21 · Open source](#course-engineering-ch21) | 1, 12 | — |
:::

(course-engineering-boundary)=
## Where the other four courses stop and this one starts

The other courses own the data and the runs; this one owns the code. Environments, images and logging calls move here from orchestration, which keeps run records, platforms and dashboards.

:::{table} Where the other four courses stop and this one starts.
:label: tbl-course-engineering-boundary
| Course | It covers | This course covers |
| --- | --- | --- |
| **Data structures** | how data is held in one program | how the code holding it is packaged, typed and tested |
| **Algorithms** | what is computed and what it costs | testing that it is computed correctly, and catching when it gets slower |
| **Databases** | data kept, versioned and constrained; data licences | code kept, versioned and constrained; code licences |
| **Orchestration** | running the code many times: platforms, run records, dashboards, evaluation | making the code runnable: environments, images, logging calls, benchmarks, releases |
:::

(course-engineering-capstone)=
## Capstone: fusionops 1.0

Your {term}`capstone` is this course's row in the methane {term}`campaign`(#campaign-methane): six pieces, one per phase, from a first look at the archive to persistence, each built on the phase before. The project below is where the row ends up. The course also has a row in the [land-extremes campaign](#campaign-land-extremes) and the [ocean-surface campaign](#campaign-ocean-surface).

::::{exercise} fusionops 1.0
:label: course-engineering-capstone-project
:nonumber:
Take the fusion notebook to a 1.0 release that other projects depend on: operators with adjoints, tested, typed and documented, released by CI, deployed as a container, and maintained in the open. It is this course's cell in the [capstone bank](#course-capstone-bank) (card obs.fusion.spatiospectral).

- **Operators.** Spectral response, PSF and sampling with adjoints, on the role ladder (8, 9).
- **Tested.** Unit, numerical, adjoint, property and statistical tests (4–7), benchmarks (15).
- **Packaged.** src layout, lockfile, docs with equations, deprecations and semver (2, 3, 10–12).
- **Shipped.** CI matrix, trusted publishing, a GPU container, infrastructure as code, canary on golden scenes (13, 14, 16–18).
- **Trusted.** SBOM and signatures, a compatibility matrix, open-source files (19–21).

Deliverable: the repository at 1.0, its CI history, a release with SBOM and signature, and a fused 20 m cube over one site. Data: NASA EMIT, Sentinel-2.
::::

(course-engineering-further-reading)=
## Further reading in GeoStack

- **The docs:** the [data-engineering lens](#lens-data-engineering), the [five lenses](#lens-five-lenses) and the [application stack](#app-application-stack).
- **The whole set:** [Maths for Earth Scientists](#course-maths), [geospatial foundations](#course-geospatial), [operators](#course-operators), [numerical methods](#course-numerical-methods), [mathematical modelling](#course-modelling), [scientific ML](#course-scientific-ml), [data structures](#course-data-structures), [algorithms](#course-algorithms), [databases](#course-databases), [orchestration](#course-orchestration), **engineering**, [visualisation & communication](#course-visualisation) and [geo-apps & serving](#course-geo-apps); all of them on the [course overview](#course-hub).

:::{admonition} Sources and status
:class: dropdown
From the artifact "Engineering: writing, testing, shipping and keeping scientific code that others depend on", draft of 5 December 2026, converted on 8 December 2026.
Every section, chapter, table and sketch of the artifact is here, in the artifact's order; the chapter cards' fields keep their wording.
Changed in conversion: the stage track and chapter chips became text and cross-references; the running-example scene became an SVG file with its own light and dark colours, its maths labels set as SVG text; "How to read a chapter card" describes this page's layout; the build steps became exercises and their sketches folded solutions.
Not linked, because their pages are not on this site yet: nothing.
The sketches' library calls are unchecked against any version and nothing in them was run, as the artifact says.
The plume-watch dropdowns come from the concept docs of 9–11 December 2026, folded in on 11 December 2026 ([](#am-group-h)): Versioning, provenance and observability (`NZoeEKq2HWV8Q2t8TPxnVm`), chapter 6; ORMs and the data layer (`JCBngkqHfm8px9ztrPNDPY`), chapter 9. Each chapter of a doc became one dropdown, with its concepts, trade-offs, example, pitfall and exercise in the doc's wording; its "builds on" line and the doc's introduction, tools list and capstone were left out, and its references to other chapters became links to the dropdowns they now live in.
:::
