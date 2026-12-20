# GeoStack

Welcome to the documentation for GeoStack.

## Overview

GeoStack is a vertically integrated, JAX-native research software stack for geophysical modeling, inference and data assimilation. We suggest you start with the [system map](system_map.md), the entry page shared by geoknowledge, geobench, GeoStack and geoapps, then the [GeoStack overview](overview.md), which covers the problem, the three organising axes, the package map and an end-to-end walkthrough. Its [reading list](overview.md#sec-reading) links every report, the GeoModels pages and the benchmarks gallery.

geostack has no package of its own. The scripts and notebooks here compose the libraries it builds on ([pipekit](https://github.com/jejjohnson/pipekit), [geotoolz](https://github.com/jejjohnson/geotoolz), which holds xrtoolz too, and [georeader](https://github.com/spaceml-org/georeader)), which are pinned as git submodules under `references/`. So any reusable code goes into those libraries.

::::{grid} 1 2 2 4

:::{card} System map
:link: system_map.md
How geoknowledge, geobench, GeoStack and geoapps fit together: the whole
tree, then each part zoomed in. The shared entry page of all four.
:::

:::{card} Overview
:link: overview.md
The map of the stack: three organising axes, the tiers, a methane
walkthrough, open questions and the plan.
:::

:::{card} Examples
:link: overview_examples.md
Code sketches for every pattern in the overview, from operators to
reproducibility artifacts.
:::

:::{card} Capability index
:link: api/capabilities.md
Every public name in the libraries GeoStack builds on. Search it before
writing new code.
:::

:::{card} GeoKnowledge
:link: https://jejjohnson.github.io/geoknowledge/
The lenses, the courses, the applications and the knowledge base, on a
site of their own.
:::
::::

## Features

- **Pixi** environment management with conda-forge packages
- **DVC** for data versioning and pipeline management
- **Hydra** + **hydra-zen** for configuration management
- **MyST** for scientific documentation
- **JupyterLab** and **Marimo** notebook environments
- **Agent-ready**: `AGENTS.md` and `CODE_REVIEW.md` for coding agents, and a [capability index](api/capabilities.md) of the libraries geostack builds on

## Getting Started

See the [Getting Started tutorial](tutorials/getting_started.md) to set up your environment.
