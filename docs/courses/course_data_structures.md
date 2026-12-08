---
title: "Data structures for scientific computing: what a geophysical pipeline holds, and why it holds it that way"
subtitle: "GeoStack · course 7 of 13 · 5 December 2026"
short_title: "7 · Data structures for scientific computing"
description: "The companion to the algorithms curriculum. Each chapter starts from what geoscience data is (functional, heavy rather than big, multiscale, full of gaps), names the structure that holds it, its operations and their cost, and says whether it survives on an accelerator. The same running example threads through all twenty-two chapters: the methane pipeline, seen this time through what it keeps in memory and on disk at every step. Chapters marked core make up a standard data-structures course with a geoscience tinge; the electives serve modellers and high-performance work. Tables, indexes in practice, catalogues and versioned stores are left for the databases course. Every chapter is tagged with the data-level transitions it serves (retrieve, grid, map, forecast, derive), and the build steps lead into the Sources benchmark cards. The course overview shows all five courses together, and the engineering course covers testing, packaging and shipping the code. The running example is the one from Maths for Earth Scientists: follow the methane in the Permian Basin, from the leak through the air and the satellite to a rate and an annual inventory. Every card is tagged with the stages it serves, and its sketch builds the structure that stage needs."
label: "course-data-structures"
date: "2026-12-05"
keywords: ["data structures", "arrays", "carriers", "data levels", "methane"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The companion to the algorithms curriculum. Each chapter starts from what geoscience data is (functional, heavy rather than big, multiscale, full of gaps), names the structure that holds it, its operations and their cost, and says whether it survives on an accelerator. The same running example threads through all twenty-two chapters: the methane pipeline, seen this time through what it keeps in memory and on disk at every step. Chapters marked core make up a standard data-structures course with a geoscience tinge; the electives serve modellers and high-performance work. Tables, indexes in practice, catalogues and versioned stores are left for the databases course. Every chapter is tagged with the data-level transitions it serves (retrieve, grid, map, forecast, derive), and the build steps lead into the Sources benchmark cards. The [course overview](#course-hub) shows all five courses together, and the [engineering course](#course-engineering) covers testing, packaging and shipping the code. The running example is the one from Maths for Earth Scientists: follow the methane in the Permian Basin, from the leak through the air and the satellite to a rate and an annual inventory. Every card is tagged with the stages it serves, and its sketch builds the structure that stage needs.

+++

(course-data-structures-running-example)=
## The running example: the whole methane data model

A methane monitoring system holds much more than plumes. Polar satellites (EMIT, Sentinel-2, TROPOMI) pass over a site every few days; geostationary ones (GOES ABI, MTG FCI) see it every few minutes. Each scene is retrieved into an enhancement map by a model with a version; plumes are cut from the map with a rate and an interval; plumes are merged into sources; sources belong to facilities, facilities to assets, assets to operators, operators to owners and parent companies, each over a span of time. Every overpass that saw nothing counts for persistence. Then come notifications to operators, their replies, and mitigation that must be verified. This course builds a structure for each of those, and the links between them.

:::{figure} ../images/course_data_structures/scene.svg
:label: fig-course-data-structures-scene
:alt: The methane data model as linked entities: polar and geostationary scenes feed retrievals, plumes and sources; sources link to facilities, assets, operators and owners; model predictions carry versions; notifications and mitigation close the loop
:width: 100%

The methane data model as linked entities: polar and geostationary scenes feed retrievals, plumes and sources; sources link to facilities, assets, operators and owners; model predictions carry versions; notifications and mitigation close the loop.
The numbered markers are the six {term}`stages <stage>` of the running example, listed below.
:::

:::{table} The six stages of the running example, and the chapters that serve each.
:label: tbl-course-data-structures-stages
| Stage | What has to be right | Chapters |
| --- | --- | --- |
| 1 · Scenes | Polar overpasses and geostationary frames every few minutes | [0](#course-data-structures-ch0), [1](#course-data-structures-ch1), [3](#course-data-structures-ch3), [4](#course-data-structures-ch4), [5](#course-data-structures-ch5), [9](#course-data-structures-ch9), [19](#course-data-structures-ch19), [20](#course-data-structures-ch20) |
| 2 · Retrieval | Enhancement maps, their inputs and model versions | [0](#course-data-structures-ch0), [1](#course-data-structures-ch1), [3](#course-data-structures-ch3), [5](#course-data-structures-ch5), [7](#course-data-structures-ch7), [19](#course-data-structures-ch19), [21](#course-data-structures-ch21) |
| 3 · Plumes | Outlines, masks, rates and their intervals | [0](#course-data-structures-ch0), [6](#course-data-structures-ch6), [8](#course-data-structures-ch8), [11](#course-data-structures-ch11), [12](#course-data-structures-ch12), [18](#course-data-structures-ch18), [21](#course-data-structures-ch21) |
| 4 · Sources and assets | Source → facility → asset, operator, owner, company | [0](#course-data-structures-ch0), [6](#course-data-structures-ch6), [8](#course-data-structures-ch8), [10](#course-data-structures-ch10), [12](#course-data-structures-ch12), [13](#course-data-structures-ch13), [15](#course-data-structures-ch15), [16](#course-data-structures-ch16), [18](#course-data-structures-ch18) |
| 5 · Persistence and models | Event histories and every model prediction, versioned | [0](#course-data-structures-ch0), [2](#course-data-structures-ch2), [17](#course-data-structures-ch17) |
| 6 · Action | Attribution, notifications and mitigation, tracked to the end | [0](#course-data-structures-ch0), [2](#course-data-structures-ch2), [13](#course-data-structures-ch13), [14](#course-data-structures-ch14), [17](#course-data-structures-ch17) |
:::

Running-example data: [UNEP Eye on Methane (MARS)](https://methanedata.unep.org) plumes, sources and notifications; the [Carbon Mapper data portal](https://data.carbonmapper.org/); NASA EMIT; Sentinel-2 and TROPOMI on Copernicus; GOES-R ABI and MTG FCI. GeoBench cards: atm.ch4.\*, obs.fusion.temporal. The methane story that began the set is told at the top of the [methane campaign](#campaign-methane).

(course-data-structures-contents)=
## Twenty-two chapters and a capstone

Read top to bottom: each chapter builds on the ones above it; choose a row to go to its chapter.

(fig-course-data-structures-contents)=
::::{div}
:class: gs-figure

<div class="gs-co-strata" aria-label="Chapters in order">
<a class="gs-co-layer gs-co-pro" href="#course-data-structures-ch0"><span class="gs-co-n">0</span><span class="gs-co-lt"><span class="gs-co-lname">Geoscience data: questions, measurements and the lifecycle</span><span class="gs-co-lshort">where, when, what; functional data; processing levels</span></span><span class="gs-co-lneeds">start here</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-data-structures-ch1"><span class="gs-co-n">1</span><span class="gs-co-lt"><span class="gs-co-lname">Memory and representation: bits, dtypes and layout</span><span class="gs-co-lshort">dtypes, strides, C and Fortran order, struct of arrays, pytrees</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-data-structures-ch2"><span class="gs-co-n">2</span><span class="gs-co-lt"><span class="gs-co-lname">Abstract data types and linear structures</span><span class="gs-co-lshort">dynamic arrays, stacks, queues, deques, ring buffers</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-data-structures-ch3"><span class="gs-co-n">3</span><span class="gs-co-lt"><span class="gs-co-lname">Multidimensional arrays</span><span class="gs-co-lshort">shape, strides, views, broadcasting, contractions</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-data-structures-ch4"><span class="gs-co-n">4</span><span class="gs-co-lt"><span class="gs-co-lname">Carriers: labelled, georeferenced and model arrays</span><span class="gs-co-lshort">the six carriers, affine transforms, CRS, conversions</span></span><span class="gs-co-lneeds">builds on 3</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-data-structures-ch5"><span class="gs-co-n">5</span><span class="gs-co-lt"><span class="gs-co-lname">Masks, missing data and quality flags</span><span class="gs-co-lshort">NaN, masked arrays, bit-packed flags, valid counts</span></span><span class="gs-co-lneeds">builds on 3</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-data-structures-ch6"><span class="gs-co-n">6</span><span class="gs-co-lt"><span class="gs-co-lname">Ragged and nested data</span><span class="gs-co-lshort">offsets and values, segment ids, padding with masks</span></span><span class="gs-co-lneeds">builds on 2, 3</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-data-structures-ch7"><span class="gs-co-n">7</span><span class="gs-co-lt"><span class="gs-co-lname">Sparse arrays and structured operators</span><span class="gs-co-lshort">COO and CSR, matrix-free, Kronecker, low rank plus diagonal</span></span><span class="gs-co-lneeds">builds on 3, 6</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-data-structures-ch8"><span class="gs-co-n">8</span><span class="gs-co-lt"><span class="gs-co-lname">Vector geometry</span><span class="gs-co-lshort">simple features, rings and holes, columnar coordinate buffers</span></span><span class="gs-co-lneeds">builds on 6</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-data-structures-ch9"><span class="gs-co-n">9</span><span class="gs-co-lt"><span class="gs-co-lname">Grids and swaths</span><span class="gs-co-lshort">regular, curvilinear and staggered grids; swath geometry</span></span><span class="gs-co-lneeds">builds on 4</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-data-structures-ch10"><span class="gs-co-n">10</span><span class="gs-co-lt"><span class="gs-co-lname">Meshes and discrete global grids</span><span class="gs-co-lshort">connectivity tables, half-edges, H3, S2, HEALPix</span></span><span class="gs-co-lneeds">builds on 8, 9</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-data-structures-ch11"><span class="gs-co-n">11</span><span class="gs-co-lt"><span class="gs-co-lname">Point clouds and particles</span><span class="gs-co-lshort">struct-of-arrays points, alive masks, cell lists</span></span><span class="gs-co-lneeds">builds on 3, 5</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-data-structures-ch12"><span class="gs-co-n">12</span><span class="gs-co-lt"><span class="gs-co-lname">Hash tables and approximate sets</span><span class="gs-co-lshort">hashing, collisions, load factor, Bloom filters, sketches</span></span><span class="gs-co-lneeds">builds on 2</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-data-structures-ch13"><span class="gs-co-n">13</span><span class="gs-co-lt"><span class="gs-co-lname">Search trees, tries and interval structures</span><span class="gs-co-lshort">balanced trees, B-trees, tries, interval, segment and Fenwick trees</span></span><span class="gs-co-lneeds">builds on 2</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-data-structures-ch14"><span class="gs-co-n">14</span><span class="gs-co-lt"><span class="gs-co-lname">Heaps and priority queues</span><span class="gs-co-lshort">binary heaps, decrease-key, bounded top-k, event queues</span></span><span class="gs-co-lneeds">builds on 2, 3</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-data-structures-ch15"><span class="gs-co-n">15</span><span class="gs-co-lt"><span class="gs-co-lname">Spatial trees and space-filling keys</span><span class="gs-co-lshort">quadtrees, k-d and ball trees, R-trees, BVHs, Morton keys</span></span><span class="gs-co-lneeds">builds on 13</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-data-structures-ch16"><span class="gs-co-n">16</span><span class="gs-co-lt"><span class="gs-co-lname">Graphs and union-find</span><span class="gs-co-lshort">adjacency, CSR, DAGs, disjoint sets</span></span><span class="gs-co-lneeds">builds on 6, 7</span></a>
<a class="gs-co-layer gs-co-int" href="#course-data-structures-ch17"><span class="gs-co-n">17</span><span class="gs-co-lt"><span class="gs-co-lname">Time indexes, intervals and event tables</span><span class="gs-co-lshort">datetimes, sorted time indexes, intervals, track tables</span></span><span class="gs-co-lneeds">builds on 4, 13</span></a>
<a class="gs-co-layer gs-co-int" href="#course-data-structures-ch18"><span class="gs-co-n">18</span><span class="gs-co-lt"><span class="gs-co-lname">Multiscale structures</span><span class="gs-co-lshort">pyramids, adaptive trees, level hierarchies, hierarchical grids</span></span><span class="gs-co-lneeds">builds on 9, 15</span></a>
<a class="gs-co-layer gs-co-par" href="#course-data-structures-ch19"><span class="gs-co-n">19</span><span class="gs-co-lt"><span class="gs-co-lname">Arrays on disk: chunked formats</span><span class="gs-co-lshort">chunk grids, codecs, shards, HDF5, NetCDF, Zarr, COG</span></span><span class="gs-co-lneeds">builds on 3, 5</span></a>
<a class="gs-co-layer gs-co-par" href="#course-data-structures-ch20"><span class="gs-co-n">20</span><span class="gs-co-lt"><span class="gs-co-lname">Distributed and device arrays</span><span class="gs-co-lshort">sharding, device meshes, halos, lazy chunked arrays</span></span><span class="gs-co-lneeds">builds on 3, 19</span></a>
<a class="gs-co-layer gs-co-par" href="#course-data-structures-ch21"><span class="gs-co-n">21</span><span class="gs-co-lt"><span class="gs-co-lname">Structures for PDE solvers</span><span class="gs-co-lshort">stencils, staggered state, connectivity, assembly, matrix-free</span></span><span class="gs-co-lneeds">builds on 7, 9, 20</span></a>
<a class="gs-co-layer gs-co-cap" href="#course-data-structures-capstone"><span class="gs-co-n">C</span><span class="gs-co-lt"><span class="gs-co-lname">the whole methane data model</span><span class="gs-co-lshort">The capstone</span></span><span class="gs-co-lneeds">builds on every chapter</span></a>
</div>

<div class="gs-legend" aria-label="Parts">
<div><span class="gs-chip gs-co-pro"></span><span class="gs-who">Part I · Foundations</span></div>
<div><span class="gs-chip gs-co-lin"></span><span class="gs-who">Part II · Arrays</span></div>
<div><span class="gs-chip gs-co-dif"></span><span class="gs-who">Part III · Geometry and discretisation</span></div>
<div><span class="gs-chip gs-co-cov"></span><span class="gs-who">Part IV · Lookup and order</span></div>
<div><span class="gs-chip gs-co-int"></span><span class="gs-who">Part V · Time and hierarchy</span></div>
<div><span class="gs-chip gs-co-par"></span><span class="gs-who">Part VI · On disk, across devices, inside solvers</span></div>
<div><span class="gs-chip gs-co-cap"></span><span class="gs-who">Capstone</span></div>
</div>

:::{div}
:class: gs-figcap
The chapters and the capstone in reading order, coloured by part; the right-hand column names the chapters each one builds on.
:::
::::

(course-data-structures-chain)=
## The chain

(fig-course-data-structures-chain)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-flow gs-co-chain

:::{div}
:class: gs-step gs-co-step gs-co-par
{span .gs-name}`Scenes on disk` {span .gs-lvl}`ch. 3, 19` {span .gs-q}`polar swaths and geostationary frames, chunked`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`Carriers with CRS and time` {span .gs-lvl}`ch. 4, 9` {span .gs-q}`swath, UTM grid, fixed full disk`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`Masks and flags` {span .gs-lvl}`ch. 5` {span .gs-q}`kept, never deleted`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`Retrievals and their versions` {span .gs-lvl}`ch. 7, 19` {span .gs-q}`enhancement maps keyed by model version`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-cov
{span .gs-name}`Plumes` {span .gs-lvl}`ch. 6, 16` {span .gs-q}`labels by union-find; pixels as offsets`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Outlines and infrastructure` {span .gs-lvl}`ch. 8` {span .gs-q}`polygons, points, lines`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-cov
{span .gs-name}`Sources` {span .gs-lvl}`ch. 10, 12, 16` {span .gs-q}`plumes merged; H3 cells`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-cov
{span .gs-name}`Facility → asset → operator → owner` {span .gs-lvl}`ch. 13, 16` {span .gs-q}`a graph with validity intervals`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-int
{span .gs-name}`Persistence` {span .gs-lvl}`ch. 17` {span .gs-q}`events and non-detections per site`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-int
{span .gs-name}`Predictions, versioned` {span .gs-lvl}`ch. 12, 17` {span .gs-q}`model, version, run, score`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-cov
{span .gs-name}`Queues` {span .gs-lvl}`ch. 14` {span .gs-q}`strongest plumes; sites to notify`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-int
{span .gs-name}`Notifications and mitigation` {span .gs-lvl}`ch. 17` {span .gs-q}`event tables to the end`
:::

<div class="gs-arrow"></div>
<div class="gs-co-handover">and once the products are made</div>
<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-comp gs-step-dashed
{span .gs-name}`Then stored and served` {span .gs-lvl}`databases, visualisation` {span .gs-q}`the same entities as tables and layers`
:::
::::

:::{div}
:class: gs-figcap
The same pipeline as the algorithms curriculum, seen through its data: each box is what the pipeline holds at that step, coloured by its part and labelled with the chapter that teaches it. The dashed box is where this course stops and the databases course begins.
The dashed box is where this course hands over.
:::
:::::

(course-data-structures-how-to-read)=
## How to read a chapter

The chain above is what the methane system holds at each step, from scenes on disk to notifications and mitigation. Each box names the chapter that teaches the structure.

Every chapter below has the same parts.

Heading line
: Whether the chapter is **core** or *elective*, its one-line gist, whether it runs on the accelerator as written (**jit**), after a fixed-shape **rewrite**, or stays on the **host**, and the {term}`stages <stage>` of the running example it serves.

Lead
: One plain paragraph on what the chapter is for.

Builds on
: The chapters to read first.

Operations, trade-offs, geoscience, ML
: What the chapter teaches, what each choice costs, and where it is used on real data and in machine learning.

The other courses, scales and transitions
: Folded: the chapters of the other courses it touches, how it changes across scales, and the data-level transitions it serves.

Pitfall
: What goes wrong on real data.

Build and sketch
: The {term}`build step` that adds the chapter's piece to the running example, and its {term}`sketch` in code, folded until you open it: a sentence defining the symbols, then a shapes header and, above each line, its equation in Unicode with its units in brackets, then its shape.
This is where the maths lives.

**core** chapters form a standard data-structures course; the rest are electives.

Every card carries operations, trade-offs, the algorithms chapters that use it, how scale shows up in it, and what the databases course will add.

(course-data-structures-trad)=
## From a traditional course to our chapters

Where each topic of a standard data-structures course lands here, with a free resource to read alongside. The last row lists the chapters with no counterpart in a traditional course: they are what geoscience data adds.

:::{table} From a traditional course to our chapters.
:label: tbl-course-data-structures-trad
| Traditional topic | Here | Free resource |
| --- | --- | --- |
| Memory, bits and floating point | [1](#course-data-structures-ch1) | [Drepper, What every programmer should know about memory](https://akkadia.org/drepper/cpumemory.pdf) |
| Arrays, stacks, queues and amortised growth | [2](#course-data-structures-ch2) | [Morin, Open Data Structures](https://opendatastructures.org/) |
| Multidimensional arrays and strides | [3](#course-data-structures-ch3) | [Harris et al., Array programming with NumPy (Nature, 2020)](https://www.nature.com/articles/s41586-020-2649-2) |
| Sparse matrices | [7](#course-data-structures-ch7) | [MIT 18.335J Introduction to Numerical Methods](https://ocw.mit.edu/courses/18-335j-introduction-to-numerical-methods-spring-2019/) |
| Geometric representations | [8](#course-data-structures-ch8) | [MIT 6.838 Computational Geometry](https://groups.csail.mit.edu/graphics/classes/6.838/F01/homepage.html) |
| Hash tables and Bloom filters | [12](#course-data-structures-ch12) | [Sedgewick and Wayne, Algorithms, 4th edition](https://algs4.cs.princeton.edu/) |
| Search trees, tries and interval trees | [13](#course-data-structures-ch13) | [Sedgewick and Wayne, Algorithms, 4th edition](https://algs4.cs.princeton.edu/) |
| Heaps and priority queues | [14](#course-data-structures-ch14) | [MIT 6.006 Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/) |
| k-d trees and spatial indexes | [15](#course-data-structures-ch15) | [MIT 6.838 Computational Geometry](https://groups.csail.mit.edu/graphics/classes/6.838/F01/homepage.html) |
| Graphs and union-find | [16](#course-data-structures-ch16) | [Sedgewick and Wayne, Algorithms, 4th edition](https://algs4.cs.princeton.edu/) |
| Disk-based structures and chunked storage | [19](#course-data-structures-ch19) | [CMU 15-445 Database Systems](https://15445.courses.cs.cmu.edu/) |
| Labelled arrays, masks, ragged data, grids, meshes, particles, time indexes, pyramids, device arrays, PDE structures | none: geoscience-specific |  |
:::

(course-data-structures-code-conventions)=
## Code conventions

Each card's sketch is its build step on Permian data: a paragraph defining every symbol, a shapes header, then above each line the equation it computes in Unicode with its units in brackets, as in `# m_p = ΔΩ_p A_p [kg]`, and the shape it produces. Library calls use the public APIs of the packages imported below, unchecked against any version; helpers the sketches name but do not define are left for the student to write. No GeoStack name is used and nothing has been run. `[–]` marks a dimensionless quantity.

```{code-block} python
:caption: The imports every sketch assumes.
import graphlib
import heapq
from collections import Counter, defaultdict
from dataclasses import dataclass

import einx
import h3
import healpy as hp
import jax
import jax.numpy as jnp
import lineax as lx
import numpy as np
import pandas as pd
import shapely
import xarray as xr
import zarr
from affine import Affine
from intervaltree import Interval, IntervalTree
from jax.experimental.shard_map import shard_map
from jax.sharding import NamedSharding, PartitionSpec as P
from pybloom_live import BloomFilter
from scipy import sparse, spatial
from scipy.spatial import cKDTree
```

(course-data-structures-carriers)=
## Carriers and conversions

The carriers that flow between the steps of the GeoStack pipeline, as the [data-engineering lens](#lens-data-engineering) defines them, and the conversions between them. The conversions form the jit boundary: compiled code sees plain arrays and pytrees, never xarray. Chapter 4 teaches them; orchestration chapter 2 runs across the boundary.

:::{table} The carriers.
:label: tbl-course-data-structures-carriers-1
| Carrier | Answers | Library | Held in |
| --- | --- | --- | --- |
| **Plain array** | Shape only | `NumPy, JAX` | Every kernel, once unwrapped |
| **DimArray** | Which axis is which | `pipekit-array` | Scientific ML and inverse problems, ensembles, off-grid work |
| **GeoArray, GeoSwath, GeoPoints** | Where on Earth each value sits | `geotoolz-array (geoarray)` | Pipeline steps 4 to 8, remote sensing, sources |
| **CField** | Where in the cell each value sits | `gridax` | Discretisation, model states |
| **Pytree** | What the solver sees | `Equinox modules` | Model states, assimilation control vectors, parameters that grad reaches |
| **xarray DataArray, Dataset, DataTree** | Which value at which coordinate, lazily and on disk | `xarray, xrtoolz` | L3 to L5 products, files in and out; never inside jit |
:::

:::{table} The conversions between carriers.
:label: tbl-course-data-structures-carriers-2
| Conversion | Does | Module |
| --- | --- | --- |
| `to_xarray, from_xarray` | A carrier to and from a DataArray (grids, swaths) or Dataset (points) | `geoarray.interop.xarray` |
| `to_dataset, from_dataset, to_datatree, from_datatree` | Carriers on one grid to a Dataset, on several grids to a DataTree | `geoarray.interop.xarray` |
| `from_georeader, to_georeader` | georeader GeoTensor objects in and out without copying | `geoarray.interop.georeader` |
| `GeoArray ↔ A-grid CField` | Bridges where on Earth and where in the cell | `geoarray, gridax` |
| `load_xarray, load_raster` | Catalogue rows to an xarray Dataset or a mosaicked GeoArray | `geocatalog.load` |
:::

(course-data-structures-part-1)=
## Part I · Foundations

What geoscience data is for and how it moves through processing levels, then the bits and layouts that hold it, then the linear structures (dynamic arrays, stacks, queues, ring buffers) that every later chapter is built from.

(course-data-structures-ch0)=
### 0 · Geoscience data: questions, measurements and the lifecycle

**Core** · where, when, what; functional data; processing levels · stages 1 · Scenes, 2 · Retrieval, 3 · Plumes, 4 · Sources and assets, 5 · Persistence and models, 6 · Action

A thermometer answers where, when and what: this place, this time, this many degrees. Every geoscience question (how much, why, who emitted it) is answered by combining many such measurements with models, and every structure in this course is a way of holding them.

Builds on
: nothing: start here

Operations
: Not a structure but the frame: what is measured (where, when, what), what it answers (how much, why, who), and in what context (a region, a point of interest, a label). Observations, simulations, analyses (observations combined with a model), reanalyses (one analysis system run consistently over decades) and forecasts. The five recurring transitions between levels (retrieve, grid, map, forecast, derive) tag every chapter of all four courses.

Trade-offs
: Heavy, not big: geoscience data is multidimensional, multiscale and multimodal, but often has few independent samples (one Earth, a handful of ensembles), so structure matters more than raw throughput.

Geoscience
: The methane data climbs every level: radiances of polar and geostationary scenes (L1), enhancement maps (L2), plumes and rates (L3–L4), sources, persistency and totals (L5), then attribution, notifications and mitigation that act on them.

ML
: Most ML datasets are independent samples; geoscience datasets are a few correlated fields, which is why splits, leakage and structure-aware batching matter.

:::{dropdown} The other courses, scales and transitions
Algorithms
: every chapter

Across scales
: Every measurement has a support, the footprint and duration it averages over; level and resolution travel together.

Transitions
: all five
:::

:::{caution} Pitfall
Comparing an L2 enhancement with an L3 rate; calling an analysis an observation; forgetting that a reanalysis changes with its version.
:::

::::{exercise} Build
:label: course-data-structures-build-0
:nonumber:
Draw the methane data model from scene to mitigation, mark each entity's processing level, and list what each level must keep about the one below.
::::

::::{solution} course-data-structures-build-0
:class: dropdown
Write down, for each product of the Permian methane pipeline, its level, what it measures, the question it answers and the context it needs. $y$ is a measurement, $f$ the physics that produced it from the state $x$ at time $t$ with parameters $\theta$, and $\varepsilon$ the noise.

```python
# Shapes: one record per processing level, L1 to L4

# y = f(x, t; θ) + ε: each product records what it measures and for what question
# → class
@dataclass(frozen=True)
class Product:
    level: int
    quantity: str
    units: str
    question: str
    context: tuple[str, ...]


# L1: y, the radiance the sensor saw   [µW cm⁻² sr⁻¹ nm⁻¹]
# → Product
radiance = Product(
    1, "radiance", "µW cm⁻² sr⁻¹ nm⁻¹", "what did the sensor see?", ("granule",)
)

# L2: ΔΩ, the methane column above background   [kg m⁻²]
# → Product
enhancement = Product(
    2, "column enhancement", "kg m⁻²", "is there extra methane?", ("scene",)
)

# L3: Q, one plume's emission rate   [kg h⁻¹]
# → Product
rate = Product(
    3, "emission rate", "kg h⁻¹", "how much is leaking?", ("facility", "wind")
)

# L4: E = Σ over a year, the basin inventory   [t yr⁻¹]
# → Product
inventory = Product(
    4, "annual emissions", "t yr⁻¹", "what does the basin emit?", ("basin", "P_d")
)
```
::::

(course-data-structures-ch1)=
### 1 · Memory and representation: bits, dtypes and layout

**Core** · dtypes, strides, C and Fortran order, struct of arrays, pytrees · stages 1 · Scenes, 2 · Retrieval · accelerator: **jit**

Memory is one very long street of numbered houses. A float32 takes four houses, a 3-D array is a rule for which house holds which pixel, and the computer fetches whole blocks of the street at once, so neighbours on the street are cheap and neighbours on the map may not be.

Builds on
: [0 · Geoscience data: questions, measurements and the lifecycle](#course-data-structures-ch0)

Operations
: dtypes (integers, floats, booleans, datetimes); integers packed with a scale and an offset; endianness; C and Fortran order, strides and contiguity; array of structs versus struct of arrays; alignment and cache lines; the memory hierarchy from registers to object storage; pytrees and immutability in JAX.

Trade-offs
: Struct of arrays vectorises and compresses; array of structs keeps a record together. float32 halves memory and bandwidth at the price of the precision issues in algorithms chapter 1.

Geoscience
: Sentinel-2 reflectance as uint16 with scale and offset; GOES ABI radiances as packed integers every 5 minutes; a plume table far faster as one array per field than as a list of records.

ML
: bfloat16 and mixed precision; model parameters as pytrees; data loaders that pin host memory for fast transfer.

:::{dropdown} The other courses, scales and transitions
Algorithms
: [0 · Cost models](#course-algorithms-ch0); [1 · Quantities](#course-algorithms-ch1); [24 · Parallel and streaming algorithms](#course-algorithms-ch24)

Across scales
: Precision is a scale too: float16 cannot resolve the small variations some fields carry.

Transitions
: all five
:::

:::{caution} Pitfall
Forgetting the scale and offset, or the offset change between processing baselines; integer overflow when summing uint16; transposes that copy silently.
:::

::::{exercise} Build
:label: course-data-structures-build-1
:nonumber:
Unpack an L2A tile from uint16 to float32 reflectance, and time a per-pixel spectral operation in (band, y, x) and in (y, x, band) order.
::::

::::{solution} course-data-structures-build-1
:class: dropdown
Turn a Sentinel-2 tile over the Permian from stored integers into reflectance, and see how memory layout changes the speed of a per-pixel band ratio. DN is a stored digital number, $\rho$ a reflectance and $s_k$ the stride, in bytes, of axis $k$.

```python
# Shapes: N_b = 13 bands; H × W = 5,490 × 5,490 pixels, one Sentinel-2 tile at 20 m

# ρ = (DN + offset) / 10,000, offset = −1,000 since baseline 04.00   [–]
# (N_b, H, W) uint16 → (N_b, H, W) float32
reflectance = (digital_numbers.astype(np.float32) - 1000.0) / 10000.0

# bytes: 2 N_b H W as uint16, 4 N_b H W as float32   [B]
# → ()
bytes_float32 = reflectance.nbytes

# offset(b, i, j) = b s_b + i s_i + j s_j; band-first strides (4 H W, 4 W, 4)   [B]
# (N_b, H, W) → (3,)
strides_band_first = reflectance.strides

# the same values pixel-first: strides (4 W N_b, 4 N_b, 4)   [B]
# (N_b, H, W) → (H, W, N_b)
pixel_first = np.ascontiguousarray(einx.rearrange("b h w -> h w b", reflectance))

# r_p = ρ_{B12, p} / ρ_{B11, p}, timed band-first   [s]
# (N_b, H, W) → ()
seconds_band_first = time_call(band_ratio, reflectance, axis=0)

# the same, timed pixel-first   [s]
# (H, W, N_b) → ()
seconds_pixel_first = time_call(band_ratio, pixel_first, axis=-1)
```
::::

(course-data-structures-ch2)=
### 2 · Abstract data types and linear structures

**Core** · dynamic arrays, stacks, queues, deques, ring buffers · stages 5 · Persistence and models, 6 · Action · accelerator: **host**

A queue at a bakery and a stack of plates hold the same things but hand them back in different orders. An abstract data type is that promise about order and access; an implementation is how it keeps the promise.

Builds on
: [1 · Memory and representation: bits, dtypes and layout](#course-data-structures-ch1)

Operations
: abstract data types (sequence, set, map, queue, priority queue) versus their implementations; dynamic arrays and amortised growth; linked lists, and why scientific code rarely uses them; stacks, queues and double-ended queues; ring buffers; iterators and generators for streams.

Trade-offs
: Contiguous arrays beat linked lists on modern hardware except for frequent insertion in the middle; preallocate when the size is known, grow geometrically when it is not.

Geoscience
: A ring buffer of a source's last 30 overpasses for a rolling persistency score; a stack for flood-filling a plume mask; a queue of notifications awaiting reply.

ML
: Replay buffers are ring buffers; data loaders are queues; stacks implement depth-first walks of computation graphs.

:::{dropdown} The other courses, scales and transitions
Algorithms
: [6 · Rasters](#course-algorithms-ch6); [7 · Graphs](#course-algorithms-ch7); [10 · Irregular time](#course-algorithms-ch10); [16 · Choosing what to observe](#course-algorithms-ch16)

Across scales
: A ring buffer is a moving window, the time scale of the statistic it serves.

Transitions
: derive
:::

:::{caution} Pitfall
Appending to a list in a hot loop instead of preallocating; a list used as a queue, where popping the front costs linear time.
:::

::::{exercise} Build
:label: course-data-structures-build-2
:nonumber:
Keep each source's last 30 rates in a ring buffer with a rolling median, and flood-fill one plume with an explicit stack.
::::

::::{solution} course-data-structures-build-2
:class: dropdown
Keep each Permian source's last 30 rates in a ring buffer, and fill one plume's pixels with an explicit stack. w is the ring's length and head the next slot to write.

```python
# Shapes: N_s sources; w = 30 rates per ring; H × W pixels

# ring buffer: slot(k) = (head + k) mod w, constant-time append   [kg h⁻¹]
# → (N_s, w)
recent_rates = np.full((n_sources, 30), np.nan)

# write each source's new rate at its head   [kg h⁻¹]
# (N_s,) → (N_s, w)
recent_rates[np.arange(n_sources), head] = new_rates

# advance: head ← (head + 1) mod w
# (N_s,) → (N_s,)
head = (head + 1) % 30

# rolling median over the ring, ignoring empty slots   [kg h⁻¹]
# (N_s, w) → (N_s,)
rolling_median = np.nanmedian(recent_rates, axis=1)

# flood fill with an explicit stack: pop p, push its unvisited plume neighbours
# (H, W) bool, (2,) → (H, W) bool
stack = [seed_pixel]
filled = np.zeros_like(plume_mask)
while stack:
    i, j = stack.pop()
    if plume_mask[i, j] and not filled[i, j]:
        filled[i, j] = True
        stack.extend(neighbours_4(i, j, plume_mask.shape))
```
::::

(course-data-structures-part-2)=
## Part II · Arrays

Most geoscience computation runs on arrays. This part builds them up: plain multidimensional arrays, then labels and georeferencing, then what is missing, then rows of different lengths, then arrays that are mostly empty or never formed at all.

(course-data-structures-ch3)=
### 3 · Multidimensional arrays

**Core** · shape, strides, views, broadcasting, contractions · stages 1 · Scenes, 2 · Retrieval · accelerator: **jit**

A scene is a stack of photographs, one per band, and a time series of scenes is a stack of stacks. An array is the rule for finding any pixel in that stack without searching for it.

Builds on
: [1 · Memory and representation: bits, dtypes and layout](#course-data-structures-ch1)

Operations
: shape, rank and dtype; indexing and slicing; views versus copies; broadcasting; reductions along axes; reshaping and transposition; named contractions (einsum, einx); chunked arrays as arrays of arrays.

Trade-offs
: Views are free and copies are not; a reduction along the contiguous axis is fast and along a strided one slow; one large array beats many small ones until it no longer fits in memory.

Geoscience
: An EMIT scene is (band, y, x); a GOES ABI sequence (time, band, y, x) every 5 minutes; the matched filter contracts the band axis.

ML
: Every tensor framework; batch, channel and spatial axes; attention written as einsum.

:::{dropdown} The other courses, scales and transitions
Algorithms
: [4 · Ordering and selection](#course-algorithms-ch4); [6 · Rasters](#course-algorithms-ch6); [18 · Multiscale II](#course-algorithms-ch18); [19 · Iterative solvers](#course-algorithms-ch19); [24 · Parallel and streaming algorithms](#course-algorithms-ch24)

Across scales
: Chunks are a coarse grid laid over the fine one.

Transitions
: retrieve, grid
:::

:::{caution} Pitfall
Writing into a view changes the original; broadcasting that aligns the wrong axes; an accidental copy of a large cube.
:::

::::{exercise} Build
:label: course-data-structures-build-3
:nonumber:
Stack 40 scenes into one (time, band, y, x) array and apply the matched filter to all of them in one contraction, checking that no copy is made.
::::

::::{solution} course-data-structures-build-3
:class: dropdown
Stack 40 Permian scenes into one array and score them all with one contraction. $y$ is radiance, $\mu$ and $\Sigma$ the background mean and covariance, $t$ methane's target signature and $w$ the matched-filter weights.

```python
# Shapes: T = 40 scenes; N_b = 285 bands; H × W pixels

# stack T scenes: one contiguous (T, N_b, H, W) array   [µW cm⁻² sr⁻¹ nm⁻¹]
# T × (N_b, H, W) → (T, N_b, H, W)
cube = np.stack(scenes)

# matched-filter weights w = Σ⁻¹ t / (tᵀ Σ⁻¹ t)   [(µW cm⁻² sr⁻¹ nm⁻¹)⁻¹ ppm m]
# (N_b, N_b), (N_b,) → (N_b,)
weights = filter_weights(background_cov, target)

# α̂_{t,i,j} = Σ_b w_b (y_{t,b,i,j} − μ_b), all scenes in one contraction   [ppm m]
# (T, N_b, H, W), (N_b,) → (T, H, W)
scores = einx.dot("t b h w, b -> t h w", cube - background_mean[:, None, None], weights)

# a view, not a copy: shares memory with cube
# (T, N_b, H, W) → (N_b, H, W)
first_scene = cube[0]

# check: no copy was made
# → bool
assert np.shares_memory(first_scene, cube)
```
::::

(course-data-structures-ch4)=
### 4 · Carriers: labelled, georeferenced and model arrays

**Core** · the six carriers, affine transforms, CRS, conversions · stages 1 · Scenes · accelerator: **rewrite**

A bare array knows pixel (812, 3040); a scientist needs 51.2° N, 0.4° E, 4 December at 10:34. Labels and coordinates turn positions in memory into positions on Earth.

Builds on
: [3 · Multidimensional arrays](#course-data-structures-ch3)

Operations
: a carrier is an array plus the names that keep it from being misread; the six carriers of the GeoStack docs, each answering one question: a plain array (shape only), DimArray (which axis is which), GeoArray, GeoSwath and GeoPoints (where on Earth each value sits), CField (where in the grid cell a value sits, chapter 9), the pytree (what the solver sees, chapter 21) and xarray (which value at which coordinate, lazily and on disk, never inside jit); named dimensions and coordinates; affine geotransforms and coordinate reference systems; metadata; the conversions between carriers, which form the jit boundary (table below the chapters).

Trade-offs
: Labels make code safe and readable but cost alignment checks; a regular grid needs only an affine transform, a swath needs coordinate arrays as large as its data; under jit, keep labels static and arrays dynamic.

Geoscience
: Each sensor's carrier: EMIT and TROPOMI as swaths with per-pixel latitude and longitude, Sentinel-2 as a UTM grid, GOES and MTG as fixed-grid full disks, each with its CRS and time.

ML
: Named tensors; coordinate-aware networks that take positions as inputs; misaligned labels as a silent source of label noise.

:::{dropdown} The other courses, scales and transitions
Algorithms
: [2 · Scale and resolution](#course-algorithms-ch2); [10 · Irregular time](#course-algorithms-ch10); [14 · Collocation](#course-algorithms-ch14); [21 · Interpolation](#course-algorithms-ch21)

Across scales
: A transform's pixel size is the scale of every operation on the array.

Transitions
: grid, map
:::

:::{caution} Pitfall
Pixel centres versus pixel corners, half a pixel of error; a north-up transform with a positive y step; float labels that look equal and are not.
:::

::::{exercise} Build
:label: course-data-structures-build-4
:nonumber:
Load one EMIT swath, one Sentinel-2 tile and one GOES frame over the same site as carriers, each with CRS and time.
::::

::::{solution} course-data-structures-build-4
:class: dropdown
One site seen by three sensors, each in its own geometry: a swath, a UTM grid and a geostationary fixed grid.

```python
# Shapes: EMIT swath N_row × N_col × N_b; S2 tile H × W; GOES frame N_y × N_x

# EMIT: a swath, with latitude and longitude per pixel   [°]
# (N_row, N_col, N_b) → DataArray["row col band"]
emit = xr.open_dataset("emit_l1b_rad.nc", group="reflectance")
emit = emit.assign_coords(lat=(("row", "col"), lat), lon=(("row", "col"), lon))

# Sentinel-2: a UTM grid with an affine transform and CRS   [m]
s2 = rioxarray.open_rasterio("s2_t13sgr_b12.tif")

# GOES ABI: a fixed grid of scan angles on the full disk, every 5 minutes   [rad]
goes = xr.open_dataset("OR_ABI-L1b-RadF-M6C16_G16.nc")
goes_crs = goes.goes_imager_projection

# one site in all three: nearest pixel in each geometry, with its time
site = dict(lon=-103.8, lat=31.9)
samples = [nearest(emit, **site), nearest(s2, **site), nearest(goes, **site)]
```
::::

(course-data-structures-ch5)=
### 5 · Masks, missing data and quality flags

**Core** · NaN, masked arrays, bit-packed flags, valid counts · stages 1 · Scenes, 2 · Retrieval · accelerator: **jit**

A cloud does not make a pixel zero; it makes it unknown. Masks record what is unknown, and quality flags pack a dozen yes-or-no facts about each pixel into one small integer.

Builds on
: [3 · Multidimensional arrays](#course-data-structures-ch3)

Operations
: NaN and how it propagates; fill values; boolean masks and masked arrays; valid counts kept beside means; bit-packed quality flags and bitsets; classification layers; run-length encoded masks.

Trade-offs
: NaN is free to carry but impossible in integers and poisonous in reductions; a boolean mask costs a byte per pixel, a bitset an eighth of that; fill values are compact and easy to sum by accident.

Geoscience
: Sentinel-2's scene classification, TROPOMI's `qa_value` and the geostationary cloud mask gate every retrieval; the pipeline keeps flags, not deletions.

ML
: Attention and padding masks; loss masks over missing labels; masked autoencoders learn from what is hidden.

:::{dropdown} The other courses, scales and transitions
Algorithms
: [1 · Quantities](#course-algorithms-ch1); [4 · Ordering and selection](#course-algorithms-ch4); [6 · Rasters](#course-algorithms-ch6); [13 · Spectral algorithms](#course-algorithms-ch13)

Across scales
: A mask at 20 m and one at 60 m disagree; coarsening a mask needs a rule: any, all, or a fraction.

Transitions
: retrieve
:::

:::{caution} Pitfall
NaN cannot live in an integer array; a masked mean that divides by every pixel; a quality-bit layout that changes between product versions.
:::

::::{exercise} Build
:label: course-data-structures-build-5
:nonumber:
Decode the cloud and quality bits into masks, and recompute every background statistic with its valid-pixel count kept beside it.
::::

::::{solution} course-data-structures-build-5
:class: dropdown
Decode the quality bits into masks, and keep the count of valid pixels beside every statistic. $q$ is the 16-bit quality word and $b$ a bit position; $\mu_b$ is the background mean of band $b$ over the $n$ valid pixels.

```python
# Shapes: H × W pixels; N_b bands; 16-bit quality word per pixel

# flag_b(q) = ⌊q / 2ᵇ⌋ mod 2; bit 3 = cloud   [–]
# (H, W) uint16 → (H, W) bool
cloud = ((quality >> 3) & 1).astype(bool)

# bit 4 = cloud shadow   [–]
# (H, W) uint16 → (H, W) bool
shadow = ((quality >> 4) & 1).astype(bool)

# valid = ¬cloud ∧ ¬shadow ∧ (y ≠ fill)   [–]
# (H, W), (H, W), (N_b, H, W) → (H, W) bool
valid = ~cloud & ~shadow & np.all(radiance != fill_value, axis=0)

# n = Σ_p valid_p, kept beside every statistic   [count]
# (H, W) → ()
n_valid = valid.sum()

# μ_b = (1 / n) Σ_{p valid} y_{b,p}   [µW cm⁻² sr⁻¹ nm⁻¹]
# (N_b, H, W), (H, W) → (N_b,)
background_mean = einx.sum("b [h w]", radiance * valid) / n_valid
```
::::

(course-data-structures-ch6)=
### 6 · Ragged and nested data

**Core** · offsets and values, segment ids, padding with masks · stages 3 · Plumes, 4 · Sources and assets · accelerator: **rewrite**

Argo floats dive to different depths, so each profile has its own number of levels; plumes have different numbers of pixels. Ragged data is a list of lists stored without wasting space on padding.

Builds on
: [2 · Abstract data types and linear structures](#course-data-structures-ch2); [3 · Multidimensional arrays](#course-data-structures-ch3)

Operations
: offsets plus values; segment ids; padding plus a mask; nested lists and record arrays; jagged arrays (Awkward Array, GeoArrow); the contiguous ragged representation of the CF conventions.

Trade-offs
: Offsets are compact and fast, but fixed-shape compiled code cannot use them directly; padding to the longest row jits but can waste most of the memory; bucketing rows by length pads less.

Geoscience
: Each plume's list of pixels; each source's list of plumes; each facility's assets; notification threads of different lengths.

ML
: Variable-length sequences padded and masked for transformers; graph batches as concatenated nodes with segment ids.

:::{dropdown} The other courses, scales and transitions
Algorithms
: [5 · Spatial search](#course-algorithms-ch5); [7 · Graphs](#course-algorithms-ch7); [9 · Clustering](#course-algorithms-ch9); [15 · Tracking](#course-algorithms-ch15)

Across scales
: Offsets nest: points in rings in polygons in multipolygons is a hierarchy of ragged levels.

Transitions
: derive
:::

:::{caution} Pitfall
Offsets that no longer match the values after a filter; padding a long-tailed distribution to its longest row wastes most of the memory.
:::

::::{exercise} Build
:label: course-data-structures-build-6
:nonumber:
Store each plume's pixels, each source's plumes and each facility's assets as offset arrays.
::::

::::{solution} course-data-structures-build-6
:class: dropdown
Ragged data as offset arrays: pixels per plume, plumes per source, assets per facility.

```python
# Shapes: N_p plumes; N_px pixels in total; N_s sources; N_f facilities

# pixels of each plume in one buffer with offsets: plume i owns pix[off[i]:off[i+1]]
# (N_px,), (N_p + 1,)
pixel_offsets = np.concatenate([[0], np.cumsum(pixels_per_plume)])
plume_pixels = np.concatenate(pixel_lists)

# plumes of each source and assets of each facility, the same way
source_offsets = np.concatenate([[0], np.cumsum(plumes_per_source)])
asset_offsets = np.concatenate([[0], np.cumsum(assets_per_facility)])


# all pixels of plume i: O(1) slice, no Python lists   [–]
def pixels_of(i):
    return plume_pixels[pixel_offsets[i] : pixel_offsets[i + 1]]
```
::::

(course-data-structures-ch7)=
### 7 · Sparse arrays and structured operators

**Core** · COO and CSR, matrix-free, Kronecker, low rank plus diagonal · stages 2 · Retrieval · accelerator: **jit**

Most pairs in a model never meet: a grid cell only talks to its neighbours, an observation only sees a few cells. Sparse storage keeps the meetings and drops the silence; structured operators go further and keep only the rule.

Builds on
: [3 · Multidimensional arrays](#course-data-structures-ch3); [6 · Ragged and nested data](#course-data-structures-ch6)

Operations
: COO, CSR, CSC, block-sparse and diagonal formats; sparse matrix–vector products; assembly from triplets; matrix-free operators that only know how to apply themselves; structured matrices (diagonal, banded, Toeplitz, Kronecker, low rank plus diagonal) as data structures.

Trade-offs
: COO to build, CSR to multiply; on accelerators dense wins above a few per cent fill; a structured operator stores almost nothing and solves fast, but only while its structure holds.

Geoscience
: The observation operator from a model grid to swath pixels is sparse; the background covariance is diagonal plus low rank, never formed.

ML
: Sparse attention patterns; low-rank adapters; Kronecker-factored curvature; structured kernels in Gaussian processes.

:::{dropdown} The other courses, scales and transitions
Algorithms
: [1 · Quantities](#course-algorithms-ch1); [14 · Collocation](#course-algorithms-ch14); [19 · Iterative solvers](#course-algorithms-ch19); [23 · Sketching](#course-algorithms-ch23)

Across scales
: Hierarchical matrices compress far-field blocks, a multiscale structured operator.

Transitions
: retrieve, forecast
:::

:::{caution} Pitfall
Building CSR by repeated insertion; sparse formats on accelerators that lose to dense at moderate fill; a low-rank update that loses positive definiteness to round-off.
:::

::::{exercise} Build
:label: course-data-structures-build-7
:nonumber:
Build the regridding weights as a sparse matrix once and hold the background covariance as low rank plus diagonal; compare memory with the dense versions.
::::

::::{solution} course-data-structures-build-7
:class: dropdown
Hold the regridding as a sparse matrix and the background covariance as an operator that is never formed. $W_{gp}$ is the share of pixel $p$ in cell $g$; $\Sigma = D + U U^\top$ with $D$ diagonal noise and $U$ a rank-$r$ factor.

```python
# Shapes: N_p source pixels; N_g target cells; N_b bands; r = 20 rank

# W_gp = share of pixel p in cell g; about 4 nonzeros per row   [–]
# triplets → (N_g, N_p) sparse CSR
regrid = sparse.csr_matrix(
    (shares, (cell_index, pixel_index)), shape=(n_cells, n_pixels)
)

# q = W m, a sparse matrix–vector product   [kg]
# (N_g, N_p), (N_p,) → (N_g,)
cell_mass = regrid @ pixel_mass

# memory: 12 nnz for CSR against 8 N_g N_p dense   [B]
# → ()
bytes_sparse = regrid.data.nbytes + regrid.indices.nbytes + regrid.indptr.nbytes

# Σ = D + U Uᵀ, never formed   [(µW cm⁻² sr⁻¹ nm⁻¹)²]
# (N_b,), (N_b, r) → (N_b, N_b) operator
covariance = lx.DiagonalLinearOperator(noise_var) + lx.MatrixLinearOperator(
    factor
) @ lx.MatrixLinearOperator(factor.T)

# Σ⁻¹ t by an iterative solve on the operator   [(µW cm⁻² sr⁻¹ nm⁻¹)⁻¹ ppm m]
# (N_b, N_b) operator, (N_b,) → (N_b,)
whitened_target = lx.linear_solve(covariance, target, solver=lx.CG(1e-6, 1e-6)).value
```
::::

(course-data-structures-part-3)=
## Part III · Geometry and discretisation

How the Earth is cut into pieces a computer can hold: shapes as vertices, grids and swaths, meshes and global grids, and clouds of points with no grid at all.

(course-data-structures-ch8)=
### 8 · Vector geometry

**Core** · simple features, rings and holes, columnar coordinate buffers · stages 3 · Plumes, 4 · Sources and assets · accelerator: **host**

A facility is a point, a pipeline a line, a basin a polygon, a country with islands a multipolygon. Vector geometry stores the shapes themselves, as vertices in order, instead of the pixels they cover.

Builds on
: [6 · Ragged and nested data](#course-data-structures-ch6)

Operations
: the Simple Features model (point, line string, polygon, multi-geometries, collections); rings, winding order and holes; bounding boxes; validity rules; well-known text and binary; columnar coordinate buffers with offsets (GeoArrow); geometry on the sphere versus the plane; topology versus geometry.

Trade-offs
: One object per geometry is easy and slow; columnar buffers are fast and need offsets; planar geometry is simple and wrong over long distances; snapping to a grid makes topology robust but moves vertices.

Geoscience
: Plume outlines as polygons with holes; facility points, pipeline lines, lease polygons and asset footprints.

ML
: Polygon outputs of instance segmentation; point-set networks on vertices.

:::{dropdown} The other courses, scales and transitions
Algorithms
: [8 · Geometry](#course-algorithms-ch8); [14 · Collocation](#course-algorithms-ch14)

Across scales
: One simplified geometry per zoom level, with topology that must survive the simplification.

Transitions
: derive
:::

:::{caution} Pitfall
Self-intersecting rings; wrong winding order; polygons that cross the antimeridian; areas computed in degrees.
:::

::::{exercise} Build
:label: course-data-structures-build-8
:nonumber:
Turn each plume mask into a polygon with holes, check validity, and store all outlines as one coordinate buffer with offsets.
::::

::::{solution} course-data-structures-build-8
:class: dropdown
Turn each Permian plume mask into a valid polygon, and keep all outlines in one coordinate buffer. A ring is a closed line of vertices; a polygon has one exterior ring and any number of holes.

```python
# Shapes: H × W mask; N_c plumes; N_v vertices in all outlines; N_r rings

# outline: exterior ring and holes traced from the mask's pixel edges   [m]
# (H, W) bool → list of polygons
outlines = [
    shapely.Polygon(ring_coords[0], ring_coords[1:])
    for ring_coords in trace_rings(cleaned_mask, transform)
]

# valid: rings closed, no self-crossing, holes inside the exterior   [–]
# list → (N_c,) bool
is_valid = shapely.is_valid(outlines)

# repair the invalid ones by buffering by zero
# list → list
outlines = [o if ok else o.buffer(0) for o, ok in zip(outlines, is_valid)]

# one coordinate buffer for all vertices   [m]
# list → (N_v, 2)
coords = shapely.get_coordinates(outlines)

# ring offsets: ring k is coords[o_k : o_{k+1}]   [index]
# list → (N_r + 1,)
ring_offsets = ring_offsets_of(outlines)
```
::::

(course-data-structures-ch9)=
### 9 · Grids and swaths

**Core** · regular, curvilinear and staggered grids; swath geometry · stages 1 · Scenes · accelerator: **jit**

A grid is a chessboard laid over the Earth: regular, rotated, stretched to follow a coast, or staggered so that winds sit on the edges and temperatures in the middle. A swath is what a satellite actually sees: a strip whose pixels follow the orbit, not the map.

Builds on
: [4 · Carriers: labelled, georeferenced and model arrays](#course-data-structures-ch4)

Operations
: regular, rectilinear and curvilinear grids; CField, the carrier that records where in the cell each value sits (gridax); cell centres, corners and bounds; staggered layouts (Arakawa A to E); latitude–longitude, projected and rotated-pole grids; swath geometry along and across track with per-pixel geolocation; maps from index to coordinate and back; ghost cells.

Trade-offs
: Regular grids are almost free to describe and to index; curvilinear grids follow the physics and cost a coordinate per cell; keeping a swath in its native geometry avoids resampling error but loses the easy index.

Geoscience
: Sentinel-2 tiles, EMIT and TROPOMI swaths, and GOES fixed grids: three geometries of the same plume.

ML
: Convolutions assume a regular grid; on swaths and curvilinear grids they need coordinates as inputs, or a graph instead.

:::{dropdown} The other courses, scales and transitions
Algorithms
: [2 · Scale and resolution](#course-algorithms-ch2); [14 · Collocation](#course-algorithms-ch14); [18 · Multiscale II](#course-algorithms-ch18); [19 · Iterative solvers](#course-algorithms-ch19)

Across scales
: Nested grids and refined regions; the spacing sets the smallest resolvable feature.

Transitions
: grid, forecast
:::

:::{caution} Pitfall
Mixing cell centres and corners; staggered arrays with the extra row or column on the wrong axis; swath geolocation treated as a regular grid.
:::

::::{exercise} Build
:label: course-data-structures-build-9
:nonumber:
Describe the Sentinel-2 grid by an affine transform, a swath by its coordinate arrays, and a small C grid by its staggered arrays.
::::

::::{solution} course-data-structures-build-9
:class: dropdown
Describe three grids: the tile's by an affine transform, a swath's by its coordinate arrays, a model's C grid by staggered arrays. A is the 2 × 2 scale-and-rotation part of the transform and b its origin; h is depth, u and v the velocity components.

```python
# Shapes: H × W tile; N_row × N_col swath; N_x × N_y C grid

# (x, y) = A (j, i) + b: six numbers describe the whole tile grid   [m]
# → Affine
tile_transform = Affine(20.0, 0.0, x_origin, 0.0, -20.0, y_origin)

# centre of pixel (i, j) = A (j + ½, i + ½)   [m]
# (2,) → (2,)
x_centre, y_centre = tile_transform * (j + 0.5, i + 0.5)

# a swath cannot be an affine grid: keep its 2-D coordinate arrays   [°]
# → (N_row, N_col), (N_row, N_col)
swath_lat, swath_lon = granule["lat"], granule["lon"]

# C grid: h at cell centres   [m]
# → (N_y, N_x)
depth = np.zeros((n_y, n_x))

# u on east and west faces   [m s⁻¹]
# → (N_y, N_x + 1)
u_velocity = np.zeros((n_y, n_x + 1))

# v on north and south faces   [m s⁻¹]
# → (N_y + 1, N_x)
v_velocity = np.zeros((n_y + 1, n_x))
```
::::

(course-data-structures-ch10)=
### 10 · Meshes and discrete global grids

*Elective* · connectivity tables, half-edges, H3, S2, HEALPix · stages 4 · Sources and assets · accelerator: **rewrite**

A football covers a sphere with patches of nearly the same size, which no rectangular grid can do. Meshes and global grids tile the Earth with cells that have neighbours but no rows and columns.

Builds on
: [8 · Vector geometry](#course-data-structures-ch8); [9 · Grids and swaths](#course-data-structures-ch9)

Operations
: vertex, edge, face and cell connectivity tables; half-edge structures; triangular, icosahedral and hexagonal meshes; dual meshes; discrete global grid systems (H3, S2, HEALPix) as hierarchical cell indexes with parent, child and neighbour operations; cell areas and centroids.

Trade-offs
: Unstructured meshes follow coastlines and refine locally, at the cost of connectivity tables and cheap indexing; global grids give equal or near-equal cells and fast neighbours, with pentagons or distortion somewhere.

Geoscience
: Sources indexed by H3 cell for global look-ups and roll-ups by region.

ML
: Graph forecasters on icosahedral meshes; spherical convolutions on HEALPix.

:::{dropdown} The other courses, scales and transitions
Algorithms
: [5 · Spatial search](#course-algorithms-ch5); [7 · Graphs](#course-algorithms-ch7); [8 · Geometry](#course-algorithms-ch8); [18 · Multiscale II](#course-algorithms-ch18)

Across scales
: Global grids are hierarchical by design: every cell has a parent and children.

Transitions
: grid, map
:::

:::{caution} Pitfall
H3 cells vary in area across the globe and include pentagons; connectivity tables that disagree on orientation; cell ids stored as floats.
:::

::::{exercise} Build
:label: course-data-structures-build-10
:nonumber:
Bin a year of detections into H3 cells, roll them up two levels, and compare with HEALPix bins on a global map.
::::

::::{solution} course-data-structures-build-10
:class: dropdown
Count a year of Permian detections in global cells, roll the counts up, and compare two global grids. $n_h$ is the number of detections in cell $h$.

```python
# Shapes: N_d detections over one year; N_h occupied cells

# cell_d = H3 cell at resolution 7 (about 5 km²) holding origin d
# (N_d, 2) → (N_d,) str
cells_r7 = [h3.latlng_to_cell(lat, lon, 7) for lat, lon in origin_latlon]

# n_h = #{d : cell_d = h}   [count]
# (N_d,) → (N_h,)
counts_r7 = Counter(cells_r7)

# roll up two levels: each parent has 7² = 49 children at resolution 7
# (N_h,) → (N_h′,)
counts_r5 = Counter()
for cell, n in counts_r7.items():
    counts_r5[h3.cell_to_parent(cell, 5)] += n

# HEALPix: equal-area cells, Nside = 2⁸   [count]
# (N_d, 2) → (12 Nside²,)
healpix_counts = np.bincount(
    hp.ang2pix(256, lon, lat, lonlat=True), minlength=hp.nside2npix(256)
)
```
::::

(course-data-structures-ch11)=
### 11 · Point clouds and particles

*Elective* · struct-of-arrays points, alive masks, cell lists · stages 3 · Plumes · accelerator: **jit**

A fleet of Argo floats, a cloud of particles released at a leak and a LiDAR scan of a forest are the same thing: many points, each with a position and some properties, and no grid at all.

Builds on
: [3 · Multidimensional arrays](#course-data-structures-ch3); [5 · Masks, missing data and quality flags](#course-data-structures-ch5)

Operations
: struct-of-arrays point storage; per-point attributes; cell lists and sorted cell keys for neighbour search; moving points (Lagrangian particles) versus sampled points (LiDAR, floats); birth and death of particles in fixed-capacity arrays with an alive mask.

Trade-offs
: A fixed-capacity array with an alive mask jits, appending and deleting do not; cell lists rebuild cheaply every step, trees (chapter 15) suit static clouds.

Geoscience
: Plume pixels as a point cloud; Lagrangian particles behind a dispersion model for quantification.

ML
: PointNet and point transformers; particles as the nodes of learned simulators.

:::{dropdown} The other courses, scales and transitions
Algorithms
: [5 · Spatial search](#course-algorithms-ch5); [9 · Clustering](#course-algorithms-ch9); [14 · Collocation](#course-algorithms-ch14); [15 · Tracking](#course-algorithms-ch15)

Across scales
: Particles carry sub-grid detail that a grid of the same cost would smooth away.

Transitions
: forecast
:::

:::{caution} Pitfall
Appending particles inside jit; cell keys that overflow at fine resolution; particles that leave the domain without being marked dead.
:::

::::{exercise} Build
:label: course-data-structures-build-11
:nonumber:
Release Lagrangian particles from one source in a fixed-capacity array with an alive mask, and bucket them by cell every step.
::::

::::{solution} course-data-structures-build-11
:class: dropdown
Release particles from a Permian source into a fixed-size array and bucket them by cell each step. $U$ is the wind, $K$ the eddy diffusivity, $\Delta t$ the step and $\xi$ standard normal noise.

```python
# Shapes: N_max = 100,000 particle slots; H × W cells

# fixed capacity: positions, never resized   [m]
# → (N_max, 2)
positions = np.zeros((100_000, 2))

# alive mask   [–]
# → (N_max,) bool
alive = np.zeros(100_000, dtype=bool)

# release: claim the first k dead slots at the source   [m]
# (N_max,) → (k,)
free_slots = np.flatnonzero(~alive)[:n_release]

# place them at the source and mark them alive   [m]
# (k,) → (N_max, 2), (N_max,)
positions[free_slots] = source_xy
alive[free_slots] = True

# advect: x ← x + U(x) Δt + √(2 K Δt) ξ   [m]
# (N_max, 2) → (N_max, 2)
positions = positions + wind_at(positions) * dt + np.sqrt(2 * diffusivity * dt) * noise

# cell index of each live particle: c = i W + j
# (N_max, 2) → (N_alive,)
cell = cell_index(positions[alive], transform, width)

# bucket by cell: sort by c   [index]
# (N_alive,) → (N_alive,)
order = np.argsort(cell)

# offsets of each cell's run: cell c is order[o_c : o_{c+1}]   [index]
# (N_alive,) → (H W + 1,)
cell_offsets = np.searchsorted(cell[order], np.arange(height * width + 1))
```
::::

(course-data-structures-part-4)=
## Part IV · Lookup and order

The classic structures of a data-structures course, each with its geoscience job: hash tables for identity, search trees for order and ranges, heaps for urgency, spatial trees for nearness, graphs and union-find for connection.

(course-data-structures-ch12)=
### 12 · Hash tables and approximate sets

**Core** · hashing, collisions, load factor, Bloom filters, sketches · stages 3 · Plumes, 4 · Sources and assets · accelerator: **host**

A cloakroom gives you a numbered ticket; nobody searches the racks, they go straight to the number. A hash table turns any key, a station id or a global grid cell, into that number.

Builds on
: [2 · Abstract data types and linear structures](#course-data-structures-ch2)

Operations
: hash functions; chaining and open addressing; resizing; sets and dictionaries; spatial hashing of cells; perfect hashing for static keys; Bloom filters, count-min sketches and HyperLogLog as approximate sets and counters.

Trade-offs
: Constant-time lookup with no order, so ranges need a tree (chapter 13); a table slows sharply past a load factor of about 0.7; approximate sets trade a known error for a fraction of the memory.

Geoscience
: Plume id to its record; source id to its plume ids; the set of scenes already processed; a Bloom filter over geostationary frames already scanned.

ML
: Embedding tables keyed by ids; the hashing trick for categorical features; MinHash deduplication of datasets.

:::{dropdown} The other courses, scales and transitions
Algorithms
: [3 · Strings and hashing](#course-algorithms-ch3); [5 · Spatial search](#course-algorithms-ch5); [9 · Clustering](#course-algorithms-ch9); [23 · Sketching](#course-algorithms-ch23)

Across scales
: Spatial hashes at several cell sizes make a cheap multiresolution index.

Transitions
: derive
:::

:::{caution} Pitfall
Floats or mutable objects as keys; a table run past its load factor; Python's per-process hash salt in anything stored.
:::

::::{exercise} Build
:label: course-data-structures-build-12
:nonumber:
Index detections by H3 cell in a hash map, and skip already-processed tiles with a Bloom filter.
::::

::::{solution} course-data-structures-build-12
:class: dropdown
Look detections up by cell in a hash map, and skip tiles already processed with a Bloom filter. m is the filter's size in bits, k its number of hash functions and n the number of items added.

```python
# Shapes: N_d detections; N_t tiles; m bits in the Bloom filter; k hashes

# hash map: H3 cell ↦ detection ids, O(1) expected lookup
# (N_d,) → dict
detections_by_cell = defaultdict(list)
for detection_id, cell in zip(detection_ids, cells_r7):
    detections_by_cell[cell].append(detection_id)

# Bloom filter: false-positive rate ≈ (1 − e^{−k n / m})ᵏ, here ≈ 1 %   [–]
# → m bits
processed = BloomFilter(capacity=n_tiles, error_rate=0.01)

# skip a tile if it may have been processed; never skips a new tile wrongly
# (N_t,) → (N_t′,)
to_process = [tile for tile in tile_ids if tile not in processed]

# mark each tile once it is done
for tile in to_process:
    run_detector(tile)
    processed.add(tile)
```
::::

(course-data-structures-ch13)=
### 13 · Search trees, tries and interval structures

**Core** · balanced trees, B-trees, tries, interval, segment and Fenwick trees · stages 4 · Sources and assets, 6 · Action · accelerator: **host**

A library shelves books in order so you can walk straight to a call number and then browse the neighbours. Search trees keep keys in order like that shelf, so a range of dates or every cell id with a given prefix is a short walk, not a full scan.

Builds on
: [2 · Abstract data types and linear structures](#course-data-structures-ch2)

Operations
: binary search trees; balanced trees (AVL, red–black) and rotations; B-trees as wide, shallow trees for pages; sorted arrays as static search trees; tries and prefix search; interval trees for overlap queries; segment and Fenwick trees for range sums with updates.

Trade-offs
: A sorted array with binary search beats any tree when the data does not change; trees pay for themselves under inserts and deletes; tries suit shared prefixes, interval trees overlaps, Fenwick trees running totals.

Geoscience
: Interval structures for who operated an asset when, ownership shares valid over time, and a site's notification-to-reply windows.

ML
: Decision trees split feature space the same way; tries inside tokenisers.

:::{dropdown} The other courses, scales and transitions
Algorithms
: [3 · Strings and hashing](#course-algorithms-ch3); [10 · Irregular time](#course-algorithms-ch10); [11 · Sequences](#course-algorithms-ch11)

Across scales
: A trie over geohashes is a spatial hierarchy: each character is one level finer.

Transitions
: derive
:::

:::{caution} Pitfall
A tree where a sorted array would do; an unbalanced tree from sorted inserts; intervals with inconsistent open and closed ends.
:::

::::{exercise} Build
:label: course-data-structures-build-13
:nonumber:
Build interval structures for asset operators and ownership shares, and answer "who operated this asset on the plume's date?".
::::

::::{solution} course-data-structures-build-13
:class: dropdown
Interval structures for who operated and who owned each asset over time.

```python
# Shapes: N_a assets; N_o operator spans; N_w ownership spans

# operator of each asset over [start, end): an interval tree per asset
operators = defaultdict(IntervalTree)
for asset_id, start, end, operator_id in operator_spans:
    operators[asset_id][start:end] = operator_id


# who operated this asset on the plume's date? stab query, O(log N_o + k)   [–]
def operator_on(asset_id, date):
    return {iv.data for iv in operators[asset_id][date]}


# ownership shares valid over time, summing to 1 at any date   [–]
owners = IntervalTree(Interval(s, e, (company, share)) for s, e, company, share in rows)
assert all(abs(sum(iv.data[1] for iv in owners[d]) - 1) < 1e-6 for d in check_dates)
```
::::

(course-data-structures-ch14)=
### 14 · Heaps and priority queues

**Core** · binary heaps, decrease-key, bounded top-k, event queues · stages 6 · Action · accelerator: **host**

An emergency room treats patients by urgency, not arrival, and a new arrival can jump the queue. A heap keeps the most urgent item on top while staying cheap to update.

Builds on
: [2 · Abstract data types and linear structures](#course-data-structures-ch2); [3 · Multidimensional arrays](#course-data-structures-ch3)

Operations
: binary and d-ary heaps; push, pop and peek; heapify in linear time; indexed heaps with decrease-key; bounded heaps for streaming top-k; event queues for discrete-event simulation.

Trade-offs
: A heap gives the best item, not a sorted order; for a small fixed k a bounded heap beats sorting; decrease-key needs an index map kept beside the heap.

Geoscience
: The strongest plumes of the week, and the queue of sites to revisit or notify, as heaps.

ML
: Beam search; top-k sampling; prioritised experience replay.

:::{dropdown} The other courses, scales and transitions
Algorithms
: [4 · Ordering and selection](#course-algorithms-ch4); [7 · Graphs](#course-algorithms-ch7); [16 · Choosing what to observe](#course-algorithms-ch16)

Across scales
: Coarse-to-fine search keeps the best candidates per level and refines only those.

Transitions
: derive
:::

:::{caution} Pitfall
Ties that fall through to comparing payloads that cannot be compared; a max-heap built on a min-heap without negating the keys.
:::

::::{exercise} Build
:label: course-data-structures-build-14
:nonumber:
Keep the year's 100 strongest plumes in a bounded heap while streaming every detection once.
::::

::::{solution} course-data-structures-build-14
:class: dropdown
Keep the year's 100 strongest Permian plumes while reading every detection once. K is the number kept; IME is a plume's integrated mass enhancement.

```python
# Shapes: N_d detections streamed once; K = 100 kept

# min-heap of the K strongest: the root is the weakest kept   [kg]
# → list
strongest = []
for ime, detection_id in detection_stream:
    if len(strongest) < 100:
        # push: O(log K)
        heapq.heappush(strongest, (ime, detection_id))
    elif ime > strongest[0][0]:
        # replace the weakest: O(log K)
        heapq.heapreplace(strongest, (ime, detection_id))

# the year's top 100, strongest first   [kg]
# (K,) → (K,)
top_plumes = sorted(strongest, reverse=True)
```
::::

(course-data-structures-ch15)=
### 15 · Spatial trees and space-filling keys

**Core** · quadtrees, k-d and ball trees, R-trees, BVHs, Morton keys · stages 4 · Sources and assets · accelerator: **rewrite**

To find what is near you, first decide which half of the map you are in, then which half of that half. Spatial trees store the halving once, so every later question about nearness skips most of the map.

Builds on
: [13 · Search trees, tries and interval structures](#course-data-structures-ch13)

Operations
: quadtrees and octrees; k-d trees and ball trees; R-trees and bounding volume hierarchies; linear quadtrees as sorted Morton or Hilbert keys; nearest, radius and box queries; bulk loading versus incremental insertion.

Trade-offs
: k-d trees for static points in few dimensions; ball trees for other metrics such as haversine; R-trees for shapes with extent; sorted keys for accelerators, which cannot chase pointers.

Geoscience
: A k-d tree over facility locations for attribution; an R-tree over scene footprints for "which scenes cover this site".

ML
: Approximate nearest-neighbour search for retrieval; tree-structured attention.

:::{dropdown} The other courses, scales and transitions
Algorithms
: [5 · Spatial search](#course-algorithms-ch5); [8 · Geometry](#course-algorithms-ch8); [9 · Clustering](#course-algorithms-ch9); [21 · Interpolation](#course-algorithms-ch21)

Across scales
: Tree levels are scales: a query reads coarse nodes first.

Transitions
: grid, derive
:::

:::{caution} Pitfall
Euclidean trees on degrees of latitude and longitude; rebuilding a tree for every query; trees inside jitted code.
:::

::::{exercise} Build
:label: course-data-structures-build-15
:nonumber:
Index facilities with a k-d tree and granule footprints with an R-tree; time both against brute force.
::::

::::{solution} course-data-structures-build-15
:class: dropdown
Index facilities with a k-d tree and granule footprints with an R-tree, and compare with brute force. k is the number of results a query returns.

```python
# Shapes: N_f facilities; N_g granule footprints; N_d query points

# k-d tree over facility positions: build O(N_f log N_f)   [m]
# (N_f, 2) → tree
facility_tree = cKDTree(facility_xy)

# facilities within 2 km of each origin: O(log N_f + k)   [index]
# (N_d, 2) → N_d lists
nearby = facility_tree.query_ball_point(origin_xy, r=2000.0)

# R-tree over footprint bounding boxes
# (N_g,) polygons → tree
footprint_tree = shapely.STRtree(footprints)

# footprints that contain each facility: boxes first, then exact test
# (N_f,) points → (2, n_pairs)
facility_granule_pairs = footprint_tree.query(facility_points, predicate="within")

# brute force for comparison: every pair, O(N_d N_f)   [m]
# (N_d, 2), (N_f, 2) → (N_d, N_f)
all_distances = spatial.distance.cdist(origin_xy, facility_xy)
```
::::

(course-data-structures-ch16)=
### 16 · Graphs and union-find

**Core** · adjacency, CSR, DAGs, disjoint sets · stages 4 · Sources and assets · accelerator: **rewrite**

Rivers, pipelines, mesh cells and the steps of a processing pipeline are all dots joined by lines. A graph stores who is joined to whom; union-find answers, as joins arrive one at a time, whether two dots are already connected.

Builds on
: [6 · Ragged and nested data](#course-data-structures-ch6); [7 · Sparse arrays and structured operators](#course-data-structures-ch7)

Operations
: adjacency matrices, adjacency lists and CSR; directed, weighted and multi-graphs; DAGs and topological order; edge lists for streaming; union-find (disjoint sets) with path compression and union by rank; partitions and halo graphs.

Trade-offs
: Adjacency matrices are simple and dense; CSR is compact and fast to traverse but slow to edit; edge lists are easy to build; union-find answers connectivity, not paths.

Geoscience
: Graphs: source → facility → asset, asset → operator → owner → parent company; union-find to merge touching plume pixels and co-located detections into one source.

ML
: Graph neural networks take edge lists and segment ids; autodiff runs on a DAG of operations.

:::{dropdown} The other courses, scales and transitions
Algorithms
: [7 · Graphs](#course-algorithms-ch7); [9 · Clustering](#course-algorithms-ch9); [15 · Tracking](#course-algorithms-ch15); [17 · Hard problems](#course-algorithms-ch17)

Across scales
: Graph coarsening builds the multilevel hierarchy behind partitioning and algebraic multigrid.

Transitions
: derive
:::

:::{caution} Pitfall
Recursion depth in depth-first search on large graphs; adjacency matrices for sparse graphs; union-find without path compression degrading to linear time.
:::

::::{exercise} Build
:label: course-data-structures-build-16
:nonumber:
Build the attribution graph from plume to parent company, and the union-find that merges detections into sources.
::::

::::{solution} course-data-structures-build-16
:class: dropdown
Union-find to merge detections into sources, and the attribution graph from source to parent company.

```python
# Shapes: N_d detections; N_s sources; attribution graph with N_v nodes

# union-find: detections within 200 m of each other become one source   [–]
parent = np.arange(n_detections)


def find(i):
    while parent[i] != i:
        parent[i] = parent[parent[i]]
        i = parent[i]
    return i


for i, j in close_pairs:
    parent[find(i)] = find(j)
source_of = np.array([find(i) for i in range(n_detections)])

# attribution graph: source → facility → asset → operator → owner → parent
graph = nx.DiGraph()
graph.add_edges_from(source_facility + facility_asset + asset_operator + operator_owner)

# from one plume's source to every company above it   [–]
companies = [n for n in nx.descendants(graph, source_node) if n.startswith("company:")]
```
::::

(course-data-structures-part-5)=
## Part V · Time and hierarchy

Structures for the two axes that run through everything else: time, as indexes, intervals and event tables, and scale, as pyramids, trees of levels and hierarchical grids.

(course-data-structures-ch17)=
### 17 · Time indexes, intervals and event tables

**Core** · datetimes, sorted time indexes, intervals, track tables · stages 5 · Persistence and models, 6 · Action · accelerator: **rewrite**

A logbook writes each entry once, in order, with its time. Time structures are logbooks that can be searched by date, cut into windows and joined to other logbooks.

Builds on
: [4 · Carriers: labelled, georeferenced and model arrays](#course-data-structures-ch4); [13 · Search trees, tries and interval structures](#course-data-structures-ch13)

Operations
: datetime types, epochs, time zones and calendars as data; sorted time indexes; regular versus irregular time axes; intervals and interval sets; ring buffers for recent windows; event logs and track tables; time-chunked storage.

Trade-offs
: A regular axis is an origin and a step, like a regular grid; an irregular axis needs every stamp; one event table per kind of object beats one wide table that is mostly missing.

Geoscience
: Event tables: plumes per source over time, each geostationary frame's detection or non-detection for persistence, notifications and their replies, mitigation actions and their verification.

ML
: Point-in-time joins avoid leakage; temporal encodings should come from real times, not positions.

:::{dropdown} The other courses, scales and transitions
Algorithms
: [10 · Irregular time](#course-algorithms-ch10); [11 · Sequences](#course-algorithms-ch11); [12 · Recursions over time](#course-algorithms-ch12); [15 · Tracking](#course-algorithms-ch15)

Across scales
: Hour, day and month aggregations are a pyramid in time.

Transitions
: forecast, derive
:::

:::{caution} Pitfall
Naive and time-zone-aware times mixed; unsorted indexes passed to an as-of join; calendars that are not Gregorian.
:::

::::{exercise} Build
:label: course-data-structures-build-17
:nonumber:
Build event tables for plumes, geostationary non-detections, notifications and mitigation, and join them into one site history.
::::

::::{solution} course-data-structures-build-17
:class: dropdown
Event tables for one site: plumes, clear geostationary frames with no detection, notifications, replies and mitigation.

```python
# Shapes: N_e events across five tables, one site

# event tables: one row per (site, time, kind)
plumes = pd.DataFrame({"site": ..., "time": ..., "kind": "plume", "rate": ...})
quiet = pd.DataFrame({"site": ..., "time": geo_frames_clear, "kind": "no detection"})
notes = pd.DataFrame({"site": ..., "time": ..., "kind": "notified", "status": ...})
replies = pd.DataFrame({"site": ..., "time": ..., "kind": "reply"})
fixes = pd.DataFrame(
    {"site": ..., "time": ..., "kind": "mitigated", "verified_by": ...}
)

# one site's history, in time order   [–]
# (N_e rows)
history = pd.concat([plumes, quiet, notes, replies, fixes]).sort_values("time")

# persistence from the geostationary record: fraction of clear frames with a plume
seen = history.kind.eq("plume").sum()
persistence = seen / (seen + history.kind.eq("no detection").sum())
```
::::

(course-data-structures-ch18)=
### 18 · Multiscale structures

**Core** · pyramids, adaptive trees, level hierarchies, hierarchical grids · stages 3 · Plumes, 4 · Sources and assets · accelerator: **jit**

A road atlas has a country map, then region maps, then city maps, all drawn from the same roads. Multiscale structures keep data at several resolutions at once, so every question reads the level it needs.

Builds on
: [9 · Grids and swaths](#course-data-structures-ch9); [15 · Spatial trees and space-filling keys](#course-data-structures-ch15)

Operations
: image pyramids and overviews; quadtrees and octrees for adaptive refinement; multigrid level hierarchies with restriction and prolongation; hierarchical global grids; wavelet coefficient trees; multiscale chunked stores.

Trade-offs
: A pyramid costs a third more storage and saves every coarse read; adaptive trees save memory where the field is smooth but make neighbours across levels awkward; fixed levels jit, adaptive ones do not.

Geoscience
: Score-map pyramids for discovery; source → facility → basin → country roll-ups for analysis.

ML
: U-Nets and feature pyramids hold features at several scales; hierarchical vision transformers.

:::{dropdown} The other courses, scales and transitions
Algorithms
: [2 · Scale and resolution](#course-algorithms-ch2); [6 · Rasters](#course-algorithms-ch6); [18 · Multiscale II](#course-algorithms-ch18); [22 · Monte Carlo](#course-algorithms-ch22)

Across scales
: The theme itself, as structures.

Transitions
: grid, map
:::

:::{caution} Pitfall
Pyramids built without anti-aliasing (algorithms chapter 2); neighbours across levels of an adaptive tree; overviews left stale after the base changes.
:::

::::{exercise} Build
:label: course-data-structures-build-18
:nonumber:
Build a four-level pyramid of the score map and an H3 roll-up of rates, and read each map at the level it needs.
::::

::::{solution} course-data-structures-build-18
:class: dropdown
Build a score pyramid and an H3 roll-up, and read each map at the level it needs. Level ℓ halves the resolution ℓ times; EMIT's base pixel is 60 m.

```python
# Shapes: H × W pixels; L = 4 levels; N_h H3 cells

# level ℓ has (H / 2ˡ) (W / 2ˡ) cells; all levels together < 4/3 H W   [–]
# (H, W) → list of 4 maps
pyramid = [score_map]
for level in range(1, 4):
    pyramid.append(einx.mean("(h [2]) (w [2]) -> h w", pyramid[-1]))

# pick the level whose pixel is closest to the map's display pixel   [m]
# → ()
level = int(np.clip(np.round(np.log2(display_pixel_m / 60.0)), 0, 3))

# H3 roll-up of rates: resolution 7 → 6 → 5, keeping counts   [kg h⁻¹, count]
# (N_h rows) → (N_h′ rows)
rates_r5 = (
    rates_r7.assign(cell=lambda df: df.cell.map(lambda c: h3.cell_to_parent(c, 5)))
    .groupby("cell")
    .agg(rate_sum=("rate", "sum"), n=("rate", "size"))
)
```
::::

(course-data-structures-part-6)=
## Part VI · On disk, across devices, inside solvers

The same arrays once they no longer fit in one memory: chunked on disk, sharded across devices, and laid out for the solvers of a physical model. Tables, catalogues and versioned stores are left for the databases course.

(course-data-structures-ch19)=
### 19 · Arrays on disk: chunked formats

**Core** · chunk grids, codecs, shards, HDF5, NetCDF, Zarr, COG · stages 1 · Scenes, 2 · Retrieval · accelerator: **host**

A huge map is printed as numbered sheets so you only unfold the one you need. Chunked formats cut arrays into sheets, compress each one and keep an index of where each sheet lies, on a disk or in a cloud bucket.

Builds on
: [3 · Multidimensional arrays](#course-data-structures-ch3); [5 · Masks, missing data and quality flags](#course-data-structures-ch5)

Operations
: chunk grids and chunk shape; codec pipelines (shuffle, delta, bit rounding, zstd); sharding many chunks into one object; HDF5 and NetCDF-4 internals (groups, B-tree chunk indexes); Zarr stores and consolidated metadata; cloud-optimised GeoTIFF tiles and overviews; virtual references that index existing files without copying them.

Trade-offs
: Chunks shaped for maps make time series slow and the reverse; small chunks mean many requests, large ones mean reading what you do not need; sharding fixes the request count at the cost of harder partial writes.

Geoscience
: Scenes in HDF5 and COG, enhancement maps in Zarr, the plume and source tables in GeoParquet.

ML
: Training loaders read chunk-aligned patches; checkpoints sharded across devices.

:::{dropdown} The other courses, scales and transitions
Algorithms
: [1 · Quantities](#course-algorithms-ch1); [3 · Strings and hashing](#course-algorithms-ch3); [11 · Sequences](#course-algorithms-ch11); [24 · Parallel and streaming algorithms](#course-algorithms-ch24)

Across scales
: Multiscale stores keep each pyramid level as its own array.

Transitions
: all five
:::

:::{caution} Pitfall
Chunks too small for object storage; chunk shapes that fight the access pattern; filters applied to the wrong dtype.
:::

::::{exercise} Build
:label: course-data-structures-build-19
:nonumber:
Write the year of rates to Zarr twice, chunked for maps and for time series, and time both access patterns on each.
::::

::::{solution} course-data-structures-build-19
:class: dropdown
Write a year of Permian rates to Zarr chunked two ways, and time a map and a time series from each. A request of size `request_k` along axis k touches ⌈`request_k` / `chunk_k`⌉ chunks on that axis.

```python
# Shapes: T = 365 days; H × W = 2,000 × 2,000 cells

# chunked for maps: one chunk per day   [kg h⁻¹]
# (T, H, W) → Zarr array of 365 chunks
for_maps = zarr.create_array(
    store="rates_maps.zarr", shape=(365, 2000, 2000), chunks=(1, 2000, 2000), dtype="f4"
)

# chunked for time series: 100 × 100 cells, all days   [kg h⁻¹]
# (T, H, W) → Zarr array of 400 chunks
for_series = zarr.create_array(
    store="rates_series.zarr",
    shape=(365, 2000, 2000),
    chunks=(365, 100, 100),
    dtype="f4",
)

# chunks read = Π_k ⌈request_k / chunk_k⌉; one day's map: 1 chunk here   [s]
# → ()
seconds_map = time_call(lambda: for_maps[180, :, :])

# the same map from the series store: 400 chunks   [s]
# → ()
seconds_map_series_store = time_call(lambda: for_series[180, :, :])

# one cell's year from the map store: 365 chunks   [s]
# → ()
seconds_series = time_call(lambda: for_maps[:, 1000, 1000])

# the same from the series store: 1 chunk   [s]
# → ()
seconds_series_series_store = time_call(lambda: for_series[:, 1000, 1000])
```
::::

(course-data-structures-ch20)=
### 20 · Distributed and device arrays

*Elective* · sharding, device meshes, halos, lazy chunked arrays · stages 1 · Scenes · accelerator: **jit**

A jigsaw too big for one table is split among friends, each with their piece plus a thin border of the neighbours' pieces so the edges still line up. Distributed arrays are that split, and the border is the halo.

Builds on
: [3 · Multidimensional arrays](#course-data-structures-ch3); [19 · Arrays on disk: chunked formats](#course-data-structures-ch19)

Operations
: block, cyclic and block-cyclic distributions; sharded arrays and device meshes; halos and ghost cells; global versus local indices; lazy chunked arrays as task graphs; host and device memory, transfers and pinning; collectives (all-reduce, all-gather) as operations on distributed structures.

Trade-offs
: Larger blocks mean less halo per cell but worse load balance; laziness hides what will run until it runs; every host-to-device copy can cost more than the arithmetic it feeds.

Geoscience
: A year of geostationary frames as a lazy chunked array; retrievals sharded across devices.

ML
: Data, tensor and pipeline parallelism are three sharding layouts of the same arrays.

:::{dropdown} The other courses, scales and transitions
Algorithms
: [18 · Multiscale II](#course-algorithms-ch18); [19 · Iterative solvers](#course-algorithms-ch19); [24 · Parallel and streaming algorithms](#course-algorithms-ch24)

Across scales
: Halo width is set by the widest stencil, the coupling scale between devices.

Transitions
: all five
:::

:::{caution} Pitfall
Implicit host-to-device copies inside a loop; halos narrower than the stencil; lazy graphs so large that scheduling costs more than computing.
:::

::::{exercise} Build
:label: course-data-structures-build-20
:nonumber:
Shard the scene cube across devices by rows with a halo for the point-spread function, and check the result against the unsharded run.
::::

::::{solution} course-data-structures-build-20
:class: dropdown
Split a Permian scene across devices by rows, blur each part with the point-spread function after borrowing a halo, and check against one device. K is the PSF's width.

```python
# Shapes: N_dev devices; N_b bands; H × W pixels; K = 31 PSF width, halo K // 2

# a 1-D mesh over the devices, sharding rows
# → Mesh
mesh = jax.make_mesh((jax.device_count(),), ("rows",))

# rows split evenly: each device holds (N_b, H / N_dev, W)   [µW cm⁻² sr⁻¹ nm⁻¹]
# (N_b, H, W) → sharded (N_b, H, W)
sharded_cube = jax.device_put(cube, NamedSharding(mesh, P(None, "rows", None)))

# blur each shard after borrowing K // 2 rows from each neighbour
# sharded (N_b, H, W) → sharded (N_b, H, W)
blurred = shard_map(
    lambda block: convolve_with_halo(block, psf, halo=15, axis_name="rows"),
    mesh=mesh,
    in_specs=P(None, "rows", None),
    out_specs=P(None, "rows", None),
)(sharded_cube)

# check against the unsharded run   [µW cm⁻² sr⁻¹ nm⁻¹]
# → ()
max_difference = jnp.abs(blurred - convolve(cube, psf)).max()
```
::::

(course-data-structures-ch21)=
### 21 · Structures for PDE solvers

*Elective* · stencils, staggered state, connectivity, assembly, matrix-free · stages 2 · Retrieval, 3 · Plumes · accelerator: **jit**

A recipe card for one cell of a model says which neighbours it needs and with what weights. Solver structures store those cards once, as stencils, connectivity tables and operators, instead of one giant matrix.

Builds on
: [7 · Sparse arrays and structured operators](#course-data-structures-ch7); [9 · Grids and swaths](#course-data-structures-ch9); [20 · Distributed and device arrays](#course-data-structures-ch20)

Operations
: stencils as shifted array views; staggered fields; element connectivity and local-to-global maps of degrees of freedom; assembly from element matrices; matrix-free operator application; model state as the pytree carrier, its fields as CFields; boundary and ghost-cell layers.

Trade-offs
: Matrix-free saves memory and fuses with the time step but cannot be factorised; assembled sparse matrices allow direct solvers and preconditioners; a pytree state keeps fields typed and shardable.

Geoscience
: The plume model's state and the radiative-transfer tables as pytrees inside the quantification solver.

ML
: Learned solvers and neural operators take the same state pytrees; physics-informed networks replace the mesh with collocation points.

:::{dropdown} The other courses, scales and transitions
Algorithms
: [18 · Multiscale II](#course-algorithms-ch18); [19 · Iterative solvers](#course-algorithms-ch19); [20 · Optimisation](#course-algorithms-ch20)

Across scales
: Multigrid keeps one operator per level of the hierarchy.

Transitions
: forecast
:::

:::{caution} Pitfall
Halo cells left stale between steps; matrix-free operators whose adjoint is never tested; assembly that overwrites duplicate entries instead of summing them.
:::

::::{exercise} Build
:label: course-data-structures-build-21
:nonumber:
Write a five-point Laplacian on a C-grid field with a one-cell halo, and compare it with the same operator assembled as a sparse matrix.
::::

::::{solution} course-data-structures-build-21
:class: dropdown
Apply a five-point Laplacian to a model field with a halo, and compare with the same operator as a sparse matrix. $h$ is depth, $\Delta x$ the grid spacing and $D_2$ the 1-D second-difference matrix.

```python
# Shapes: N_y × N_x cells; halo of 1 cell; Δx = Δy = 1 km

# h with a one-cell halo, filled from the neighbours or the boundary   [m]
# (N_y, N_x) → (N_y + 2, N_x + 2)
padded = np.pad(depth, 1, mode="edge")

# ∇²h_ij = (h_{i+1,j} + h_{i−1,j} + h_{i,j+1} + h_{i,j−1} − 4 h_ij) / Δx²   [m⁻¹]
# (N_y + 2, N_x + 2) → (N_y, N_x)
laplacian = (
    padded[2:, 1:-1]
    + padded[:-2, 1:-1]
    + padded[1:-1, 2:]
    + padded[1:-1, :-2]
    - 4 * padded[1:-1, 1:-1]
) / dx**2

# the same operator assembled once: L = (I ⊗ D₂ + D₂ ⊗ I) / Δx², 5 nonzeros per row
# → (N_y N_x, N_y N_x) sparse
laplacian_matrix = (
    sparse.kronsum(second_difference(n_x), second_difference(n_y)) / dx**2
)

# L h with the assembled matrix   [m⁻¹]
# (N_y N_x, N_y N_x), (N_y N_x,) → (N_y, N_x)
assembled = (laplacian_matrix @ depth.ravel()).reshape(depth.shape)

# check: stencil and matrix agree in the interior   [m⁻¹]
# (N_y, N_x), (N_y, N_x) → ()
max_difference = np.abs(laplacian - assembled)[1:-1, 1:-1].max()
```
::::

(course-data-structures-paths)=
## Connections and paths

The table lists what each chapter builds on; nothing depends on a later chapter, so reading in order always works. The first route is the standard course; the others serve particular readers.

Standard data structures, geoscience tinge
: The structures of a usual course, in order. [1](#course-data-structures-ch1) → [2](#course-data-structures-ch2) → [3](#course-data-structures-ch3) → [6](#course-data-structures-ch6) → [7](#course-data-structures-ch7) → [12](#course-data-structures-ch12) → [13](#course-data-structures-ch13) → [14](#course-data-structures-ch14) → [15](#course-data-structures-ch15) → [16](#course-data-structures-ch16)

Geo data engineer
: From granule to labelled, masked, georeferenced arrays and back to disk. [0](#course-data-structures-ch0) → [1](#course-data-structures-ch1) → [3](#course-data-structures-ch3) → [4](#course-data-structures-ch4) → [5](#course-data-structures-ch5) → [6](#course-data-structures-ch6) → [8](#course-data-structures-ch8) → [9](#course-data-structures-ch9) → [17](#course-data-structures-ch17) → [19](#course-data-structures-ch19)

Modeller
: Grids, meshes, particles and solver state, at scale. [3](#course-data-structures-ch3) → [7](#course-data-structures-ch7) → [9](#course-data-structures-ch9) → [10](#course-data-structures-ch10) → [11](#course-data-structures-ch11) → [18](#course-data-structures-ch18) → [20](#course-data-structures-ch20) → [21](#course-data-structures-ch21)

Multiscale
: The theme on its own, from chunks to hierarchical grids. [3](#course-data-structures-ch3) → [9](#course-data-structures-ch9) → [10](#course-data-structures-ch10) → [13](#course-data-structures-ch13) → [15](#course-data-structures-ch15) → [18](#course-data-structures-ch18) → [19](#course-data-structures-ch19)

:::{table} What each chapter builds on and what builds on it.
:label: tbl-course-data-structures-dependencies
| Chapter | Builds on | Feeds |
| --- | --- | --- |
| [0 · Geoscience data: questions, measurements and the lifecycle](#course-data-structures-ch0) | — | 1 |
| [1 · Memory and representation: bits, dtypes and layout](#course-data-structures-ch1) | 0 | 2, 3 |
| [2 · Abstract data types and linear structures](#course-data-structures-ch2) | 1 | 6, 12, 13, 14 |
| [3 · Multidimensional arrays](#course-data-structures-ch3) | 1 | 4, 5, 6, 7, 11, 14, 19, 20 |
| [4 · Carriers: labelled, georeferenced and model arrays](#course-data-structures-ch4) | 3 | 9, 17 |
| [5 · Masks, missing data and quality flags](#course-data-structures-ch5) | 3 | 11, 19 |
| [6 · Ragged and nested data](#course-data-structures-ch6) | 2, 3 | 7, 8, 16 |
| [7 · Sparse arrays and structured operators](#course-data-structures-ch7) | 3, 6 | 16, 21 |
| [8 · Vector geometry](#course-data-structures-ch8) | 6 | 10 |
| [9 · Grids and swaths](#course-data-structures-ch9) | 4 | 10, 18, 21 |
| [10 · Meshes and discrete global grids](#course-data-structures-ch10) | 8, 9 | — |
| [11 · Point clouds and particles](#course-data-structures-ch11) | 3, 5 | — |
| [12 · Hash tables and approximate sets](#course-data-structures-ch12) | 2 | — |
| [13 · Search trees, tries and interval structures](#course-data-structures-ch13) | 2 | 15, 17 |
| [14 · Heaps and priority queues](#course-data-structures-ch14) | 2, 3 | — |
| [15 · Spatial trees and space-filling keys](#course-data-structures-ch15) | 13 | 18 |
| [16 · Graphs and union-find](#course-data-structures-ch16) | 6, 7 | — |
| [17 · Time indexes, intervals and event tables](#course-data-structures-ch17) | 4, 13 | — |
| [18 · Multiscale structures](#course-data-structures-ch18) | 9, 15 | — |
| [19 · Arrays on disk: chunked formats](#course-data-structures-ch19) | 3, 5 | 20 |
| [20 · Distributed and device arrays](#course-data-structures-ch20) | 3, 19 | 21 |
| [21 · Structures for PDE solvers](#course-data-structures-ch21) | 7, 9, 20 | — |
:::

(course-data-structures-boundary)=
## Where this course stops and the databases course starts

This course is about structures: what holds the data in memory, on disk as arrays, and across devices. The databases course is about managing data that many people and jobs query and change over time. Each card that touches the line has a "Databases" row saying what is held back.

:::{table} Where this course stops and the databases course starts.
:label: tbl-course-data-structures-boundary
| Topic | Here | Databases course |
| --- | --- | --- |
| **Tables** | struct of arrays and dataframes in memory (ch. 1, 17) | the relational model, SQL, joins at scale |
| **Indexes** | hash tables, search trees and spatial trees as structures (ch. 12, 13, 15) | B+-trees, LSM trees, GiST and R-tree indexes, query planning |
| **Files** | chunked array formats: HDF5, NetCDF, Zarr, COG (ch. 19) | columnar table formats: Parquet, GeoParquet, Iceberg |
| **Metadata** | coordinates, attributes and CRS on an array (ch. 4) | catalogues (STAC, product catalogues), search and lineage |
| **Change** | immutable arrays and pytrees (ch. 1) | transactions, versioned stores (Icechunk), concurrency |
| **Geometry** | in-memory layouts and validity (ch. 8) | spatial SQL: PostGIS, DuckDB spatial |
| **Time** | time indexes, intervals and event tables (ch. 17) | time-series databases, retention, point-in-time queries |
:::

(course-data-structures-capstone)=
## Capstone: the whole methane data model

Your {term}`capstone` is this course's row in the methane {term}`campaign`(#campaign-methane): six pieces, one per phase, from a first look at the archive to persistence, each built on the phase before. The project below is where the row ends up. The course also has a row in the [land-extremes campaign](#campaign-land-extremes) and the [ocean-surface campaign](#campaign-ocean-surface).

::::{exercise} the whole methane data model
:label: course-data-structures-capstone-project
:nonumber:
Build the in-memory and on-disk structures for a year of methane monitoring over one basin, from scenes to mitigation, and show that every link can be followed both ways: from a plume to its parent company, and from a company to every plume and notification. It is this course's cell in the [capstone bank](#course-capstone-bank).

- **Scenes.** Polar swaths, UTM tiles and geostationary frames as carriers with CRS and time (3, 4, 9), masks kept (5), chunked on disk (19, 20).
- **Retrieval and plumes.** Enhancement maps keyed by model version (7, 19); plumes labelled by union-find with pixels as offsets (6, 16); outlines as polygons (8).
- **Sources and assets.** Plumes merged into sources and indexed by H3 (10, 12); the source → facility → asset → operator → owner graph with validity intervals (13, 15, 16).
- **Persistence and predictions.** Event tables of detections and non-detections, and every prediction with its model and version (17).
- **Action.** Queues of sites to notify (14), notifications, replies and mitigation as event tables (17).

Deliverable: the structures as a small package, a diagram of the data model, and five link-following queries timed. Data: UNEP Eye on Methane (MARS), Carbon Mapper, NASA EMIT, Sentinel-2, TROPOMI, GOES-R ABI.
::::

(course-data-structures-further-reading)=
## Out of scope here

- **Algorithms on these structures**: the [algorithms curriculum](#course-algorithms). Every card names the chapters there that use it.
- **Running computation many times** (runtimes, pipelines, reliability, serving): the companion [orchestration curriculum](#course-orchestration).
- **Managing data over time** (tables, query engines, indexes in practice, catalogues, transactions and versioning): the companion [databases curriculum](#course-databases).
- **The maths and the operators**: [Maths for Earth Scientists](#course-maths) and the [operator curriculum](#course-operators).
- **The whole set:** [Maths for Earth Scientists](#course-maths), [geospatial foundations](#course-geospatial), [operators](#course-operators), [numerical methods](#course-numerical-methods), [mathematical modelling](#course-modelling), [scientific ML](#course-scientific-ml), **data structures**, [algorithms](#course-algorithms), [databases](#course-databases), [orchestration](#course-orchestration), [engineering](#course-engineering), [visualisation & communication](#course-visualisation) and [geo-apps & serving](#course-geo-apps); all of them on the [course overview](#course-hub).

:::{admonition} Sources and status
:class: dropdown
From the artifact "Data structures for scientific computing: what a geophysical pipeline holds, and why it holds it that way", draft of 5 December 2026, converted on 8 December 2026.
Every section, chapter, table and sketch of the artifact is here, in the artifact's order; the chapter cards' fields keep their wording.
Changed in conversion: the stage track and chapter chips became text and cross-references; the running-example scene became an SVG file with its own light and dark colours, its maths labels set as SVG text; "How to read a chapter card" describes this page's layout; the build steps became exercises and their sketches folded solutions.
Left out: the artifact's notes on how it changed from its draft (its changes section and each chapter's line on the draft), which record its editing, not the course.
Not linked, because their pages are not on this site yet: nothing.
The sketches' library calls are unchecked against any version and nothing in them was run, as the artifact says.
:::
