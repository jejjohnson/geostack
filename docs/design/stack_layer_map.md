---
title: "The GeoStack layer map: layers, imports and boundaries"
subtitle: "Design · a proposed layering of every library, the imports between them, and where each library's boundary sits"
short_title: Stack layer map
description: "A proposed layering of the GeoStack libraries (the foundations, Core, GeoNumerics, GeoStack as the geotoolz repo, GeoModels, GeoBench and GeoApps) with every import between them, the eight repos they are released from and the boundaries of each library; the kinds, the data axis, the role ladder and the vocabulary are on the kinds-and-roles page."
date: 2026-11-27
keywords:
  - layers
  - dependency graph
  - boundaries
  - functax
  - geoarray
---

+++ {"part": "abstract"}

A proposal for how the libraries of the stack layer, drawn from an import scan of every repository under `references/`. Core holds the building blocks that discretise no PDE and read no data, GeoNumerics the discretisations of geophysical PDEs and the physics they need on plain arrays, GeoStack (the geotoolz repo, which now holds the xarray packages too) the carriers and real data, GeoModels the physics, and GeoBench and GeoApps the runs and applications on top. How code is packaged, what data it sees, the role ladder and the vocabulary that place any name in the stack now have their own page, [Kinds and roles](./kinds_and_roles.md).

+++

{button}`Open the full page <./pages/stack-layer-map.html>`

**Where it sits.** This page proposes the layering that [Levels across the stack](./stack_levels.md) and the dependency graph (`docs/api/dependency_graph.md`) describe for today, and it renames the levels of the former: its L1 to L3 become pairs of kind and data, and "L" goes back to the processing levels. The full page is a self-contained document with two maps (one with every import, one without), cards for each library and tables, which opens on its own and links back here. The open questions it raises are tracked in [#122](https://github.com/jejjohnson/geostack/issues/122) (the role ladder per library) and [geotoolz#641](https://github.com/jejjohnson/geotoolz/issues/641) (geoproducts below geoops).

## TL;DR: one test per layer

- **Layers, bottom up.** The third-party foundations (JAX, lineax, optimistix, diffrax, xarray, georeader, …); **Core**, building blocks that discretise no PDE and read no data, where GeoML dissolves and three new libraries appear (functax for function approximation, integrix for integration of every kind, argminax for optimisation with uncertainty); **GeoNumerics**, geophysical maths on plain arrays, with four new libraries, all built (geophysix, diagnostix, radiomax, tracerax), and one renamed (finitevolX is now gridax); **GeoStack**, exactly the geotoolz repo, mirrored by role between observations on GeoArray and states on xarray; **GeoModels** (sesmax replacing somax, radtrax, plumax); **GeoBench** and **GeoApps**, planned.
- **Eight repos.** The libraries are released from eight repos, each a uv workspace: mathax, pipekit, inferax and pyrox in Core; one repo for GeoNumerics, since geofields, planned above geogrids, held no cluster (none of diagnostix, tracerax and radiomax imports another); geotoolz; geomodels; geobench. A repo imports only from repos below it, and a repo is split when it holds two clusters that one task rarely touches together. optax_bayes is retired into argminax. The pyrox repo has gained two packages of NumPyro distributions: pyrox-xtreme (xtremax until November 2026) and pyrox-gauss, which took the Gaussian distribution classes out of gaussx and imports gaussx, not pyrox.
- **gridax in one package, tiers per repo.** gridax (finitevolX until November 2026) shipped as one package rather than the planned gridax-core and gridax-ops: its operators are written against the array API, so they run on NumPy without JAX, and JAX sits behind an extra for the elliptic solvers and the pipekit layer. spectraldiffx keeps its own grids and does not import gridax; vertical modes, forcing and the PDE driver moved to sesmax-core, and the time steppers to `integrix.march`. meshax sits beside it as a placeholder for unstructured meshes, with no code yet. Tiers are numbered per repo: a library imports lower tiers of its own repo and anything in the repos below it.
- **Kernels down, wrappers up.** Functions and Modules live as low as their imports allow, on plain arrays; Operators on carriers live where the carriers are. A carrier never goes below GeoStack, and a config never reaches a function.
- **Kinds and roles, on their own page.** Function, Module and Operator; array, named array and carrier; the role ladder from ⓪ structures to ⑥ recipes, who works where, and the four rules are on [Kinds and roles](./kinds_and_roles.md).
- **Boundaries written down.** Each library has an "owns" and a "hands off" line, and two pairs get a section of their own: radiomax and radtrax; functax and geonnax. The third, geoarray, gridax and functax, moved with the rules to [Kinds and roles](./kinds_and_roles.md).

## On the page

1. The stack at a glance, and the interactive map of every import (today and planned)
2. Eight repos: which packages each one releases, and what it may import
3. What we build on each foundation (extends, replaces, wraps)
4. Core, reorganised (the mathax, pipekit, inferax and pyrox repos; functax, integrix, argminax)
5. GeoNumerics, GeoStack and GeoModels, reorganised (cards per library, and what moves)
6. radiomax and radtrax: where the line is
7. functax and geonnax: where the line is
8. The four library layers, and the test for each
9. Three kinds of function, three kinds of data: a pointer to [Kinds and roles](./kinds_and_roles.md)
10. Boundaries, library by library
11. Every library, today and proposed
12. Which foundations each library leans on
