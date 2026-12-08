---
title: "Visualisation & Communication: a figure is a measurement instrument"
subtitle: "GeoStack · course 12 of 13 · 5 December 2026"
short_title: "12 · Visualisation & Communication"
description: "The first of the two Delivery courses, for everyone: modellers, Earth scientists and engineers. A figure or map that distorts area, hides uncertainty, uses a broken colour map or cannot be rebuilt from the pipeline is a bug. This course teaches perception and colour, honest maps, two kinds of uncertainty on display, figures as code, static web reports that need no server, and drawing the same numbers for different readers. Servers, identity, writes and feedback loops are the second Delivery course, Geo-Apps & Serving. The running example is heat extremes across Spain, from the databases course's station archive."
label: "course-visualisation"
date: "2026-12-05"
keywords: ["visualisation", "communication", "colour", "uncertainty", "maps"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The first of the two Delivery courses, for everyone: modellers, Earth scientists and engineers. A figure or map that distorts area, hides uncertainty, uses a broken colour map or cannot be rebuilt from the pipeline is a bug. This course teaches perception and colour, honest maps, two kinds of uncertainty on display, figures as code, static web reports that need no server, and drawing the same numbers for different readers. Servers, identity, writes and feedback loops are the second Delivery course, [Geo-Apps & Serving](#course-geo-apps). The running example is heat extremes across Spain, from the databases course's station archive.

+++

(course-visualisation-running-example)=
## The running example: heat extremes across Spain

The databases course keeps seventy years of Spanish daily maximum temperature, corrected and versioned. This course draws it: the hottest day each summer, heatwave days by province, and how hot a 50-year day is now and per degree of global warming, each with an honest picture of how sure we are. The same numbers go to three readers: a reviewer checking the extreme-value fit, a regional planner choosing a design temperature, and the public asking what it means for them. Every plate rebuilds from the archive's outputs, and a companion web page reads the same files with no server at all.

:::{figure} ../images/course_visualisation/scene.svg
:label: fig-course-visualisation-scene
:alt: A heat report: a map of Spain’s 50-year return levels in an equal-area projection with the Canaries inset and stippling; a return-level plot for Sevilla now and at +1 °C with its band; a fan chart of heatwave days; three readers; and the pipeline that rebuilds every plate
:width: 100%

A heat report: a map of Spain’s 50-year return levels in an equal-area projection with the Canaries inset and stippling; a return-level plot for Sevilla now and at +1 °C with its band; a fan chart of heatwave days; three readers; and the pipeline that rebuilds every plate.
The numbered markers are the six {term}`stages <stage>` of the running example, listed below.
:::

:::{table} The six stages of the running example, and the chapters that serve each.
:label: tbl-course-visualisation-stages
| Stage | What has to be right | Chapters |
| --- | --- | --- |
| 1 · Records | TXx, heatwave days and return levels from the station archive | [0](#course-visualisation-ch0), [6](#course-visualisation-ch6), [7](#course-visualisation-ch7) |
| 2 · Encoding | Position first; colour that is even and fair | [1](#course-visualisation-ch1), [2](#course-visualisation-ch2), [8](#course-visualisation-ch8), [11](#course-visualisation-ch11), [14](#course-visualisation-ch14) |
| 3 · Maps | Spain in equal area, the Canaries in an inset | [3](#course-visualisation-ch3), [5](#course-visualisation-ch5), [9](#course-visualisation-ch9), [12](#course-visualisation-ch12) |
| 4 · Uncertainty | Bands, palettes and stippling that say how sure | [4](#course-visualisation-ch4), [5](#course-visualisation-ch5), [6](#course-visualisation-ch6), [7](#course-visualisation-ch7) |
| 5 · Pipeline | Every plate rebuilt from the outputs | [8](#course-visualisation-ch8), [9](#course-visualisation-ch9), [10](#course-visualisation-ch10), [12](#course-visualisation-ch12) |
| 6 · Readers | A reviewer, a planner and the public | [0](#course-visualisation-ch0), [11](#course-visualisation-ch11), [13](#course-visualisation-ch13), [14](#course-visualisation-ch14) |
:::

Running-example data: the station archive of the [databases course](#course-databases) (AEMET OpenData, ECA&D, E-OBS, ERA5-Land). GeoBench cards: lnd.tx.extremes, lnd.tx.derive. Methane, ocean and fusion projects for this course are in the [capstone bank](#course-capstone-bank).

(course-visualisation-contents)=
## Fifteen chapters and a capstone

Read top to bottom: each chapter builds on the ones above it; choose a row to go to its chapter.

(fig-course-visualisation-contents)=
::::{div}
:class: gs-figure

<div class="gs-co-strata" aria-label="Chapters in order">
<a class="gs-co-layer gs-co-pro" href="#course-visualisation-ch0"><span class="gs-co-n">0</span><span class="gs-co-lt"><span class="gs-co-lname">A graphic is a measurement instrument</span><span class="gs-co-lshort">why figures are part of the science</span></span><span class="gs-co-lneeds">start here</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-visualisation-ch1"><span class="gs-co-n">1</span><span class="gs-co-lt"><span class="gs-co-lname">Visual channels</span><span class="gs-co-lshort">position before length before colour</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-visualisation-ch2"><span class="gs-co-n">2</span><span class="gs-co-lt"><span class="gs-co-lname">Colour</span><span class="gs-co-lshort">sequential, diverging, cyclic; colour-blind safe</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-visualisation-ch3"><span class="gs-co-n">3</span><span class="gs-co-lt"><span class="gs-co-lname">Honest maps</span><span class="gs-co-lshort">projection, scale, inset, legend</span></span><span class="gs-co-lneeds">builds on 2</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-visualisation-ch4"><span class="gs-co-n">4</span><span class="gs-co-lt"><span class="gs-co-lname">Two uncertainties</span><span class="gs-co-lshort">from the computation, and about the world</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-visualisation-ch5"><span class="gs-co-n">5</span><span class="gs-co-lt"><span class="gs-co-lname">Uncertainty on fields</span><span class="gs-co-lshort">value-suppressing palettes, stippling, exceedance maps</span></span><span class="gs-co-lneeds">builds on 2, 4</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-visualisation-ch6"><span class="gs-co-n">6</span><span class="gs-co-lt"><span class="gs-co-lname">Uncertainty on series and budgets</span><span class="gs-co-lshort">fan charts, predictive intervals, ensembles</span></span><span class="gs-co-lneeds">builds on 1, 4</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-visualisation-ch7"><span class="gs-co-n">7</span><span class="gs-co-lt"><span class="gs-co-lname">Extremes on display</span><span class="gs-co-lshort">return-level plots and their bands</span></span><span class="gs-co-lneeds">builds on 4, 6</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-visualisation-ch8"><span class="gs-co-n">8</span><span class="gs-co-lt"><span class="gs-co-lname">Declarative plots and small multiples</span><span class="gs-co-lshort">grammar of graphics</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-visualisation-ch9"><span class="gs-co-n">9</span><span class="gs-co-lt"><span class="gs-co-lname">Maps as code</span><span class="gs-co-lshort">rasters inside crisp vectors</span></span><span class="gs-co-lneeds">builds on 3, 8</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-visualisation-ch10"><span class="gs-co-n">10</span><span class="gs-co-lt"><span class="gs-co-lname">Regenerated by the pipeline</span><span class="gs-co-lshort">figures as build products</span></span><span class="gs-co-lneeds">builds on 8, 9</span></a>
<a class="gs-co-layer gs-co-int" href="#course-visualisation-ch11"><span class="gs-co-n">11</span><span class="gs-co-lt"><span class="gs-co-lname">When interaction helps</span><span class="gs-co-lshort">linked views, sliders, hover</span></span><span class="gs-co-lneeds">builds on 1, 8</span></a>
<a class="gs-co-layer gs-co-int" href="#course-visualisation-ch12"><span class="gs-co-n">12</span><span class="gs-co-lt"><span class="gs-co-lname">Static web reports</span><span class="gs-co-lshort">no backend: COG, Zarr, PMTiles read directly</span></span><span class="gs-co-lneeds">builds on 9, 11</span></a>
<a class="gs-co-layer gs-co-par" href="#course-visualisation-ch13"><span class="gs-co-n">13</span><span class="gs-co-lt"><span class="gs-co-lname">Three readers</span><span class="gs-co-lshort">a reviewer, a planner, the public</span></span><span class="gs-co-lneeds">builds on 5, 6, 7</span></a>
<a class="gs-co-layer gs-co-par" href="#course-visualisation-ch14"><span class="gs-co-n">14</span><span class="gs-co-lt"><span class="gs-co-lname">Accessibility</span><span class="gs-co-lshort">colour, contrast, text alternatives</span></span><span class="gs-co-lneeds">builds on 2, 13</span></a>
<a class="gs-co-layer gs-co-cap" href="#course-visualisation-capstone"><span class="gs-co-n">C</span><span class="gs-co-lt"><span class="gs-co-lname">a Spanish heat report</span><span class="gs-co-lshort">The capstone</span></span><span class="gs-co-lneeds">builds on every chapter</span></a>
</div>

<div class="gs-legend" aria-label="Parts">
<div><span class="gs-chip gs-co-pro"></span><span class="gs-who">Part I · Seeing</span></div>
<div><span class="gs-chip gs-co-cov"></span><span class="gs-who">Part II · Uncertainty on display</span></div>
<div><span class="gs-chip gs-co-lin"></span><span class="gs-who">Part III · Figures as code</span></div>
<div><span class="gs-chip gs-co-int"></span><span class="gs-who">Part IV · Exploring without a backend</span></div>
<div><span class="gs-chip gs-co-par"></span><span class="gs-who">Part V · Audience</span></div>
<div><span class="gs-chip gs-co-cap"></span><span class="gs-who">Capstone</span></div>
</div>

:::{div}
:class: gs-figcap
The chapters and the capstone in reading order, coloured by part; the right-hand column names the chapters each one builds on.
:::
::::

(course-visualisation-chain)=
## The chain

(fig-course-visualisation-chain)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-flow gs-co-chain

:::{div}
:class: gs-step gs-co-step gs-co-pro
{span .gs-name}`The reader's task` {span .gs-lvl}`ch. 0` {span .gs-q}`what must they be able to check?`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-pro
{span .gs-name}`Channels and colour` {span .gs-lvl}`ch. 1, 2` {span .gs-q}`position first; even steps in L\*`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-pro
{span .gs-name}`Honest maps` {span .gs-lvl}`ch. 3` {span .gs-q}`equal area; Canaries inset`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-cov
{span .gs-name}`Which uncertainty` {span .gs-lvl}`ch. 4` {span .gs-q}`computation or world`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-cov
{span .gs-name}`On fields, series and extremes` {span .gs-lvl}`ch. 5–7` {span .gs-q}`VSUP, fans, return-level bands`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`Figures as code` {span .gs-lvl}`ch. 8, 9` {span .gs-q}`small multiples; rasters in vectors`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`Rebuilt by the pipeline` {span .gs-lvl}`ch. 10` {span .gs-q}`provenance in every plate`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-int
{span .gs-name}`A page with no server` {span .gs-lvl}`ch. 11, 12` {span .gs-q}`COG, PMTiles, GeoParquet in the browser`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-par
{span .gs-name}`Three readers, all of them` {span .gs-lvl}`ch. 13, 14` {span .gs-q}`reviewer, planner, public; accessible`
:::

<div class="gs-arrow"></div>
<div class="gs-co-handover">and then</div>
<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-comp gs-step-dashed
{span .gs-name}`Then served with a backend` {span .gs-lvl}`Geo-Apps & Serving` {span .gs-q}`auth, writes and feedback loops`
:::
::::

:::{div}
:class: gs-figcap
Each box is one step from a reader's task to an honest, rebuildable figure, coloured by its part and labelled with the chapters that teach it.
The dashed box is where this course hands over.
:::
:::::

(course-visualisation-how-to-read)=
## How to read a chapter

The chain above goes from the reader's task through channels, colour and maps to uncertainty, figures as code, static pages and readers. Each box names the chapters that teach it.

Every chapter below has the same parts.

Heading line
: Whether the chapter is **core** or *elective*, its one-line gist, and the {term}`stages <stage>` of the running example it serves.

Lead
: One plain paragraph on what the chapter is for.

Builds on
: The chapters to read first.

Concepts, trade-offs, geoscience, ML
: What the chapter teaches, what each choice costs, and where it is used on real data and in machine learning.

Toolbox, GeoStack, the other courses and scales
: Folded: the libraries to use, where the topic stands in GeoStack today, the chapters of the other courses it touches, and how it changes across scales.

Pitfall
: What goes wrong on real data.

Build and sketch
: The {term}`build step` that adds the chapter's piece to the running example, and its {term}`sketch` in code, folded until you open it: a sentence defining the symbols, then a shapes header and, above each line, its equation in Unicode with its units in brackets, then its shape.
This is where the maths lives.

**core**: every chapter is core. Every card links the geospatial, scientific-ML, databases and Geo-Apps chapters it touches.

(course-visualisation-toolbox)=
## The reference toolbox

The Python libraries the sketches use.

:::{table} The reference toolbox.
:label: tbl-course-visualisation-toolbox
| Tool | Role | Use |
| --- | --- | --- |
| **Matplotlib and Cartopy** | Figures and maps as code | The base of every plate. |
| **seaborn objects and Altair** | Declarative plots and small multiples | Chapter 8. |
| **cmcrameri and colorspacious** | Colour maps and colour-vision checks | Chapters 2 and 14. |
| **ArviZ** | Posterior and predictive plots | Chapters 6 and 7. |
| **marimo, Quarto and Lonboard** | Static reports and maps in the browser | Chapters 12 and 13. |
| **pytest-mpl** | Figure tests | Chapter 10. |
:::

(course-visualisation-steps)=
## Where GeoStack meets this course

The stack makes the products; this course draws them.

:::{table} Where GeoStack meets this course.
:label: tbl-course-visualisation-steps
| Part of the stack | Where | Chapters | What this course adds |
| --- | --- | --- | --- |
| products | **xarray and GeoParquet outputs of the archive** | [0](#course-visualisation-ch0), [7](#course-visualisation-ch7) | Figures read products; they do not compute them. |
| pipelines | **pipekit, orchestration** | [10](#course-visualisation-ch10) | Plates as pipeline steps. |
| No home yet | **a shared figure style, VSUP palettes, figure provenance helpers** | [2](#course-visualisation-ch2), [5](#course-visualisation-ch5), [10](#course-visualisation-ch10) | Small library candidates. |
:::

(course-visualisation-trad)=
## From a traditional course to our chapters

Where each topic of a standard data-visualisation or scientific-graphics course lands here, with a resource to read alongside.

:::{table} From a traditional course to our chapters.
:label: tbl-course-visualisation-trad
| Traditional topic | Here | Free resource |
| --- | --- | --- |
| Visual perception and channels | [1](#course-visualisation-ch1), [2](#course-visualisation-ch2) | [Munzner, Visualization Analysis and Design (CRC)](https://www.cs.ubc.ca/~tmm/vadbook/) |
| Data visualisation fundamentals | [0](#course-visualisation-ch0), [1](#course-visualisation-ch1), [8](#course-visualisation-ch8), [13](#course-visualisation-ch13) | [Wilke, Fundamentals of Data Visualization](https://clauswilke.com/dataviz/) |
| Colour in science | [2](#course-visualisation-ch2), [14](#course-visualisation-ch14) | [Crameri et al., The misuse of colour in science communication (2020)](https://doi.org/10.1038/s41467-020-19160-7) |
| Uncertainty visualisation | [4](#course-visualisation-ch4), [5](#course-visualisation-ch5), [6](#course-visualisation-ch6) | [Correll et al., Value-Suppressing Uncertainty Palettes (2018)](https://doi.org/10.1145/3173574.3174216) |
| Extreme-value plots | [7](#course-visualisation-ch7) | [Coles, An Introduction to Statistical Modeling of Extreme Values (Springer)](https://link.springer.com/book/10.1007/978-1-4471-3675-0) |
| Scientific figures in Python | [8](#course-visualisation-ch8), [9](#course-visualisation-ch9), [10](#course-visualisation-ch10) | [Rougier, Scientific Visualization: Python + Matplotlib](https://github.com/rougier/scientific-visualization-book) |
| Maps, static web reports, readers | [3](#course-visualisation-ch3), [11](#course-visualisation-ch11), [12](#course-visualisation-ch12) |  |
:::

(course-visualisation-code-conventions)=
## Code conventions

Each card's sketch is its build step on the Spanish heat archive: a paragraph defining every symbol, a shapes header, then above each block the rule or equation it applies with units in brackets, as in `# z_T = μ − (σ/ξ)[1 − (−log(1 − 1/T))^(−ξ)] [°C]`. Colour maps come from cmcrameri (registered as `cmc.*`); helpers the sketches name but do not define are left for the student. Nothing has been run.

```{code-block} python
:caption: The imports every sketch assumes.
import altair as alt
import cartopy.crs as ccrs
import cmcrameri  # registers cmc.* colour maps
import geopandas as gpd
import matplotlib.colors as mcolors
import matplotlib.pyplot as plt
import numpy as np
import pytest
import seaborn.objects as so
import xarray as xr
from colorspacious import cspace_convert
from lonboard import BitmapTileLayer, Map, PolygonLayer, ScatterplotLayer
from scipy.stats import genextreme
```

(course-visualisation-part-1)=
## Part I · Seeing

What the eye reads well and badly; colour as a measurement; maps that do not lie about area.

(course-visualisation-ch0)=
### 0 · A graphic is a measurement instrument

**Core** · why figures are part of the science · stages 1 · Records, 6 · Readers

A thermometer that reads two degrees high is broken, even if it looks nice. A figure that exaggerates a trend or hides an error bar is broken in the same way.

Builds on
: nothing: start here

Concepts
: figures as instruments; the reader's task decides the figure; data–ink and honesty; what a figure must let the reader check; the failure modes this course fixes.

Trade-offs
: A figure that answers one question well usually answers others badly; a figure for everything answers nothing.

Geoscience
: The same Spanish heat numbers (TXx, heatwave days, 50-year return levels) can show a clear warming signal or a misleading one, depending on axis, colour and baseline.

ML
: Training curves, confusion matrices and calibration plots are instruments too, and break the same ways.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: Matplotlib.

In GeoStack
: GeoStack has no plotting library of its own; figures are made from xarray and GeoParquet products.

Geospatial foundations
: [0 · Why geospatial foundations: where and when, exactly](#course-geospatial-ch0)

Scientific ML
: [19 · Scores and benchmarks](#course-scientific-ml-ch19)

Databases
: [13 · Analytical queries](#course-databases-ch13)

Geo-apps and serving
: [0 · The seam](#course-geo-apps-ch0)

Across scales
: Station, province, Spain: the right figure changes with the scale of the question.
:::

:::{caution} Pitfall
A truncated axis that triples a trend; a baseline chosen to impress.
:::

::::{exercise} Build
:label: course-visualisation-build-0
:nonumber:
Draw the same Spanish heat trend three ways, one misleading, and say what each lets the reader check.
::::

::::{solution} course-visualisation-build-0
:class: dropdown
One trend drawn four ways. TXx is the annual maximum of daily maximum temperature, averaged over stations.

```python
# Shapes: 74 summers (1950–2023) of national mean TXx

# three honest versions of one trend, and one that misleads   [°C]
fig, axes = plt.subplots(1, 4, figsize=(14, 3), sharex=True)
axes[0].plot(years, txx)  # full range
axes[1].plot(years, txx - txx[years <= 1980].mean())  # anomaly vs 1950–1980
axes[2].plot(years, txx)
axes[2].set_ylim(txx.min() - 2, txx.max() + 2)
axes[3].plot(years[-15:], txx[-15:])  # cropped: looks steeper
axes[3].set_title("misleading: 15 years, tight axis")
```
::::

(course-visualisation-ch1)=
### 1 · Visual channels

**Core** · position before length before colour · stages 2 · Encoding

People judge positions along a line far better than shades of colour. Put what matters most on position.

Builds on
: [0 · A graphic is a measurement instrument](#course-visualisation-ch0)

Concepts
: Cleveland and McGill's ranking of channels; position, length, angle, area, luminance, hue; pre-attentive features; small multiples over overlays; aspect ratio and banking.

Trade-offs
: Position is precise and scarce; colour is plentiful and imprecise.

Geoscience
: Heatwave days per province as a dot plot on one axis, not as a coloured choropleth, when the reader must rank them.

ML
: Feature-importance bars and reliability diagrams read by position for the same reason.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: Matplotlib, seaborn.

In GeoStack
: —

Geospatial foundations
: none

Scientific ML
: [19 · Scores and benchmarks](#course-scientific-ml-ch19)

Databases
: [13 · Analytical queries](#course-databases-ch13)

Geo-apps and serving
: none

Across scales
: More series need position more, not more colours.
:::

:::{caution} Pitfall
Encoding the main comparison in hue.
:::

::::{exercise} Build
:label: course-visualisation-build-1
:nonumber:
Redraw a province choropleth of heatwave days as a ranked dot plot and compare the tasks each supports.
::::

::::{solution} course-visualisation-build-1
:class: dropdown
Two encodings of heatwave days per province.

```python
# Shapes: N_p = 50 provinces

# ranking task: position on one axis, sorted   [days yr⁻¹]
order = np.argsort(hw_days)
fig, (ax_map, ax_dot) = plt.subplots(1, 2, figsize=(12, 6))
provinces.assign(hw=hw_days).plot(column="hw", ax=ax_map, cmap="cmc.lajolla")
ax_dot.scatter(hw_days[order], np.arange(50))
ax_dot.set_yticks(np.arange(50), provinces.name.values[order], fontsize=7)
ax_dot.set_xlabel("heatwave days per year, 1991–2020")
```
::::

(course-visualisation-ch2)=
### 2 · Colour

**Core** · sequential, diverging, cyclic; colour-blind safe · stages 2 · Encoding

A rainbow invents edges that are not in the data. A good palette gets lighter as the number grows, evenly, for everyone.

Builds on
: [1 · Visual channels](#course-visualisation-ch1)

Concepts
: perceptually uniform colour spaces (CIELAB, CAM02-UCS); sequential, diverging and cyclic maps; why rainbow and jet fabricate boundaries; colour-vision deficiency testing; figure–ground on satellite basemaps.

Trade-offs
: A diverging map needs a meaningful midpoint; a sequential map hides the sign.

Geoscience
: Tmax anomalies in a diverging map centred on the 1981–2010 mean; return levels in a sequential map; day of year of the hottest day in a cyclic one.

ML
: The same rules for attention maps and residual plots.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: cmcrameri (Crameri's scientific colour maps), colorspacious.

In GeoStack
: —

Geospatial foundations
: none

Scientific ML
: none

Databases
: none

Geo-apps and serving
: [4 · GPU rendering](#course-geo-apps-ch4)

Across scales
: Colour maps must work at full resolution and at thumbnail size.
:::

:::{caution} Pitfall
Rainbow colour maps; diverging maps with an arbitrary midpoint.
:::

::::{exercise} Build
:label: course-visualisation-build-2
:nonumber:
Map Tmax anomalies with jet and with a diverging scientific colour map, and simulate both for colour-blind readers.
::::

::::{solution} course-visualisation-build-2
:class: dropdown
A diverging map of Tmax anomaly and a simulation for colour-blind readers.

```python
# Shapes: N_lat × N_lon Tmax anomaly   [°C]

# diverging, centred on zero; and jet for comparison
norm = mcolors.TwoSlopeNorm(vcenter=0.0, vmin=-4, vmax=4)
fig, axes = plt.subplots(1, 2)
axes[0].pcolormesh(lon, lat, anomaly, cmap="jet")
axes[1].pcolormesh(lon, lat, anomaly, cmap="cmc.vik", norm=norm)

# simulate deuteranopia on the rendered RGB   [–]
rgb = figure_to_rgb(fig)
deutan = cspace_convert(
    rgb, {"name": "sRGB1+CVD", "cvd_type": "deuteranomaly", "severity": 100}, "sRGB1"
)
```
::::

(course-visualisation-ch3)=
### 3 · Honest maps

**Core** · projection, scale, inset, legend · stages 3 · Maps

A map always distorts something. An honest one tells you what, and never lets distortion change the answer.

Builds on
: [2 · Colour](#course-visualisation-ch2)

Concepts
: equal-area against conformal choices; scale bars and graticules; insets for distant territory; classed against continuous legends; small multiples in time; projection metadata.

Trade-offs
: Equal-area maps are fair to totals and distort shape; conformal maps keep shape and inflate the north.

Geoscience
: Spain in an equal-area projection (ETRS89-LAEA) with the Canary Islands as an inset at their own scale and a labelled scale bar; heatwave days by province with classes chosen from the data.

ML
: Maps of model skill by region need the same care, or large regions dominate.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: Cartopy, pyproj.

In GeoStack
: Geospatial foundations teaches projections; this chapter teaches them on the page.

Geospatial foundations
: [4 · Coordinate reference systems in practice](#course-geospatial-ch4); [5 · Map projections for computing](#course-geospatial-ch5)

Scientific ML
: none

Databases
: none

Geo-apps and serving
: [4 · GPU rendering](#course-geo-apps-ch4)

Across scales
: National maps need equal area; local maps can be conformal.
:::

:::{caution} Pitfall
Mercator for national totals; the Canaries left out.
:::

::::{exercise} Build
:label: course-visualisation-build-3
:nonumber:
Map Spain in ETRS89-LAEA with the Canaries inset, a scale bar and classes chosen from the data.
::::

::::{solution} course-visualisation-build-3
:class: dropdown
An equal-area map of Spain with the Canary Islands inset.

```python
# Shapes: provinces as polygons; Canaries separately

# equal-area for counts and totals: ETRS89-LAEA (EPSG:3035)
crs = ccrs.LambertAzimuthalEqualArea(central_longitude=10, central_latitude=52)
fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(projection=crs)
peninsula.to_crs(3035).plot(
    column="hw_days", ax=ax, transform=crs, scheme="quantiles", k=5
)

# the Canaries at their own scale in an inset, never moved without saying so
inset = fig.add_axes([0.05, 0.05, 0.25, 0.2], projection=ccrs.PlateCarree())
canarias.plot(column="hw_days", ax=inset, scheme="quantiles", k=5)
add_scale_bar(ax, length_km=200)
```
::::

(course-visualisation-part-2)=
## Part II · Uncertainty on display

Two kinds of uncertainty, and how to show each on fields, series and extremes without hiding the signal.

(course-visualisation-ch4)=
### 4 · Two uncertainties

**Core** · from the computation, and about the world · stages 4 · Uncertainty

Some uncertainty comes from how we computed the answer (a coarse grid, a solver stopped early); some from what we cannot know about the world. They need different pictures.

Builds on
: [0 · A graphic is a measurement instrument](#course-visualisation-ch0)

Concepts
: numerical and discretisation error against aleatoric and epistemic uncertainty; sampling error of an extreme-value fit; which to show to whom; the vocabulary of the theory courses.

Trade-offs
: Showing both is honest and busy; showing one must say which.

Geoscience
: A 50-year return level has fitting uncertainty (a GEV fitted to 70 annual maxima) and station uncertainty (a moved thermometer); gridded products add interpolation error.

ML
: The same split as probabilistic numerics against Bayesian posteriors in scientific ML.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: xarray.

In GeoStack
: Error from the computation is numerical methods' and probabilistic numerics'; about the world, scientific ML's.

Geospatial foundations
: [16 · Accuracy and uncertainty of position](#course-geospatial-ch16)

Scientific ML
: [13 · Probabilistic numerics](#course-scientific-ml-ch13); [18 · Calibration](#course-scientific-ml-ch18)

Databases
: none

Geo-apps and serving
: none

Across scales
: Uncertainty grows as you zoom to a station and shrinks as you aggregate.
:::

:::{caution} Pitfall
One error bar that mixes both kinds and says neither.
:::

::::{exercise} Build
:label: course-visualisation-build-4
:nonumber:
List the uncertainties behind one 50-year return level and mark which come from the computation and which from the world.
::::

::::{solution} course-visualisation-build-4
:class: dropdown
The sources of uncertainty behind one 50-year return level $z_{50}$.

```python
# Shapes: one station's 50-year return level

# decompose the uncertainty of z₅₀ into its sources   [°C]
sources = {
    "GEV fitting (bootstrap of 70 annual maxima)": bootstrap_sd(annual_max),
    "station relocation (with vs without pre-1998 record)": abs(z50_all - z50_post),
    "homogenisation adjustment": abs(z50_raw - z50_adjusted),
    "gridded product interpolation (E-OBS vs station)": abs(z50_station - z50_eobs),
}
kind = {k: ("world" if "fitting" in k else "computation") for k in sources}
```
::::

(course-visualisation-ch5)=
### 5 · Uncertainty on fields

**Core** · value-suppressing palettes, stippling, exceedance maps · stages 3 · Maps, 4 · Uncertainty

Where you are unsure, make the colour quieter. The reader's eye then goes only where the map is confident.

Builds on
: [2 · Colour](#course-visualisation-ch2); [4 · Two uncertainties](#course-visualisation-ch4)

Concepts
: value-suppressing uncertainty palettes (VSUPs); stippling and hatching where a test fails; opacity by confidence; side-by-side quantile maps; probability-of-exceedance maps.

Trade-offs
: Bivariate encodings are compact and hard to read; side-by-side maps are easy and take twice the space.

Geoscience
: Return-level change per °C of warming on a VSUP, stippled where the 90 % interval includes zero; the probability that a summer day exceeds 40 °C.

ML
: Uncertainty overlays for segmentation and mapping models.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: Matplotlib, Cartopy.

In GeoStack
: —

Geospatial foundations
: [16 · Accuracy and uncertainty of position](#course-geospatial-ch16)

Scientific ML
: [18 · Calibration](#course-scientific-ml-ch18)

Databases
: none

Geo-apps and serving
: [4 · GPU rendering](#course-geo-apps-ch4)

Across scales
: Stippling density must change with zoom.
:::

:::{caution} Pitfall
Stippling so dense the field disappears.
:::

::::{exercise} Build
:label: course-visualisation-build-5
:nonumber:
Map return-level change on a VSUP, stippled where the interval includes zero.
::::

::::{solution} course-visualisation-build-5
:class: dropdown
A value-suppressing palette and stippling. $\Delta z_{50}$ is the change in $z_{50}$ per °C of global warming.

```python
# Shapes: N_lat × N_lon change Δz₅₀ per °C and its interval half-width

# VSUP: colour by value, suppressed toward grey as uncertainty grows
vsup_rgb = vsup_colors(delta_z50, halfwidth, values=(-0.5, 2.5), uncertainty=(0, 1.5))
ax.imshow(vsup_rgb, extent=extent, transform=crs)

# stipple where the 90 % interval includes zero
not_significant = (delta_lo <= 0) & (delta_hi >= 0)
ax.contourf(
    lon, lat, not_significant, levels=[0.5, 1.5], hatches=["..."], colors="none"
)
```
::::

(course-visualisation-ch6)=
### 6 · Uncertainty on series and budgets

**Core** · fan charts, predictive intervals, ensembles · stages 1 · Records, 4 · Uncertainty

A forecast is a fan, not a line. Draw the spread, and let the reader see how wide it is.

Builds on
: [1 · Visual channels](#course-visualisation-ch1); [4 · Two uncertainties](#course-visualisation-ch4)

Concepts
: fan charts; posterior predictive intervals; ensembles as spaghetti, then as quantile bands; trends with intervals; showing missing data honestly.

Trade-offs
: Spaghetti shows members and clutters; bands are calm and hide shape.

Geoscience
: Annual heatwave days at Sevilla since 1950 with a trend and its 90 % interval; summer TXx for Spain as a fan from a bootstrap.

ML
: Learning curves across seeds as bands.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: Matplotlib, ArviZ.

In GeoStack
: —

Geospatial foundations
: [12 · Time scales: UTC, TAI, GPS time and leap seconds](#course-geospatial-ch12)

Scientific ML
: [18 · Calibration](#course-scientific-ml-ch18)

Databases
: [4 · Time series](#course-databases-ch4); [13 · Analytical queries](#course-databases-ch13)

Geo-apps and serving
: none

Across scales
: Long records need bands; short ones can show every point.
:::

:::{caution} Pitfall
Ensembles drawn as fifty lines with no summary.
:::

::::{exercise} Build
:label: course-visualisation-build-6
:nonumber:
Draw Sevilla's heatwave days with a trend band, and Spain's TXx as a fan.
::::

::::{solution} course-visualisation-build-6
:class: dropdown
A trend with a bootstrap band, and a fan chart.

```python
# Shapes: 74 years at Sevilla; B = 2,000 bootstrap trend lines

# trend with a 90 % band   [days yr⁻¹]
fit = np.polyfit(years, hw_days, 1)
boot = np.array([np.polyfit(years, resample(hw_days), 1) for _ in range(2_000)])
lines = boot[:, 0, None] * years + boot[:, 1, None]
lo, hi = np.percentile(lines, [5, 95], axis=0)
ax.fill_between(years, lo, hi, alpha=0.25)
ax.plot(years, np.polyval(fit, years))
ax.scatter(years, hw_days, s=8)

# fan for national TXx: nested 50 %, 80 %, 90 % bands
for q, alpha in [(25, 0.4), (10, 0.25), (5, 0.15)]:
    lower, upper = np.percentile(fan, q, 0), np.percentile(fan, 100 - q, 0)
    ax2.fill_between(years, lower, upper, alpha=alpha)
```
::::

(course-visualisation-ch7)=
### 7 · Extremes on display

**Core** · return-level plots and their bands · stages 1 · Records, 4 · Uncertainty

How hot is a once-in-50-years day? Plot the answer against the return period, with the band, so a planner can read their own design level.

Builds on
: [4 · Two uncertainties](#course-visualisation-ch4); [6 · Uncertainty on series and budgets](#course-visualisation-ch6)

Concepts
: return-level plots on a log axis; probability plots and QQ plots for GEV fits; empirical points against the fitted curve; shifting curves under warming; communicating "1 in 50" honestly.

Trade-offs
: A log axis reads extremes and confuses lay readers; a table of three return periods is clearer for the public.

Geoscience
: Return levels at Sevilla, Madrid and Valencia now and at +1 °C, each with its confidence band and the observed annual maxima.

ML
: Tail calibration plots for probabilistic forecasts.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: Matplotlib, `scipy.stats`.

In GeoStack
: pyrox-xtreme fits; the figure is drawn here.

Geospatial foundations
: none

Scientific ML
: [6 · Beyond the Gaussian](#course-scientific-ml-ch6); [18 · Calibration](#course-scientific-ml-ch18)

Databases
: [13 · Analytical queries](#course-databases-ch13)

Geo-apps and serving
: none

Across scales
: Return periods beyond the record length need wider bands.
:::

:::{caution} Pitfall
Return periods read as "every 50 years".
:::

::::{exercise} Build
:label: course-visualisation-build-7
:nonumber:
Draw return-level plots for three cities now and at +1 °C with bands and observed maxima.
::::

::::{solution} course-visualisation-build-7
:class: dropdown
Return-level plots. $\mu$, $\sigma$ and $\xi$ are the GEV location, scale and shape; $T$ is the return period.

```python
# Shapes: return periods T = 2…200 years; three cities

# z_T = μ − (σ/ξ) [1 − (−log(1 − 1/T))^(−ξ)], with a bootstrap band   [°C]
periods = np.geomspace(2, 200, 60)
for city, (shape, loc, scale), band in fits:
    z = genextreme.isf(1 / periods, shape, loc, scale)
    ax.plot(periods, z, label=city)
    ax.fill_between(periods, band[0], band[1], alpha=0.2)
ax.set_xscale("log")
ax.scatter(empirical_periods(sevilla_max), np.sort(sevilla_max), s=10)
```
::::

(course-visualisation-part-3)=
## Part III · Figures as code

Every figure regenerated from the pipeline's outputs, never edited by hand.

(course-visualisation-ch8)=
### 8 · Declarative plots and small multiples

**Core** · grammar of graphics · stages 2 · Encoding, 5 · Pipeline

Say what the figure should show, not how to draw each line, and the same code makes one panel or forty.

Builds on
: [1 · Visual channels](#course-visualisation-ch1)

Concepts
: the grammar of graphics; facets and small multiples; shared scales; layout composition; annotation as data.

Trade-offs
: Declarative tools are fast and opinionated; Matplotlib is slow to write and draws anything.

Geoscience
: Fifty provinces' heatwave-day series as small multiples with shared axes, sorted by trend.

ML
: Faceted evaluation plots across regions and seeds.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: seaborn objects, Altair, plotnine.

In GeoStack
: —

Geospatial foundations
: none

Scientific ML
: none

Databases
: [13 · Analytical queries](#course-databases-ch13)

Geo-apps and serving
: none

Across scales
: Small multiples scale to dozens of panels, not hundreds.
:::

:::{caution} Pitfall
Free y-axes in small multiples that make small changes look large.
:::

::::{exercise} Build
:label: course-visualisation-build-8
:nonumber:
Draw fifty provinces as small multiples sorted by trend.
::::

::::{solution} course-visualisation-build-8
:class: dropdown
Small multiples with shared scales.

```python
# Shapes: 50 provinces × 74 years

# small multiples, shared y, sorted by trend   [days yr⁻¹]
order = trends.sort_values().index
(
    so.Plot(hw_long, x="year", y="hw_days")
    .facet(col="province", wrap=10, order=list(order))
    .add(so.Line(linewidth=0.8))
    .share(y=True)
    .layout(size=(16, 9))
    .save("hw_small_multiples.svg")
)
```
::::

(course-visualisation-ch9)=
### 9 · Maps as code

**Core** · rasters inside crisp vectors · stages 3 · Maps, 5 · Pipeline

A map is a figure with a projection. Write it as code so it can be rebuilt, and render the dense parts as pixels and the lines as vectors.

Builds on
: [3 · Honest maps](#course-visualisation-ch3); [8 · Declarative plots and small multiples](#course-visualisation-ch8)

Concepts
: Cartopy and rasterio plotting; rasterised fields inside vector axes, labels and coastlines; scale bars, insets and graticules as code; output for print and screen.

Trade-offs
: All-vector files are crisp and huge; all-raster files are small and blurry when zoomed.

Geoscience
: The return-level map of Spain with the Canaries inset, a scale bar, rasterised field and vector provinces, as one function.

ML
: —

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: Cartopy, Matplotlib, rioxarray.

In GeoStack
: —

Geospatial foundations
: [4 · Coordinate reference systems in practice](#course-geospatial-ch4); [8 · Georeferencing rasters](#course-geospatial-ch8)

Scientific ML
: none

Databases
: [3 · Snapshots](#course-databases-ch3); [20 · Object storage](#course-databases-ch20)

Geo-apps and serving
: none

Across scales
: Rasterise above a few thousand features.
:::

:::{caution} Pitfall
Vector-only maps of dense fields that crash viewers.
:::

::::{exercise} Build
:label: course-visualisation-build-9
:nonumber:
Write the return-level map of Spain as one function with rasterised field and vector provinces.
::::

::::{solution} course-visualisation-build-9
:class: dropdown
A map as one function: rasterised field, vector boundaries, inset and scale bar.

```python
# Shapes: return-level field (N_lat, N_lon); provinces as polygons


def plot_return_levels(field, provinces, canarias_field, out):
    fig = plt.figure(figsize=(8, 6))
    ax = fig.add_subplot(projection=LAEA)
    # dense field rasterised, everything else vector
    mesh = ax.pcolormesh(
        lon, lat, field, cmap="cmc.lajolla", transform=PC, rasterized=True
    )
    provinces.boundary.plot(ax=ax, linewidth=0.3, color="k", transform=LAEA)
    add_canarias_inset(fig, canarias_field)
    add_scale_bar(ax, length_km=200)
    fig.colorbar(mesh, label="50-year return level of Tmax [°C]")
    fig.savefig(out, dpi=300)
```
::::

(course-visualisation-ch10)=
### 10 · Regenerated by the pipeline

**Core** · figures as build products · stages 5 · Pipeline

If a number changes, the figure should change by itself. Figures are built like any other product, never fixed by hand.

Builds on
: [8 · Declarative plots and small multiples](#course-visualisation-ch8); [9 · Maps as code](#course-visualisation-ch9)

Concepts
: separating data reduction from styling; figures as pipeline steps; deterministic output; provenance in figure metadata; figure tests (image comparison).

Trade-offs
: Rebuilding every figure costs compute; hand-fixing one costs trust.

Geoscience
: Every plate of the heat report rebuilt nightly from the archive's outputs, with the data snapshot and commit in each PNG and SVG.

ML
: Model cards that regenerate from evaluation runs.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: pytest-mpl, Matplotlib metadata.

In GeoStack
: Orchestration runs it; engineering tests it.

Geospatial foundations
: [14 · Metadata conventions: CF, units and fill values](#course-geospatial-ch14)

Scientific ML
: none

Databases
: [18 · Versioning](#course-databases-ch18)

Geo-apps and serving
: [17 · Closing the loop](#course-geo-apps-ch17)

Across scales
: Nightly rebuilds scale with the number of plates.
:::

:::{caution} Pitfall
Figures edited by hand after export.
:::

::::{exercise} Build
:label: course-visualisation-build-10
:nonumber:
Make every plate a pipeline step with provenance metadata and an image-comparison test.
::::

::::{solution} course-visualisation-build-10
:class: dropdown
A figure as a pipeline step, with provenance and an image test.

```python
# Shapes: one plate per pipeline output

# a plate is a pipeline step: inputs → figure, with provenance in its metadata
def plate_return_levels(products: Path, out: Path) -> Path:
    field = xr.open_zarr(products / "return_levels.zarr").z50
    plot_return_levels(field, provinces, canarias, out)
    write_metadata(out, {"data_snapshot": snapshot_id(products), "commit": git_sha()})
    return out


# image-comparison test against the last approved version
@pytest.mark.mpl_image_compare(tolerance=2)
def test_plate_return_levels():
    return plate_return_levels_figure(fixture_products)
```
::::

(course-visualisation-part-4)=
## Part IV · Exploring without a backend

Interaction only where it adds insight, shipped as static pages that read cloud files directly.

(course-visualisation-ch11)=
### 11 · When interaction helps

**Core** · linked views, sliders, hover · stages 2 · Encoding, 6 · Readers

A slider is only worth it if moving it shows something a still picture cannot. Often a set of small pictures says more.

Builds on
: [1 · Visual channels](#course-visualisation-ch1); [8 · Declarative plots and small multiples](#course-visualisation-ch8)

Concepts
: linked brushing; time sliders; layer toggles; hover for provenance; overview first, zoom and filter, details on demand; when small multiples beat interaction.

Trade-offs
: Interaction hides states the reader never visits; static figures show every state at once.

Geoscience
: Brushing a year on the national heatwave series highlights the stations and the map for that summer.

ML
: Interactive error analysis of a model.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: Altair, Bokeh.

In GeoStack
: —

Geospatial foundations
: none

Scientific ML
: none

Databases
: none

Geo-apps and serving
: [3 · Spatial SQL in the browser](#course-geo-apps-ch3); [4 · GPU rendering](#course-geo-apps-ch4)

Across scales
: Interaction helps most when there are too many states for a page.
:::

:::{caution} Pitfall
Sliders where a small multiple would show all states.
:::

::::{exercise} Build
:label: course-visualisation-build-11
:nonumber:
Link a national series to the station map by brushing.
::::

::::{solution} course-visualisation-build-11
:class: dropdown
Linked brushing between a series and a map.

```python
# Shapes: national series (74,); station table

# brush a range of years on the series; the map shows those summers
brush = alt.selection_interval(encodings=["x"])
series = (
    alt.Chart(national).mark_line().encode(x="year:O", y="hw_days:Q").add_params(brush)
)
stations_map = (
    alt.Chart(station_years)
    .mark_circle()
    .encode(longitude="lon:Q", latitude="lat:Q", size="hw_days:Q")
    .transform_filter(brush)
)
(series & stations_map).save("linked.html")
```
::::

(course-visualisation-ch12)=
### 12 · Static web reports

**Core** · no backend: COG, Zarr, PMTiles read directly · stages 3 · Maps, 5 · Pipeline

A report can be a web page that reads its data straight from the cloud, with nothing to run on a server.

Builds on
: [9 · Maps as code](#course-visualisation-ch9); [11 · When interaction helps](#course-visualisation-ch11)

Concepts
: reactive notebooks exported as static pages; client-side maps reading COG, Zarr and PMTiles by HTTP range requests; Lonboard and `deck.gl` from Python; size budgets.

Trade-offs
: Static pages are cheap and permanent; anything that must be private or written to needs Geo-Apps & Serving.

Geoscience
: The heat report's companion page: a map of return levels from a COG, provinces from PMTiles, station series from GeoParquet, all read in the browser.

ML
: —

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: marimo, Lonboard, Quarto.

In GeoStack
: Reads what databases lays out; Geo-Apps & Serving takes over when it needs a server.

Geospatial foundations
: [11 · Resampling and reprojection](#course-geospatial-ch11); [15 · Global grids and tiling schemes](#course-geospatial-ch15)

Scientific ML
: none

Databases
: [20 · Object storage](#course-databases-ch20); [22 · Lakehouse tables](#course-databases-ch22)

Geo-apps and serving
: [0 · The seam](#course-geo-apps-ch0); [1 · HTTP for geo](#course-geo-apps-ch1); [2 · Files laid out for browsers](#course-geo-apps-ch2)

Across scales
: Range requests keep page weight flat as data grows.
:::

:::{caution} Pitfall
A static page that leaks private data, or downloads gigabytes.
:::

::::{exercise} Build
:label: course-visualisation-build-12
:nonumber:
Ship the companion page reading a COG, PMTiles and GeoParquet directly.
::::

::::{solution} course-visualisation-build-12
:class: dropdown
A static page that reads cloud files directly in the browser.

```python
# Shapes: one COG, one PMTiles file, one GeoParquet table, all on object storage

# a marimo page exported as static HTML: the browser reads the data directly
import marimo as mo

rl_layer = BitmapTileLayer(data="https://data.example.org/rl50/{z}/{x}/{y}.png")
provinces = PolygonLayer.from_geopandas(gpd.read_file("provinces.pmtiles"))
stations = ScatterplotLayer.from_geopandas(
    gpd.read_parquet("https://data.example.org/stations.parquet")
)
mo.ui.anywidget(Map([rl_layer, provinces, stations]))
# export: marimo export html-wasm report.py -o site/
```
::::

(course-visualisation-part-5)=
## Part V · Audience

The same numbers drawn for a reviewer, a planner and the public, readable by everyone.

(course-visualisation-ch13)=
### 13 · Three readers

**Core** · a reviewer, a planner, the public · stages 6 · Readers

A scientist wants to check, a planner wants a number to design for, the public wants to know what it means for them. Same data, three figures.

Builds on
: [5 · Uncertainty on fields](#course-visualisation-ch5); [6 · Uncertainty on series and budgets](#course-visualisation-ch6); [7 · Extremes on display](#course-visualisation-ch7)

Concepts
: the reader's task; levels of detail; what each reader must be able to check; plain-language annotations; avoiding false precision; the narrative arc of a report.

Trade-offs
: Detail for the reviewer is noise for the public; simplicity for the public is opacity for the reviewer.

Geoscience
: The same return levels as a QQ plot and band for the reviewer, a table of design temperatures by province for the planner, and "a 1-in-50 day in Sevilla is now about X °C" for the public.

ML
: Model reports for engineers, managers and users.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: Quarto.

In GeoStack
: —

Geospatial foundations
: none

Scientific ML
: [20 · Decisions](#course-scientific-ml-ch20)

Databases
: none

Geo-apps and serving
: none

Across scales
: The audience widens as detail falls.
:::

:::{caution} Pitfall
False precision for the public; oversimplification for reviewers.
:::

::::{exercise} Build
:label: course-visualisation-build-13
:nonumber:
Draw the same return levels for a reviewer, a planner and the public.
::::

::::{solution} course-visualisation-build-13
:class: dropdown
The same return levels for three readers.

```python
# Shapes: the same return levels, three figures

reviewer = qq_plot_with_band(sevilla_max, sevilla_fit)  # can they check the fit?
planner = (
    z50_by_province[["province", "z50_now", "z50_plus1C"]]
    .round(1)
    .to_markdown(index=False)  # a number to design for
)
public = (
    f"A 1-in-50-year summer day in Sevilla now reaches about "
    f"{z50['Sevilla']:.0f} °C, {dz['Sevilla']:.1f} °C hotter than in 1980."
)
```
::::

(course-visualisation-ch14)=
### 14 · Accessibility

**Core** · colour, contrast, text alternatives · stages 2 · Encoding, 6 · Readers

Not everyone sees colour the same way or sees at all. A good figure still works.

Builds on
: [2 · Colour](#course-visualisation-ch2); [13 · Three readers](#course-visualisation-ch13)

Concepts
: colour-vision deficiency simulation; contrast ratios; text alternatives and data tables; font size; reading order; testing with real users.

Trade-offs
: Every redundant encoding costs space; without one, some readers get nothing.

Geoscience
: The heat report checked for deuteranopia and protanopia, with alt text and a table behind every map.

ML
: —

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: colorspacious, axe-core.

In GeoStack
: —

Geospatial foundations
: none

Scientific ML
: none

Databases
: none

Geo-apps and serving
: [4 · GPU rendering](#course-geo-apps-ch4)

Across scales
: Accessibility costs the same at any scale.
:::

:::{caution} Pitfall
Colour as the only encoding.
:::

::::{exercise} Build
:label: course-visualisation-build-14
:nonumber:
Check the report for colour-vision deficiency and add alt text and tables.
::::

::::{solution} course-visualisation-build-14
:class: dropdown
Accessibility checks on every plate. $\Delta E$ is a colour difference in CIELAB.

```python
# Shapes: every plate in the report

for plate in plates:
    rgb = render(plate)
    for cvd in ("deuteranomaly", "protanomaly", "tritanomaly"):
        simulated = simulate_cvd(rgb, cvd, severity=100)
        assert min_delta_e(simulated, legend_classes(plate)) > 10
    # every map has a text alternative and a table behind it
    assert plate.alt_text and plate.data_table is not None
```
::::

(course-visualisation-paths)=
## Connections and paths

What each chapter builds on; nothing depends on a later chapter. The first route is the core course; the others serve particular readers.

Core course
: All chapters in order. [0](#course-visualisation-ch0) → [1](#course-visualisation-ch1) → [2](#course-visualisation-ch2) → [3](#course-visualisation-ch3) → [4](#course-visualisation-ch4) → [5](#course-visualisation-ch5) → [6](#course-visualisation-ch6) → [7](#course-visualisation-ch7) → [8](#course-visualisation-ch8) → [9](#course-visualisation-ch9) → [10](#course-visualisation-ch10) → [11](#course-visualisation-ch11) → [12](#course-visualisation-ch12) → [13](#course-visualisation-ch13) → [14](#course-visualisation-ch14)

Publication figures
: For papers and reviews. [0](#course-visualisation-ch0) → [1](#course-visualisation-ch1) → [2](#course-visualisation-ch2) → [3](#course-visualisation-ch3) → [4](#course-visualisation-ch4) → [5](#course-visualisation-ch5) → [6](#course-visualisation-ch6) → [7](#course-visualisation-ch7) → [8](#course-visualisation-ch8) → [9](#course-visualisation-ch9) → [10](#course-visualisation-ch10)

Reports for stakeholders
: For planners and the public. [0](#course-visualisation-ch0) → [1](#course-visualisation-ch1) → [2](#course-visualisation-ch2) → [3](#course-visualisation-ch3) → [7](#course-visualisation-ch7) → [12](#course-visualisation-ch12) → [13](#course-visualisation-ch13) → [14](#course-visualisation-ch14)

:::{table} What each chapter builds on and what builds on it.
:label: tbl-course-visualisation-dependencies
| Chapter | Builds on | Feeds |
| --- | --- | --- |
| [0 · A graphic is a measurement instrument](#course-visualisation-ch0) | — | 1, 4 |
| [1 · Visual channels](#course-visualisation-ch1) | 0 | 2, 6, 8, 11 |
| [2 · Colour](#course-visualisation-ch2) | 1 | 3, 5, 14 |
| [3 · Honest maps](#course-visualisation-ch3) | 2 | 9 |
| [4 · Two uncertainties](#course-visualisation-ch4) | 0 | 5, 6, 7 |
| [5 · Uncertainty on fields](#course-visualisation-ch5) | 2, 4 | 13 |
| [6 · Uncertainty on series and budgets](#course-visualisation-ch6) | 1, 4 | 7, 13 |
| [7 · Extremes on display](#course-visualisation-ch7) | 4, 6 | 13 |
| [8 · Declarative plots and small multiples](#course-visualisation-ch8) | 1 | 9, 10, 11 |
| [9 · Maps as code](#course-visualisation-ch9) | 3, 8 | 10, 12 |
| [10 · Regenerated by the pipeline](#course-visualisation-ch10) | 8, 9 | — |
| [11 · When interaction helps](#course-visualisation-ch11) | 1, 8 | 12 |
| [12 · Static web reports](#course-visualisation-ch12) | 9, 11 | — |
| [13 · Three readers](#course-visualisation-ch13) | 5, 6, 7 | 14 |
| [14 · Accessibility](#course-visualisation-ch14) | 2, 13 | — |
:::

(course-visualisation-boundary)=
## Where this course stops and the others start

This course owns perception, colour, uncertainty encodings, figures as code and static pages. Geo-Apps & Serving owns servers, identity, writes and feedback loops.

:::{table} Where this course stops and the others start.
:label: tbl-course-visualisation-boundary
| Course | It covers | This course covers |
| --- | --- | --- |
| **Geospatial foundations** | projections and datums as concepts | projections on the page |
| **Scientific ML** | posteriors, calibration | how to show them |
| **Databases** | storing and serving data | reading it for figures |
| **Geo-Apps & Serving** | servers, auth, writes, feedback loops | static pages and figures |
| **Orchestration and engineering** | running and testing pipelines | figures as one of their products |
:::

(course-visualisation-capstone)=
## Capstone: a Spanish heat report

Your {term}`capstone` is this course's row in the [land-extremes campaign](#campaign-land-extremes): six pieces, one per phase, from the station archive to return-level change per degree, each built on the phase before. The project below is where the row ends up. The course also has a row in the methane {term}`campaign`(#campaign-methane) and the [ocean-surface campaign](#campaign-ocean-surface).

::::{exercise} a Spanish heat report
:label: course-visualisation-capstone-project
:nonumber:
Publication plates and a no-backend web companion for Spanish heat extremes, rebuilt cleanly from the archive's outputs, honest about two kinds of uncertainty, and drawn for three readers. It is this course's cell in the [capstone bank](#course-capstone-bank) (card lnd.tx.derive).

- **Seeing.** Channels, colour and an honest equal-area map of Spain with the Canaries inset (1–3).
- **Uncertainty.** Each plate says which uncertainty it shows (4); fields on value-suppressing palettes with stippling, series as fans, extremes as return-level plots with bands (5–7).
- **As code.** Small multiples and maps as functions (8, 9), every plate a pipeline step with provenance and an image test (10).
- **No server.** A companion page with linked views, reading the COG, PMTiles and GeoParquet directly (11, 12).
- **Readers.** The same return levels for a reviewer, a planner and the public, checked for accessibility (13, 14).

Deliverable: the plates as SVG and PNG with provenance, the companion page, a three-reader summary, and an accessibility report. Data: the databases course's station archive.
::::

(course-visualisation-further-reading)=
## Further reading in GeoStack

- **The docs:** the [data-engineering lens](#lens-data-engineering), the [five lenses](#lens-five-lenses) and the [application stack](#app-application-stack).
- **The whole set:** [Maths for Earth Scientists](#course-maths), [geospatial foundations](#course-geospatial), [operators](#course-operators), [numerical methods](#course-numerical-methods), [mathematical modelling](#course-modelling), [scientific ML](#course-scientific-ml), [data structures](#course-data-structures), [algorithms](#course-algorithms), [databases](#course-databases), [orchestration](#course-orchestration), [engineering](#course-engineering), **visualisation & communication** and [geo-apps & serving](#course-geo-apps); all of them on the [course overview](#course-hub).

:::{admonition} Sources and status
:class: dropdown
From the artifact "Visualisation & Communication: a figure is a measurement instrument", draft of 5 December 2026, converted on 8 December 2026.
Every section, chapter, table and sketch of the artifact is here, in the artifact's order; the chapter cards' fields keep their wording.
Changed in conversion: the stage track and chapter chips became text and cross-references; the running-example scene became an SVG file with its own light and dark colours, its maths labels set as SVG text; "How to read a chapter card" describes this page's layout; the build steps became exercises and their sketches folded solutions.
Not linked, because their pages are not on this site yet: nothing.
The sketches' library calls are unchecked against any version and nothing in them was run, as the artifact says.
:::
