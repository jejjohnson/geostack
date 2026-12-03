---
title: "Five lenses on the stack"
subtitle: "GeoStack · design note · 1 December 2026"
short_title: "Five lenses"
description: "Read the stack three ways (as a numerical analyst, as a scientific-ML practitioner, and as a modeller running the modelling cycle), then by the data levels L0 to L5 and the data engineering they all stand on. Each lens has its own page; this one maps them. The five applications the stack exists for have pages of their own. In every lens each step is coloured by the shelf it lands on, the colours f"
label: "lens-five-lenses"
date: "2026-12-01"
---

+++ {"part": "abstract"}

Read the stack three ways (as a numerical analyst, as a scientific-ML practitioner, and as a modeller running the modelling cycle), then by the data levels L0 to L5 and the data engineering they all stand on. Each lens has its own page; this one maps them. The five applications the stack exists for have [pages of their own](#app-application-stack). In every lens each step is coloured by the shelf it lands on, the colours fall in the same order, and that order is the seam the layers follow.

+++

:::{figure} ../images/lenses/five_lenses/fig01.png
:label: fig-lens-five-lenses-1
:alt: Shelves
:width: 100%

Key to the colours and markers in this page's figures: the shelf each library sits on, and the badges that point to the notes.
:::

:::{figure} ../images/lenses/five_lenses/fig02.png
:label: fig-lens-five-lenses-2
:alt: Figure
:width: 100%

:::

(lens-five-lenses-trivium)=
## Trivium: what the lenses ask

The medieval arts of language as a map of the lenses, not a set of new names: grammar names things, logic reasons from them, rhetoric convinces someone else. The cards above carry the art each lens serves. Its other half, the quadrivium, maps the numerical-methods chapters and lives [on that page](#lens-numerical-methods).

:::{figure} ../images/lenses/five_lenses/fig03.png
:label: fig-lens-five-lenses-3
:alt: Read top to bottom, as the curriculum was taught. Rhetoric is dashed because it is mostly gaps.
:width: 100%

Read top to bottom, as the curriculum was taught. Rhetoric is dashed because it is mostly gaps.
:::

| Art | Asks | Here | State |
|---|---|---|---|
| **Grammar** | What is this, and where? | data levels, carriers, data engineering; the notation standard | strong every value carries its level, grid and stagger |
| **Logic** | What follows from it? | numerical methods, scientific ML, mathematical modelling | strong forward models, inference, the six-step cycle |
| **Rhetoric** | Why should anyone believe it? | evaluation and benchmarks, decisions, publishing; the applications | thin evaluation is split ([scientific-ML note 3](#lens-scientific-ml)), decisions have no home ([scientific-ML note 5](#lens-scientific-ml)), commit and publish are proposals ([data engineering](#lens-data-engineering), steps 9 and 10) |

- **Grammar comes first because information is relational.** "3.14" is not information until it is streamflow in m³/s; data says something only about a named quantity in a context (H. V. Gupta, 2017 Horton Lecture). Carriers, units and data levels are that context.
- **Rhetoric is the stack's weakest third.** It names things well and reasons about them well; showing others the result is where the open notes cluster.

(lens-five-lenses-across-the-lenses)=
## Across the lenses

The colours fall in the same order in every method lens: describe, fit, physics, assemble, orchestrate, with data entering from GeoStack. Under the three method lenses, nothing in GeoNumerics, GeoStack or GeoModels sits on the wrong shelf. Each page numbers its own notes. Numerical methods has two, both gaps (finite elements, probabilistic numerics), and marks smaller gaps on its rows. Scientific ML has seven: four on how the Core repos split, and three gaps (decisions, probabilistic solvers, and SMC and simulation-based inference). The modelling cycle's one note is the evaluation split, scientific-ML note 3 seen from the loop. The data levels place every dataset and every step on one scientific axis from L0 to L5, and data engineering is the floor the others stand on: the steps marked D are its steps, and only commit and publish are still proposals. The applications, with their own notes, are on [the application pages](#app-application-stack).

:::{admonition} Sources and status
:class: dropdown
Shelves as on the [Layer Map](../design/stack_layer_map.md) (geostack PR #331). "Inherited" marks libraries the stack uses but does not contribute to. meshax is a placeholder with no code yet. The numerical-methods curriculum takes X.-S. Yang, *Mathematical Modelling for Earth Sciences* (Dunedin Academic Press, 2008), as its starting point, with P. Hennig, M. A. Osborne and H. P. Kersting, *Probabilistic Numerics* (Cambridge University Press, 2022) for its probabilistic counterparts. The scientific-ML curriculum follows the arc of J.-A. Goulet, *Probabilistic Machine Learning for Civil Engineers* (MIT Press, 2020), the six-step cycle and the data levels from geostack's `six-step-cycle` and `data-levels` skills, and part III after O. Simeone, *Machine Learning for Engineers* (Cambridge University Press, 2022).
:::
