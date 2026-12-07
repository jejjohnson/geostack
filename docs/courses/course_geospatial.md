---
title: "Geospatial foundations: where and when, exactly"
subtitle: "GeoStack · course 2 of 13 · 5 December 2026"
short_title: "2 · Geospatial foundations"
description: "A foundation course beside Maths for Earth Scientists: the Earth's shape and heights, datums and reference frames, coordinate reference systems and their axis-order traps, projections and geodesics, how a raster and a swath are placed on the ground, viewing geometry, resampling, time scales and the Sun, metadata conventions, global grids and the error budget of a position. Its running example follows ocean altimetry over the Gulf Stream from a satellite's orbit to a map of sea-surface height."
label: "course-geospatial"
date: "2026-12-05"
keywords: ["geodesy", "coordinate reference systems", "georeferencing", "time scales", "altimetry", "Gulf Stream"]
numbering:
  figure: true
  table: true
  equation: true
abbreviations:
  SSH: sea-surface height
  SLA: sea-level anomaly
  MSS: mean sea surface
  MDT: mean dynamic topography
  ADT: absolute dynamic topography
  CRS: coordinate reference system
  ITRF: International Terrestrial Reference Frame
  ECEF: Earth-centred, Earth-fixed
  ENU: east, north, up
  DEM: digital elevation model
  UTC: Coordinated Universal Time
  TAI: International Atomic Time
  SWOT: Surface Water and Ocean Topography mission
  CMEMS: Copernicus Marine Environment Monitoring Service
---

+++ {"part": "abstract"}

A foundation course beside Maths for Earth Scientists.
The maths course teaches spherical trigonometry and projections as mathematics; this course teaches the practice every computing course leans on: the Earth's shape and heights, datums and reference frames, coordinate reference systems and their axis-order traps, projections and geodesics, how a raster and a swath are placed on the ground, viewing geometry, resampling, time scales and the Sun, metadata conventions, global grids and the error budget of a position.
It owns the concepts; storing, searching and querying them stay in data structures, algorithms and databases.
The running example is ocean altimetry over the Gulf Stream: from a satellite's orbit to a map of sea-surface height, asking at every step where, and when, exactly.

+++

(course-geospatial-running-example)=
## The running example: ocean altimetry over the Gulf Stream

An altimeter 1,336 km up times a radar pulse to the sea and back.
Subtract that range from the satellite's height and you have the sea surface, if you know the satellite's position in the right {term}`reference frame`, the right {term}`ellipsoid`, the {term}`geoid` under it, the tide at that second and the {term}`time scale` the clock kept.
The Gulf Stream's eddies are bumps of a few tens of centimetres; every one of those choices can move the answer by as much.
This course follows one pass and one SWOT {term}`swath` over the Gulf Stream from orbit to map, and asks at each step: where, and when, exactly?

:::{figure} ../images/course_geospatial/altimetry_scene.svg
:label: fig-course-geospatial-scene
:alt: Altimetry in cross-section: a satellite in a terrestrial frame measures range to the sea surface; heights above the ellipsoid, the geoid and the mean sea surface; an eddy bump; a tide gauge on moving land; the SWOT swath; time scales; along-track points and the gridded map.
:width: 100%

The running example in cross-section.
The satellite's orbit is known in ITRF; the radar range $R$ comes back from the sea; the sea surface sits on the geoid, the geoid on the ellipsoid, and a Gulf Stream eddy raises it by tens of centimetres.
A tide gauge on moving land, the SWOT swath with its nadir gap, the time scales the clocks keep, and the along-track points binned to a gridded map complete the chain.
The numbered markers are the six {term}`stages <stage>` of the running example.
:::

:::{table} The six stages of the running example, and the chapters that serve each.
:label: tbl-course-geospatial-stages

| Stage | What has to be right | Chapters |
| --- | --- | --- |
| 1 · Orbit | The satellite's position in a terrestrial frame, to a centimetre | [0](#course-geospatial-ch0), [3](#course-geospatial-ch3), [7](#course-geospatial-ch7) |
| 2 · Range | Radar range and its corrections, minus the tide | [0](#course-geospatial-ch0), [10](#course-geospatial-ch10), [13](#course-geospatial-ch13) |
| 3 · Heights | Ellipsoid, geoid, mean sea surface and dynamic topography | [0](#course-geospatial-ch0), [1](#course-geospatial-ch1), [2](#course-geospatial-ch2), [3](#course-geospatial-ch3), [14](#course-geospatial-ch14) |
| 4 · Tracks | Along-track points and the SWOT swath placed on the Earth | [4](#course-geospatial-ch4), [6](#course-geospatial-ch6), [8](#course-geospatial-ch8), [9](#course-geospatial-ch9), [10](#course-geospatial-ch10), [15](#course-geospatial-ch15) |
| 5 · Time | UTC, GPS and TAI; tides and the repeat orbit | [12](#course-geospatial-ch12), [13](#course-geospatial-ch13) |
| 6 · Grid | Onto a map of the Gulf Stream, with an error budget | [5](#course-geospatial-ch5), [6](#course-geospatial-ch6), [7](#course-geospatial-ch7), [11](#course-geospatial-ch11), [14](#course-geospatial-ch14), [15](#course-geospatial-ch15), [16](#course-geospatial-ch16) |
:::

Running-example data: CMEMS along-track L3 SLA and gridded L4 SSH; SWOT L2 LR SSH from AVISO and PO.DAAC; the CNES-CLS mean sea surface and MDT; EGM2008; tide gauges from PSMSL.
Its [GeoBench](#lens-geobench) card is `ocn.ssh.map`.
The methane story that began the course set is told at the top of the methane campaign.

(course-geospatial-contents)=
## Seventeen chapters and a capstone

Read top to bottom: each chapter builds on the ones above it; choose a row to go to its chapter.

(fig-course-geospatial-contents)=
::::{div}
:class: gs-figure

<div class="gs-co-strata" aria-label="Chapters in order, chapter 0 first">
<a class="gs-co-layer gs-co-pro" href="#course-geospatial-ch0"><span class="gs-co-n">0</span><span class="gs-co-lt"><span class="gs-co-lname">Why geospatial foundations: where and when, exactly</span><span class="gs-co-lshort">position, time and the errors that hide in both</span></span><span class="gs-co-lneeds">start here</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-geospatial-ch1"><span class="gs-co-n">1</span><span class="gs-co-lt"><span class="gs-co-lname">The Earth's shape: sphere, ellipsoid, geoid</span><span class="gs-co-lshort">three models of one surface</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-geospatial-ch2"><span class="gs-co-n">2</span><span class="gs-co-lt"><span class="gs-co-lname">Heights: ellipsoidal, orthometric and DEMs</span><span class="gs-co-lshort">height above what?</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-geospatial-ch3"><span class="gs-co-n">3</span><span class="gs-co-lt"><span class="gs-co-lname">Datums and reference frames</span><span class="gs-co-lshort">WGS84, ITRF, NAD83 and a moving crust</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-geospatial-ch4"><span class="gs-co-n">4</span><span class="gs-co-lt"><span class="gs-co-lname">Coordinate reference systems in practice</span><span class="gs-co-lshort">EPSG, WKT, PROJ and axis order</span></span><span class="gs-co-lneeds">builds on 3</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-geospatial-ch5"><span class="gs-co-n">5</span><span class="gs-co-lt"><span class="gs-co-lname">Map projections for computing</span><span class="gs-co-lshort">UTM, equal-area, polar and when to use each</span></span><span class="gs-co-lneeds">builds on 4</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-geospatial-ch6"><span class="gs-co-n">6</span><span class="gs-co-lt"><span class="gs-co-lname">Distance, area and direction on the ellipsoid</span><span class="gs-co-lshort">geodesics, azimuths and polygon areas</span></span><span class="gs-co-lneeds">builds on 1, 5</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-geospatial-ch7"><span class="gs-co-n">7</span><span class="gs-co-lt"><span class="gs-co-lname">Local frames: ENU, ECEF and directions</span><span class="gs-co-lshort">east, north, up and wind directions</span></span><span class="gs-co-lneeds">builds on 4</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-geospatial-ch8"><span class="gs-co-n">8</span><span class="gs-co-lt"><span class="gs-co-lname">Georeferencing rasters</span><span class="gs-co-lshort">affine transforms, pixel-is-area and the half-pixel shift</span></span><span class="gs-co-lneeds">builds on 4, 5</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-geospatial-ch9"><span class="gs-co-n">9</span><span class="gs-co-lt"><span class="gs-co-lname">Sensor geometry: swaths, angles and footprints</span><span class="gs-co-lshort">where the instrument was looking</span></span><span class="gs-co-lneeds">builds on 7, 8</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-geospatial-ch10"><span class="gs-co-n">10</span><span class="gs-co-lt"><span class="gs-co-lname">Terrain and parallax</span><span class="gs-co-lshort">orthorectification and plume height</span></span><span class="gs-co-lneeds">builds on 2, 9</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-geospatial-ch11"><span class="gs-co-n">11</span><span class="gs-co-lt"><span class="gs-co-lname">Resampling and reprojection</span><span class="gs-co-lshort">nearest, bilinear, conservative and what each preserves</span></span><span class="gs-co-lneeds">builds on 8</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-geospatial-ch12"><span class="gs-co-n">12</span><span class="gs-co-lt"><span class="gs-co-lname">Time scales: UTC, TAI, GPS time and leap seconds</span><span class="gs-co-lshort">what a timestamp means</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-geospatial-ch13"><span class="gs-co-n">13</span><span class="gs-co-lt"><span class="gs-co-lname">Solar and local time</span><span class="gs-co-lshort">overpass times, solar zenith and day length</span></span><span class="gs-co-lneeds">builds on 12, 7</span></a>
<a class="gs-co-layer gs-co-int" href="#course-geospatial-ch14"><span class="gs-co-n">14</span><span class="gs-co-lt"><span class="gs-co-lname">Metadata conventions: CF, units and fill values</span><span class="gs-co-lshort">how a file says what it holds</span></span><span class="gs-co-lneeds">builds on 4, 12</span></a>
<a class="gs-co-layer gs-co-int" href="#course-geospatial-ch15"><span class="gs-co-n">15</span><span class="gs-co-lt"><span class="gs-co-lname">Global grids and tiling schemes</span><span class="gs-co-lshort">MGRS, web tiles, H3 and HEALPix</span></span><span class="gs-co-lneeds">builds on 5, 8</span></a>
<a class="gs-co-layer gs-co-int" href="#course-geospatial-ch16"><span class="gs-co-n">16</span><span class="gs-co-lt"><span class="gs-co-lname">Accuracy and uncertainty of position</span><span class="gs-co-lshort">geolocation error, co-registration and their effect</span></span><span class="gs-co-lneeds">builds on 6, 9, 11</span></a>
<a class="gs-co-layer gs-co-cap" href="#course-geospatial-capstone"><span class="gs-co-n">C</span><span class="gs-co-lt"><span class="gs-co-lname">One pass, from orbit to map</span><span class="gs-co-lshort">A year of Gulf Stream altimetry, every height with its frame, time and error bar</span></span><span class="gs-co-lneeds">builds on 0–16</span></a>
</div>

<div class="gs-legend" aria-label="Parts">
<div><span class="gs-chip gs-co-pro"></span><span class="gs-who">Part I · The Earth's shape</span></div>
<div><span class="gs-chip gs-co-dif"></span><span class="gs-who">Part II · Coordinates</span></div>
<div><span class="gs-chip gs-co-cov"></span><span class="gs-who">Part III · Rasters and sensors</span></div>
<div><span class="gs-chip gs-co-lin"></span><span class="gs-who">Part IV · Time</span></div>
<div><span class="gs-chip gs-co-int"></span><span class="gs-who">Part V · Describing and checking</span></div>
<div><span class="gs-chip gs-co-cap"></span><span class="gs-who">Capstone</span></div>
</div>

:::{div}
:class: gs-figcap
The seventeen chapters and the capstone in reading order, coloured by part; the right-hand column names the chapters each one builds on.
:::
::::

(course-geospatial-chain)=
## The chain: from orbit to map

(fig-course-geospatial-chain)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-flow gs-co-chain

:::{div}
:class: gs-step gs-co-step gs-co-pro
{span .gs-name}`The Earth's shape` {span .gs-lvl}`ch. 1` {span .gs-q}`T/P and WGS84 ellipsoids, 0.7 m apart`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-pro
{span .gs-name}`Heights` {span .gs-lvl}`ch. 2` {span .gs-q}`$\mathrm{SSH} = N + \mathrm{MDT} + \mathrm{SLA}$`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-pro
{span .gs-name}`Frames and the permanent tide` {span .gs-lvl}`ch. 3` {span .gs-q}`ITRF2014, ITRF2020; tide systems`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Coordinates without traps` {span .gs-lvl}`ch. 4–7` {span .gs-q}`0–360 vs −180–180; 3-D CRS`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`Tracks and swaths placed` {span .gs-lvl}`ch. 8, 9` {span .gs-q}`points, swath, grid`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`Coast and resampling` {span .gs-lvl}`ch. 10, 11` {span .gs-q}`flag near land; bin, don't smooth`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-tra
{span .gs-name}`Times and tides` {span .gs-lvl}`ch. 12, 13` {span .gs-q}`UTC, GPS, TAI; M2 alias`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-int
{span .gs-name}`Written down and tiled` {span .gs-lvl}`ch. 14, 15` {span .gs-q}`CF heights; cycle and pass; HEALPix`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-int
{span .gs-name}`How sure` {span .gs-lvl}`ch. 16` {span .gs-q}`$\approx 3$ cm SSH, propagated to speed`
:::

<div class="gs-arrow"></div>
<div class="gs-co-handover">and then the computing courses take over</div>
<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-comp gs-step-dashed
{span .gs-name}`Then mapped and forecast` {span .gs-lvl}`scientific ML, numerical methods` {span .gs-q}`SSH mapping and the QG model`
:::
::::

:::{div}
:class: gs-figcap
Each box is one thing that must be right before a sea-surface height can be trusted, coloured by its part and labelled with the chapter that teaches it.
The dashed box is where this course hands over.
:::
:::::

(course-geospatial-how-to-read)=
## How to read a chapter

The chain above is everything that places a sea-surface height in space and time, from the Earth's shape to an error budget; each box names the chapter that teaches it.
Every chapter below has the same parts.

Heading line
: Whether the chapter is **core** (the course for anyone who handles geoscience data) or *elective*, its one-line gist, and the {term}`stages <stage>` of the running example it serves.

Lead
: One plain paragraph on what the chapter is for.

Builds on
: The chapters to read first.

Concepts, trade-offs, geoscience, ML
: What the chapter teaches, what each choice costs, and where it is used on real data and in machine learning.

Toolbox, GeoStack and the other courses
: Folded: the libraries to use, where the topic stands in GeoStack today, the maths modules and computing chapters it touches, and how it changes across scales.

Pitfall
: What goes wrong on real data.

Build and sketch
: The {term}`build step` that adds the chapter's piece to the running example, and its {term}`sketch` in code, folded until you open it: a sentence defining the symbols, then a shapes header and, above each line, its equation in Unicode with its units in brackets, then its shape.
This is where the maths lives.

(course-geospatial-toolbox)=
## The reference toolbox

The libraries the sketches use; PROJ is underneath them all.

:::{table} The libraries the sketches use.
:label: tbl-course-geospatial-toolbox
| Tool | Role | Use |
| --- | --- | --- |
| **pyproj and PROJ** | CRSs, transformations, geodesics | The reference for every coordinate operation. |
| **rasterio and GDAL** | Raster georeferencing and warping | Affine transforms, reprojection, DEMs. |
| **xarray, rioxarray, `cf_xarray`** | Labelled arrays with CRS and CF metadata | Coordinates, `grid_mapping`, units. |
| **shapely and geopandas** | Vector geometry | Points, polygons and buffers after projecting. |
| **astropy and pvlib** | Time scales and the Sun | TAI, GPS time, leap seconds, solar position. |
| **h3, healpy, mgrs, mercantile** | Global grids | Cells, tiles and their hierarchies. |
:::

(course-geospatial-geostack)=
## Where GeoStack meets this course

Where the stack already carries these concepts, and where it delegates them.

:::{table} The parts of GeoStack this course explains.
:label: tbl-course-geospatial-geostack
| Part of the stack | Where | Chapters | What this course adds |
| --- | --- | --- | --- |
| Carriers | **georeader, geotoolz, xarray** | [0](#course-geospatial-ch0), [4](#course-geospatial-ch4), [8](#course-geospatial-ch8), [14](#course-geospatial-ch14) | What the CRS, transform and metadata fields on each carrier mean. |
| Geometry | **`functax.geometry`** | [1](#course-geospatial-ch1), [7](#course-geospatial-ch7) | Unit vectors, ECEF and ENU frames already in the stack. |
| Interpolation | **`functax.interp`, the interpolation package** | [11](#course-geospatial-ch11) | Which scheme preserves what. |
| Not yet described | **datums, heights, time scales, solar geometry, position error** | [2](#course-geospatial-ch2), [3](#course-geospatial-ch3), [10](#course-geospatial-ch10), [12](#course-geospatial-ch12), [13](#course-geospatial-ch13), [16](#course-geospatial-ch16) | Concepts the stack delegates to PROJ, astropy or the sensors' L1B files. |
:::

(course-geospatial-traditional)=
## From a traditional course to our chapters

Where each topic of a standard geodesy, GIS or remote-sensing course lands here, with a free resource to read alongside.
The last row lists chapters a general course rarely covers.

:::{table} Traditional topics and the chapters that teach them.
:label: tbl-course-geospatial-traditional
| Traditional topic | Here | Free resource |
| --- | --- | --- |
| Geodesy | [1](#course-geospatial-ch1), [2](#course-geospatial-ch2), [3](#course-geospatial-ch3) | [NGA, Geodesy for the Layman](https://earth-info.nga.mil/) |
| Map projections | [5](#course-geospatial-ch5) | [Snyder, Map Projections: A Working Manual (USGS Professional Paper 1395)](https://pubs.usgs.gov/publication/pp1395) |
| Coordinate reference systems | [4](#course-geospatial-ch4) | [PROJ documentation](https://proj.org/) |
| Geodetic computation | [6](#course-geospatial-ch6) | [Karney, Algorithms for geodesics (J. Geodesy, 2013)](https://arxiv.org/abs/1109.4448) |
| GIS: vector and raster models | [8](#course-geospatial-ch8), [11](#course-geospatial-ch11) | [Pebesma and Bivand, Spatial Data Science](https://r-spatial.org/book/) |
| Raster georeferencing | [8](#course-geospatial-ch8) | [GDAL raster data model](https://gdal.org/en/stable/user/raster_data_model.html) |
| Remote-sensing geometry | [9](#course-geospatial-ch9), [10](#course-geospatial-ch10) | [NASA ARSET remote-sensing training](https://appliedsciences.nasa.gov/what-we-do/capacity-building/arset) |
| Time systems | [12](#course-geospatial-ch12) | [IERS: UTC and leap seconds](https://www.iers.org/) |
| Scientific data conventions | [14](#course-geospatial-ch14) | [CF Conventions](https://cfconventions.org/) |
| Discrete global grids | [15](#course-geospatial-ch15) | [H3 documentation](https://h3geo.org/) |
| Local frames, solar geometry, position error budgets | [7](#course-geospatial-ch7), [13](#course-geospatial-ch13), [16](#course-geospatial-ch16) |  |
:::

(course-geospatial-code-conventions)=
## Code conventions

Each chapter's sketch is its build step on Gulf Stream altimetry: a paragraph defining every symbol, a shapes header, then above each line the equation it computes in Unicode with its units in brackets, as in `# h = H + N   [m]`, and the shape it produces.
Longitude comes before latitude everywhere (`always_xy=True`), and times are UTC unless a line says otherwise.
Library calls use the public APIs of the packages imported below, unchecked against any version; helpers the sketches name but do not define are left for the student to write.
Numbers quoted for the Gulf Stream (ellipsoid offsets, error terms, alias periods) are approximate and should be checked.
Nothing has been run, and `[–]` marks a dimensionless quantity.

```{code-block} python
:caption: The imports every sketch assumes.
from zoneinfo import ZoneInfo

import geopandas as gpd
import h3
import healpy as hp
import mercantile
import mgrs
import numpy as np
import pandas as pd
import pvlib
import pyproj
import rasterio
import rioxarray  # registers the .rio accessor
import shapely
import shapely.ops
import xarray as xr
from astropy.time import Time
from pyproj import CRS, Geod, Proj, Transformer
from rasterio.warp import Resampling, reproject
from skimage.registration import phase_cross_correlation
```

(course-geospatial-part-1)=
## Part I · The Earth's shape

What the Earth's surface is, mathematically: a sphere, an ellipsoid, a geoid, and the datums and frames that pin coordinates to it.

(course-geospatial-ch0)=
### 0 · Why geospatial foundations: where and when, exactly

**Core** · position, time and the errors that hide in both · stages 1 · Orbit, 2 · Range, 3 · Heights

Two friends agree to meet "at the fountain at noon" and miss each other: one meant the other fountain, the other meant noon in a different time zone. Geospatial data fails the same way, quietly, by tens of metres and by hours.

Builds on
: nothing: start here

Concepts
: what a position is (a coordinate, a reference system, an epoch); what a time is (an instant on a time scale); the common silent failures (swapped axes, wrong datum, half-pixel shifts, local versus UTC time); the size of each error compared with a 60 m pixel and a 2 km attribution radius.

Trade-offs
: Every correction costs effort; skip one only when you have shown its error is smaller than what your question can tolerate.

Geoscience
: A 10 cm eddy measured from 1,336 km up needs every height, frame and time right to a centimetre; one wrong ellipsoid moves the whole ocean by 70 cm.

ML
: Training labels that are off by a pixel teach a segmentation network to draw plumes in the wrong place.

:::{dropdown} Toolbox, GeoStack and the other courses
Toolbox
: pyproj, rasterio, xarray, numpy datetime64.

In GeoStack
: georeader and geotoolz carry CRSs and transforms on their carriers; this course explains what those fields mean.

Maths for Earth Scientists
: [4 · Navigation and Crustal Geometry](#course-maths-m4)

Data structures
: [4 · Carriers](#course-data-structures-ch4)

Algorithms
: [5 · Spatial search](#course-algorithms-ch5); [14 · Collocation](#course-algorithms-ch14)

Databases
: [3 · Snapshots](#course-databases-ch3); [7 · Moving objects](#course-databases-ch7)

Across scales
: Errors that vanish at 1 km pixels dominate at 3 m pixels: the finer the data, the more this course matters.
:::

:::{caution} Pitfall
Assuming a coordinate is right because it plots; testing only on data in one CRS.
:::

::::{exercise} Build
:label: course-geospatial-build-0
:nonumber:
Compute SSH and SLA for one Gulf Stream pass from altitude, range and corrections, and show the effect of the wrong ellipsoid.
::::

::::{solution} course-geospatial-build-0
:class: dropdown
Sea-surface height from altimetry. $h_{\mathrm{sat}}$ is the satellite's altitude above the ellipsoid, $R$ the radar range, SLA the anomaly from the mean sea surface (MSS).

```python
# Shapes: N_t along-track points over the Gulf Stream box

# SSH = h_sat − R − Σ corrections, height above the reference ellipsoid   [m]
# (N_t,) → (N_t,)
ssh = altitude - range_ku - (dry_tropo + wet_tropo + iono + sea_state_bias + tides)

# SLA = SSH − MSS: a 10 cm eddy signal on a 1,336 km measurement   [m]
sla = ssh - mss_at_points

# one wrong assumption about the ellipsoid moves every value by ~0.7 m   [m]
wrong_by = ellipsoid_difference(lat_points).mean()
```
::::

(course-geospatial-ch1)=
### 1 · The Earth's shape: sphere, ellipsoid, geoid

**Core** · three models of one surface · stages 3 · Heights

Up close the Earth looks flat, from space it looks round, and measured carefully it is a slightly squashed ball with lumps. Each picture is right at its own scale, and each gives a slightly different answer for where you are.

Builds on
: [0 · Why geospatial foundations: where and when, exactly](#course-geospatial-ch0)

Concepts
: the sphere and its radius; the ellipsoid of revolution (semi-major axis a, flattening f, eccentricity e); geodetic versus geocentric latitude; the geoid as the equipotential surface of gravity that sea level follows; geoid undulation N; reference ellipsoids (GRS80, WGS84) and why they differ slightly.

Trade-offs
: A sphere is simple and errs by up to about 0.5 % in distance; the ellipsoid is exact enough for positions and needs iterative formulas; the geoid is needed only for heights.

Geoscience
: TOPEX/Poseidon and Jason heights are above the T/P ellipsoid, not WGS84: about 0.7 m apart, varying with latitude.

ML
: Global models on a sphere (spherical harmonics, HEALPix) assume the sphere; their outputs must be put back on the ellipsoid to compare with observations.

:::{dropdown} Toolbox, GeoStack and the other courses
Toolbox
: pyproj Geod and CRS, the EGM2008 geoid grid.

In GeoStack
: `functax.geometry` has `lonlat_to_unit` and `lonlat_to_ecef`; the ellipsoid parameters come from PROJ.

Maths for Earth Scientists
: [4 · Navigation and Crustal Geometry](#course-maths-m4); [10 · Forces and Fields](#course-maths-m10)

Data structures
: [9 · Grids and swaths](#course-data-structures-ch9)

Algorithms
: [8 · Geometry](#course-algorithms-ch8)

Databases
: none

Across scales
: The sphere suffices for global display; the ellipsoid for positions; the geoid for heights.
:::

:::{caution} Pitfall
Confusing geodetic and geocentric latitude; using a sphere where areas must be exact.
:::

::::{exercise} Build
:label: course-geospatial-build-1
:nonumber:
Convert heights between the T/P ellipsoid and WGS84 and plot the offset by latitude.
::::

::::{solution} course-geospatial-build-1
:class: dropdown
Two ellipsoids. T/P is the TOPEX/Poseidon reference ellipsoid; heights above it differ from WGS84 heights by about 0.7 m, depending on latitude.

```python
# Shapes: N_t points

# two ellipsoids: T/P (a = 6 378 136.3 m) and WGS84 (a = 6 378 137.0 m)   [m]
tp = pyproj.CRS.from_proj4("+proj=longlat +a=6378136.3 +rf=298.257 +no_defs")
wgs84 = pyproj.CRS.from_epsg(4979)

# the same point: height above each ellipsoid differs by ≈ 0.7 m   [m]
# (N_t,) → (N_t,)
to_wgs84 = pyproj.Transformer.from_crs(tp, wgs84, always_xy=True)
_, _, h_wgs84 = to_wgs84.transform(lon, lat, ssh_tp)
offset = h_wgs84 - ssh_tp
```
::::

(course-geospatial-ch2)=
### 2 · Heights: ellipsoidal, orthometric and DEMs

**Core** · height above what? · stages 3 · Heights

Ask how high a hill is and you need to say high above what: the sea, the middle of the Earth, or a smooth mathematical shell. GPS answers with the shell; maps answer with the sea; the two can disagree by tens of metres.

Builds on
: [1 · The Earth's shape: sphere, ellipsoid, geoid](#course-geospatial-ch1)

Concepts
: ellipsoidal height h, orthometric height H and geoid undulation N, with $h = H + N$; vertical datums (NAVD88, EGM96, EGM2008); digital elevation models (SRTM, Copernicus DEM) and their vertical references; depths below a datum; why satellites need terrain height for geolocation.

Trade-offs
: Ignoring the geoid is harmless for horizontal position and wrong by tens of metres for height; DEMs at 30 m resolve terrain but not buildings or tanks.

Geoscience
: Sea-surface height above the ellipsoid, the geoid, the mean sea surface and the mean dynamic topography: $\mathrm{SSH} = N + \mathrm{MDT} + \mathrm{SLA}$. Tide gauges measure against benchmarks on land that moves.

ML
: Elevation is a standard covariate in models; mixing DEMs on different vertical datums adds a silent bias.

:::{dropdown} Toolbox, GeoStack and the other courses
Toolbox
: pyproj with vertical CRSs, rasterio for DEMs, the Copernicus DEM.

In GeoStack
: Not yet described in GeoStack; DEM handling appears in the georeader readers.

Maths for Earth Scientists
: [4 · Navigation and Crustal Geometry](#course-maths-m4); [7 · Accumulation and Subsurface](#course-maths-m7)

Data structures
: [4 · Carriers](#course-data-structures-ch4)

Algorithms
: none

Databases
: [3 · Snapshots](#course-databases-ch3)

Across scales
: Geoid undulation varies slowly, over hundreds of kilometres; DEM errors vary pixel to pixel.
:::

:::{caution} Pitfall
Adding a GPS height to a DEM height without the geoid; mixing vertical datums.
:::

::::{exercise} Build
:label: course-geospatial-build-2
:nonumber:
Compute MDT and ADT over the box, and a tide gauge's relative and absolute sea-level rates.
::::

::::{solution} course-geospatial-build-2
:class: dropdown
The heights of altimetry. N is the geoid, MDT the mean dynamic topography, ADT the absolute dynamic topography, VLM vertical land motion.

```python
# Shapes: N_t points; grids of MSS, geoid N and MDT

# heights: SSH (above ellipsoid) = N (geoid) + MDT + SLA   [m]
# MDT = MSS − N;  ADT = SLA + MDT = SSH − N
geoid = interp_grid(egm2008, lon, lat)
mdt = interp_grid(mss_cnes_cls, lon, lat) - geoid
adt = sla + mdt

# a tide gauge measures sea level against its own benchmark, which moves   [m]
# relative sea level = absolute sea level − vertical land motion
relative_rate = absolute_rate_mm_yr - vlm_gnss_mm_yr
```
::::

(course-geospatial-ch3)=
### 3 · Datums and reference frames

**Core** · WGS84, ITRF, NAD83 and a moving crust · stages 1 · Orbit, 3 · Heights

A street address only means something if everyone uses the same street names. A datum is the agreed naming of the Earth's positions, and there are several, and the ground itself slowly moves beneath them.

Builds on
: [1 · The Earth's shape: sphere, ellipsoid, geoid](#course-geospatial-ch1)

Concepts
: datums versus reference frames; WGS84 and its realisations; ITRF and its epochs; plate-fixed datums (NAD83, ETRS89) and why they exist; datum transformations (Helmert, grid-based); coordinate epochs and plate motion of centimetres a year; when the difference matters.

Trade-offs
: At 60 m pixels, a one-metre datum difference is invisible; for ground surveys, facility registries and multi-year co-registration it is not.

Geoscience
: Orbits in ITRF2014 or ITRF2020; tide-free against mean-tide geoids; a few centimetres each, the size of the signal.

ML
: Datasets compiled over years from different datums carry systematic offsets that a model can learn as if they were signal.

:::{dropdown} Toolbox, GeoStack and the other courses
Toolbox
: pyproj Transformer with datum grids, PROJ data.

In GeoStack
: Not yet described in GeoStack; transformations are delegated to PROJ.

Maths for Earth Scientists
: [4 · Navigation and Crustal Geometry](#course-maths-m4)

Data structures
: none

Algorithms
: none

Databases
: [3 · Snapshots](#course-databases-ch3)

Across scales
: Plate motion accumulates: a few centimetres a year becomes a metre over decades.
:::

:::{caution} Pitfall
Treating WGS84 and NAD83 as identical in surveys; ignoring the coordinate epoch.
:::

::::{exercise} Build
:label: course-geospatial-build-3
:nonumber:
Transform an orbit between ITRF2014 and ITRF2020 at two epochs, and convert a geoid between tide systems.
::::

::::{solution} course-geospatial-build-3
:class: dropdown
Reference frames and the permanent tide.

```python
# Shapes: N_t points; epoch 2010.0 → 2024.0

# orbits in ITRF2014 vs ITRF2020: a time-dependent Helmert transformation   [m]
itrf14 = "+proj=cart +ellps=GRS80"
helmert = pyproj.Transformer.from_pipeline(
    "+proj=pipeline +step +init=ITRF2020:ITRF2014 +inv"
)
x20, y20, z20, _ = helmert.transform(x14, y14, z14, np.full_like(x14, 2024.0))

# permanent tide: tide-free and mean-tide geoids differ by a few to ~20 cm,
# varying with latitude; convert before subtracting a geoid from SSH   [m]
geoid_mean_tide = geoid_tide_free + permanent_tide_offset(lat, system="mean-tide")
```
::::

(course-geospatial-part-2)=
## Part II · Coordinates

How a position is written down and computed with: coordinate reference systems, projections, distances and local frames.

(course-geospatial-ch4)=
### 4 · Coordinate reference systems in practice

**Core** · EPSG, WKT, PROJ and axis order · stages 4 · Tracks

A coordinate is just two numbers; the coordinate reference system is the sentence that says what they mean. Lose the sentence and the numbers are useless, or worse, look fine and are wrong.

Builds on
: [3 · Datums and reference frames](#course-geospatial-ch3)

Concepts
: geographic, projected, geocentric and compound CRSs; EPSG codes, WKT2 and PROJJSON; the authority axis order of EPSG:4326 (latitude first) versus the traditional longitude-first order; transformations versus conversions; transformation accuracy and pipelines; CRS in GeoTIFF, NetCDF and GeoParquet.

Trade-offs
: Always storing longitude first is simple and must be enforced at every boundary; trusting each file's declared order is correct and fragile.

Geoscience
: Along-track longitudes in 0–360°, maps in −180–180°; heights need a 3-D CRS; the Gulf Stream box must not wrap.

ML
: Feature pipelines that mix degrees and metres in one column produce models that train and silently fail.

:::{dropdown} Toolbox, GeoStack and the other courses
Toolbox
: pyproj CRS and Transformer, rasterio CRS, GeoParquet metadata.

In GeoStack
: georeader and geotoolz carriers hold a CRS; xarray needs rioxarray or CF `grid_mapping` to carry one.

Maths for Earth Scientists
: [4 · Navigation and Crustal Geometry](#course-maths-m4)

Data structures
: [4 · Carriers](#course-data-structures-ch4); [8 · Vector geometry](#course-data-structures-ch8)

Algorithms
: none

Databases
: [3 · Snapshots](#course-databases-ch3); [22 · Lakehouse tables](#course-databases-ch22)

Across scales
: One CRS for a scene, one for a region, one for the globe: each change is a transformation to record.
:::

:::{caution} Pitfall
Latitude-first EPSG:4326; reprojecting without recording it; CRS lost when writing CSV.
:::

::::{exercise} Build
:label: course-geospatial-build-4
:nonumber:
Read a pass with 0–360° longitudes, fix the convention, and clip to the Gulf Stream box.
::::

::::{solution} course-geospatial-build-4
:class: dropdown
CRS traps for tracks: longitude conventions, axis order, 3-D CRSs.

```python
# Shapes: N_t points

# along-track longitudes come in [0, 360); maps want (−180, 180]   [°]
lon_180 = ((lon_360 + 180) % 360) - 180

# heights need a 3-D CRS: EPSG:4979 (lat, lon, h); always_xy puts lon first
to_ecef = pyproj.Transformer.from_crs(4979, 4978, always_xy=True)
x, y, z = to_ecef.transform(lon_180, lat, ssh)

# the Gulf Stream box must not wrap: 65–55° W is −65 to −55, never 295 to 305
inside = (lon_180 >= -65) & (lon_180 <= -55) & (lat >= 33) & (lat <= 43)
```
::::

(course-geospatial-ch5)=
### 5 · Map projections for computing

**Core** · UTM, equal-area, polar and when to use each · stages 6 · Grid

Peeling an orange and pressing the peel flat always tears or stretches it. Every map projection chooses what to stretch, so choose the one that keeps true what your computation needs.

Builds on
: [4 · Coordinate reference systems in practice](#course-geospatial-ch4)

Concepts
: conformal, equal-area and equidistant projections; scale factor and distortion; Transverse Mercator and the UTM zones; Lambert conformal conic and Albers equal-area; polar stereographic; Web Mercator for display only; choosing a projection for distance, area, direction or display.

Trade-offs
: One UTM zone keeps distances within about 0.1 % across its width; a region that straddles zones needs a custom projection or computation on the ellipsoid.

Geoscience
: Equal-area for heat content and eddy areas, azimuthal equidistant around an eddy for its radius, and Mercator's area error at 38° N.

ML
: Convolutional models on projected grids see shapes distorted differently in each zone; equal-area grids keep pixel weights equal in losses.

:::{dropdown} Toolbox, GeoStack and the other courses
Toolbox
: pyproj, cartopy for display.

In GeoStack
: Projections are delegated to PROJ through pyproj; carriers record which one is in use.

Maths for Earth Scientists
: [4 · Navigation and Crustal Geometry](#course-maths-m4)

Data structures
: [9 · Grids and swaths](#course-data-structures-ch9)

Algorithms
: [8 · Geometry](#course-algorithms-ch8); [14 · Collocation](#course-algorithms-ch14)

Databases
: [12 · Spatial queries](#course-databases-ch12)

Across scales
: Distortion grows with distance from a projection's centre line: pick by region size.
:::

:::{caution} Pitfall
Areas computed in Web Mercator; one UTM zone for a region that straddles two.
:::

::::{exercise} Build
:label: course-geospatial-build-5
:nonumber:
Compute an eddy's area in equal-area and in Mercator, and its radius in azimuthal equidistant.
::::

::::{solution} course-geospatial-build-5
:class: dropdown
Projections for the box: equal-area, azimuthal equidistant and Mercator's distortion.

```python
# Shapes: N_y × N_x map of the box

# equal-area (Lambert azimuthal, centred on the box) for areas and heat content
laea = pyproj.CRS.from_proj4("+proj=laea +lat_0=38 +lon_0=-60 +datum=WGS84")

# azimuthal equidistant centred on an eddy for its radius
aeqd = pyproj.CRS.from_proj4(f"+proj=aeqd +lat_0={eddy_lat} +lon_0={eddy_lon}")

# Mercator distorts area by sec²φ: about 1.6× at 38° N   [–]
scale = 1 / np.cos(np.deg2rad(38.0)) ** 2
```
::::

(course-geospatial-ch6)=
### 6 · Distance, area and direction on the ellipsoid

**Core** · geodesics, azimuths and polygon areas · stages 4 · Tracks, 6 · Grid

The shortest flight between two cities curves on a flat map. On the real, slightly squashed Earth, the shortest path and its length need a little more care, and a computer can give them to a millimetre.

Builds on
: [1 · The Earth's shape: sphere, ellipsoid, geoid](#course-geospatial-ch1); [5 · Map projections for computing](#course-geospatial-ch5)

Concepts
: great circles and the haversine formula; geodesics on the ellipsoid (Vincenty, Karney); forward and inverse problems; azimuths and bearings; the area of a polygon on the ellipsoid; buffers in metres around points given in degrees.

Trade-offs
: The haversine is fast and errs by up to about 0.5 %; Karney's geodesics are exact to nanometres at a few times the cost.

Geoscience
: Along-track spacing at 1 Hz (about 7 km), eddy areas and equivalent radii, all geodesic on WGS84.

ML
: Distance features and spatial cross-validation buffers are computed the same way; a buffer in degrees is not a buffer in metres.

:::{dropdown} Toolbox, GeoStack and the other courses
Toolbox
: pyproj Geod, shapely for planar work after projecting.

In GeoStack
: `functax.geometry` gives unit vectors and ECEF; geodesic distances come from pyproj.

Maths for Earth Scientists
: [4 · Navigation and Crustal Geometry](#course-maths-m4)

Data structures
: [8 · Vector geometry](#course-data-structures-ch8)

Algorithms
: [5 · Spatial search](#course-algorithms-ch5); [8 · Geometry](#course-algorithms-ch8)

Databases
: [12 · Spatial queries](#course-databases-ch12)

Across scales
: Sphere and ellipsoid agree within 0.5 %; the gap matters only at fine scales or long baselines.
:::

:::{caution} Pitfall
Buffers in degrees; haversine where millimetres matter; planar distance across zones.
:::

::::{exercise} Build
:label: course-geospatial-build-6
:nonumber:
Compute along-track spacing and an eddy's equivalent radius geodesically.
::::

::::{solution} course-geospatial-build-6
:class: dropdown
Geodesic distances and areas on WGS84.

```python
# Shapes: N_t points along one pass; one eddy contour

# along-track spacing at 1 Hz: geodesic distance between points   [km]
geod = pyproj.Geod(ellps="WGS84")
_, _, step_m = geod.inv(lon[:-1], lat[:-1], lon[1:], lat[1:])
spacing_km = step_m / 1e3

# eddy area and equivalent radius r = √(A/π)   [km², km]
area_m2, _ = geod.polygon_area_perimeter(contour_lon, contour_lat)
radius_km = np.sqrt(abs(area_m2) / np.pi) / 1e3
```
::::

(course-geospatial-ch7)=
### 7 · Local frames: ENU, ECEF and directions

*Elective* · east, north, up and wind directions · stages 1 · Orbit, 6 · Grid

Near you, the Earth looks flat: east, north and up. Far away, it is a ball in space. Converting between your little flat patch and the whole ball is how wind arrows and satellite viewing angles meet.

Builds on
: [4 · Coordinate reference systems in practice](#course-geospatial-ch4)

Concepts
: Earth-centred Earth-fixed coordinates; local east–north–up frames; rotating vectors between frames; meteorological versus mathematical wind direction; grid north versus true north and meridian convergence.

Trade-offs
: A local tangent plane is exact at its origin and drifts with distance; over a plume a few kilometres long it is more than accurate enough.

Geoscience
: Geostrophic velocity from SSH gradients in the local east–north frame; the satellite's position from ECEF to geodetic.

ML
: Wind components on rotated model grids must be rotated to east and north before they are features.

:::{dropdown} Toolbox, GeoStack and the other courses
Toolbox
: pyproj, numpy.

In GeoStack
: `functax.geometry` has `enu_basis` and `lonlat_to_ecef`.

Maths for Earth Scientists
: [4 · Navigation and Crustal Geometry](#course-maths-m4); [10 · Forces and Fields](#course-maths-m10)

Data structures
: [9 · Grids and swaths](#course-data-structures-ch9)

Algorithms
: [14 · Collocation](#course-algorithms-ch14)

Databases
: none

Across scales
: A tangent plane is good for kilometres; beyond that use ECEF or geodesics.
:::

:::{caution} Pitfall
Wind direction "from" taken as "to"; grid north taken as true north.
:::

::::{exercise} Build
:label: course-geospatial-build-7
:nonumber:
Compute geostrophic velocity from ADT in east–north components.
::::

::::{solution} course-geospatial-build-7
:class: dropdown
Local frames: geostrophic velocity in east–north, and satellite positions from ECEF.

```python
# Shapes: N_y × N_x ADT grid

# geostrophic velocity in the local east–north frame   [m s⁻¹]
# u = −(g/f) ∂η/∂y,  v = (g/f) ∂η/∂x, with dx = R cos φ dλ, dy = R dφ
f = 2 * 7.2921e-5 * np.sin(np.deg2rad(lat2d))
dx = 6_371e3 * np.cos(np.deg2rad(lat2d)) * np.deg2rad(dlon)
dy = 6_371e3 * np.deg2rad(dlat)
u = -9.81 / f * np.gradient(adt, axis=0) / dy
v = 9.81 / f * np.gradient(adt, axis=1) / dx

# satellite position ECEF → geodetic lat, lon, height   [°, °, m]
to_geodetic = pyproj.Transformer.from_crs(4978, 4979, always_xy=True)
sat_lon, sat_lat, sat_h = to_geodetic.transform(x_sat, y_sat, z_sat)
```
::::

(course-geospatial-part-3)=
## Part III · Rasters and sensors

How an image gets its place on the ground: georeferencing, viewing geometry, terrain, and moving pixels from one grid to another.

(course-geospatial-ch8)=
### 8 · Georeferencing rasters

**Core** · affine transforms, pixel-is-area and the half-pixel shift · stages 4 · Tracks

A photo is a grid of colours with no idea where it is. Georeferencing is the small recipe that tells each square of the grid which patch of ground it shows.

Builds on
: [4 · Coordinate reference systems in practice](#course-geospatial-ch4); [5 · Map projections for computing](#course-geospatial-ch5)

Concepts
: the affine geotransform (origin, pixel size, rotation); pixel-is-area versus pixel-is-point; pixel corners versus centres and the half-pixel shift; north-up and rotated grids; ground control points and geometry lookup tables; COG and NetCDF georeferencing.

Trade-offs
: An affine transform is six numbers and exact for map-projected grids; swaths need per-pixel coordinates or a lookup table.

Geoscience
: Three georeferencings of the same ocean: along-track points with their own coordinates, the SWOT swath with per-pixel latitude and longitude, and the L4 grid with an affine transform.

ML
: Image chips for training must carry their transforms, or labels and images drift apart when re-tiled.

:::{dropdown} Toolbox, GeoStack and the other courses
Toolbox
: rasterio, affine, rioxarray.

In GeoStack
: georeader and geotoolz carriers hold the transform; data structures chapter 9 stores it.

Maths for Earth Scientists
: [4 · Navigation and Crustal Geometry](#course-maths-m4)

Data structures
: [9 · Grids and swaths](#course-data-structures-ch9)

Algorithms
: [6 · Rasters](#course-algorithms-ch6)

Databases
: [5 · Fields over time](#course-databases-ch5); [20 · Object storage](#course-databases-ch20)

Across scales
: An affine transform covers a tile; a lookup table covers a swath; both scale to an archive.
:::

:::{caution} Pitfall
The half-pixel shift between corner and centre; a flipped y-axis.
:::

::::{exercise} Build
:label: course-geospatial-build-8
:nonumber:
Load a pass, a SWOT swath and an L4 grid over one eddy, each with its georeferencing.
::::

::::{solution} course-geospatial-build-8
:class: dropdown
Three georeferencings: points, a swath and a grid.

```python
# Shapes: along-track (N_t,); SWOT swath (N_line, N_pix); L4 grid (N_y, N_x)

# along-track: every point carries its own lat, lon and time
track = xr.open_dataset("SLA_l3_track.nc")[["sla_filtered", "latitude", "longitude"]]

# SWOT L2: per-pixel lat/lon arrays the shape of the data
swath = xr.open_dataset("SWOT_L2_LR_SSH_Expert.nc")
assert swath.latitude.shape == swath.ssh_karin.shape

# L4: a regular grid, an affine transform at 0.25°
transform = rasterio.transform.from_origin(-65.0, 43.0, 0.25, 0.25)
```
::::

(course-geospatial-ch9)=
### 9 · Sensor geometry: swaths, angles and footprints

**Core** · where the instrument was looking · stages 4 · Tracks

A camera on a moving platform sees a strip of ground. Where that strip lands, how large each pixel is, and which way the Sun shone on it all come from the geometry of the platform, the Earth and the Sun.

Builds on
: [7 · Local frames: ENU, ECEF and directions](#course-geospatial-ch7); [8 · Georeferencing rasters](#course-geospatial-ch8)

Concepts
: orbits and platforms (sun-synchronous, ISS); pushbroom and whiskbroom sensors; swath width and ground sampling distance; viewing zenith and azimuth; solar zenith and azimuth; footprint polygons; the air-mass factor of the light path.

Trade-offs
: Nadir pixels are smallest and least distorted; edge-of-swath pixels are larger and see through more air.

Geoscience
: SWOT's KaRIn swath: two 50 km sides, a 20 km nadir gap, incidence angles from a few degrees; the nadir altimeter's footprint of a few kilometres.

ML
: Viewing and solar angles are inputs to retrieval networks; leaving them out lets the network confuse geometry with gas.

:::{dropdown} Toolbox, GeoStack and the other courses
Toolbox
: numpy, pyproj, the sensors' L1B angle bands.

In GeoStack
: Angles are read by georeader; the radiative-transfer models in GeoModels use them.

Maths for Earth Scientists
: [4 · Navigation and Crustal Geometry](#course-maths-m4)

Data structures
: [9 · Grids and swaths](#course-data-structures-ch9)

Algorithms
: [13 · Spectral algorithms](#course-algorithms-ch13); [14 · Collocation](#course-algorithms-ch14)

Databases
: [7 · Moving objects](#course-databases-ch7)

Across scales
: Pixel size grows towards the swath edge; angles vary across every scene.
:::

:::{caution} Pitfall
Using scene-centre angles for every pixel; forgetting that the ISS overpass time varies.
:::

::::{exercise} Build
:label: course-geospatial-build-9
:nonumber:
Compute SWOT incidence angles and mask the nadir gap.
::::

::::{solution} course-geospatial-build-9
:class: dropdown
SWOT's swath geometry. H is the satellite altitude.

```python
# Shapes: SWOT swath, two 50 km sides with a 20 km nadir gap

# cross-track distance of each pixel from nadir   [km]
# (N_pix,)
cross_track = swath.cross_track_distance.values / 1e3

# incidence angle θ ≈ atan(d / H), H = 891 km   [°]
incidence = np.degrees(np.arctan(np.abs(cross_track) / 891.0))

# the nadir gap: no KaRIn data within 10 km of the ground track
valid = (np.abs(cross_track) >= 10) & (np.abs(cross_track) <= 60)
```
::::

(course-geospatial-ch10)=
### 10 · Terrain and parallax

*Elective* · orthorectification and plume height · stages 2 · Range, 4 · Tracks

Hold a finger in front of your face and close each eye in turn: it jumps. Anything above the ground, a hill or a plume, jumps the same way between two views, and that jump measures its height.

Builds on
: [2 · Heights: ellipsoidal, orthometric and DEMs](#course-geospatial-ch2); [9 · Sensor geometry: swaths, angles and footprints](#course-geospatial-ch9)

Concepts
: relief displacement; orthorectification with a DEM; parallax between viewing angles or bands; plume height from parallax; occlusion and shadow.

Trade-offs
: Orthorectifying with a 30 m DEM removes most terrain error; objects above the DEM (tanks, plumes) still shift.

Geoscience
: Near Cape Hatteras, land in the altimeter footprint contaminates the waveform; points within about 10 km of the coast are flagged.

ML
: Multi-view stereo and parallax features feed height models for clouds and plumes.

:::{dropdown} Toolbox, GeoStack and the other courses
Toolbox
: rasterio, a DEM, numpy.

In GeoStack
: Not yet described in GeoStack.

Maths for Earth Scientists
: [4 · Navigation and Crustal Geometry](#course-maths-m4)

Data structures
: [9 · Grids and swaths](#course-data-structures-ch9)

Algorithms
: [6 · Rasters](#course-algorithms-ch6)

Databases
: none

Across scales
: Parallax scales with height and viewing angle; negligible for flat ground at nadir.
:::

:::{caution} Pitfall
Assuming orthorectification also corrects objects above the terrain.
:::

::::{exercise} Build
:label: course-geospatial-build-10
:nonumber:
Flag coastal points near Cape Hatteras and compare SLA with and without them.
::::

::::{solution} course-geospatial-build-10
:class: dropdown
Coastal contamination near Cape Hatteras.

```python
# Shapes: N_t points near Cape Hatteras

# land in the footprint: distance to coast below the footprint radius   [km]
dist_coast_km = distance_to_coast(lon, lat)
contaminated = dist_coast_km < 10.0

# keep, flag or retrack: here, flag and drop for mapping
sla_open_ocean = np.where(contaminated, np.nan, sla)
```
::::

(course-geospatial-ch11)=
### 11 · Resampling and reprojection

**Core** · nearest, bilinear, conservative and what each preserves · stages 6 · Grid

Pouring water from a tray of small cups into a tray of big cups, you can copy the nearest cup, blend neighbours, or pour exactly. Only exact pouring keeps the total.

Builds on
: [8 · Georeferencing rasters](#course-geospatial-ch8)

Concepts
: warping with a forward or inverse map; nearest-neighbour, bilinear, cubic and Lanczos resampling; conservative (area-weighted) remapping; antialiasing when coarsening; categorical data; nodata at edges; error introduced by each.

Trade-offs
: Nearest keeps values and moves edges; bilinear smooths and blurs peaks; conservative keeps totals at higher cost.

Geoscience
: SWOT pixels and along-track points binned onto grids; bilinear resampling smooths the gradients that make currents.

ML
: Reprojecting labels with bilinear interpolation produces invalid classes; use nearest for masks and conservative for densities.

:::{dropdown} Toolbox, GeoStack and the other courses
Toolbox
: `rasterio.warp`, xESMF, pyresample.

In GeoStack
: `functax.interp` has conservative and 16 other schemes; the interpolation package design covers the rest.

Maths for Earth Scientists
: [7 · Accumulation and Subsurface](#course-maths-m7)

Data structures
: [9 · Grids and swaths](#course-data-structures-ch9)

Algorithms
: [14 · Collocation](#course-algorithms-ch14); [21 · Interpolation](#course-algorithms-ch21)

Databases
: [5 · Fields over time](#course-databases-ch5)

Across scales
: Resampling error grows with the ratio of pixel sizes; conservative remapping keeps totals at every scale.
:::

:::{caution} Pitfall
Bilinear resampling of masks or densities; coarsening without antialiasing.
:::

::::{exercise} Build
:label: course-geospatial-build-11
:nonumber:
Bin SWOT pixels to 0.05° and compare gradients after bilinear and block-mean resampling.
::::

::::{solution} course-geospatial-build-11
:class: dropdown
Binning swath pixels to a grid, and coarsening.

```python
# Shapes: SWOT pixels (N,); target grid (N_y, N_x) at 0.05°

# bin to the grid: mean of pixels in each cell   [m]
i = ((lat_px - 33.0) / 0.05).astype(int)
j = ((lon_px + 65.0) / 0.05).astype(int)
flat = i * nx + j
cell_mean = np.bincount(flat, weights=ssh_px, minlength=ny * nx) / np.maximum(
    np.bincount(flat, minlength=ny * nx), 1
)

# bilinear onto a coarser grid smooths gradients; cell means keep the mean
coarse = xr.DataArray(cell_mean.reshape(ny, nx)).coarsen(dim_0=5, dim_1=5).mean()
```
::::

(course-geospatial-part-4)=
## Part IV · Time

When, exactly: the time scales instruments use, and the Sun's position that every optical measurement depends on.

(course-geospatial-ch12)=
### 12 · Time scales: UTC, TAI, GPS time and leap seconds

**Core** · what a timestamp means · stages 5 · Time

Clocks drift and the Earth's spin wobbles, so the world keeps several clocks: a perfect atomic one, one kept in step with the Earth, and one for satellites. A timestamp only means something if you know which clock.

Builds on
: [0 · Why geospatial foundations: where and when, exactly](#course-geospatial-ch0)

Concepts
: TAI, UTC and leap seconds; GPS time and its offset from UTC; UT1 and Earth rotation; Unix time and its leap-second blindness; ISO 8601 and time zones; datetime64 precision; mission epochs in granule metadata.

Trade-offs
: Most work can use UTC throughout; orbit and geolocation code must convert carefully, because 18 s at orbital speed is over 100 km.

Geoscience
: Product times in seconds since 2000 (UTC); GPS time 18 s ahead; TAI 37 s; orbits computed in their own scale.

ML
: Time features in local time leak daylight-saving jumps into models; store UTC, derive local time explicitly.

:::{dropdown} Toolbox, GeoStack and the other courses
Toolbox
: numpy datetime64, pandas, `astropy.time`.

In GeoStack
: GeoStack uses numpy datetime64 and xarray time coordinates.

Maths for Earth Scientists
: [3 · Earth's Scales](#course-maths-m3); [9 · Cyclicity and Climate](#course-maths-m9)

Data structures
: [17 · Time structures](#course-data-structures-ch17)

Algorithms
: [10 · Irregular time](#course-algorithms-ch10)

Databases
: [4 · Time series](#course-databases-ch4)

Across scales
: Seconds matter for orbits, minutes for winds, days for inventories.
:::

:::{caution} Pitfall
Naive datetimes with no zone; Unix time across a leap second; daylight saving in features.
:::

::::{exercise} Build
:label: course-geospatial-build-12
:nonumber:
Convert product times to UTC, GPS and TAI.
::::

::::{solution} course-geospatial-build-12
:class: dropdown
Time scales in altimetry products.

```python
# Shapes: N_t times in seconds since 2000-01-01 00:00 (UTC)

# product time → datetime   [s]
t_utc = np.datetime64("2000-01-01") + (seconds * 1e9).astype("timedelta64[ns]")

# GPS time = UTC + 18 s since 2017; TAI = UTC + 37 s   [s]
t = Time(t_utc, scale="utc")
gps_minus_utc = (t.gps - (t.unix - 315_964_800)).mean()
tai = t.tai
```
::::

(course-geospatial-ch13)=
### 13 · Solar and local time

**Core** · overpass times, solar zenith and day length · stages 2 · Range, 5 · Time

A morning satellite and an afternoon satellite see the same field in different light. Where the Sun is in the sky depends on date, time and place, and it changes how strong every optical signal looks.

Builds on
: [12 · Time scales: UTC, TAI, GPS time and leap seconds](#course-geospatial-ch12); [7 · Local frames: ENU, ECEF and directions](#course-geospatial-ch7)

Concepts
: mean and apparent solar time, the equation of time; solar declination and hour angle; solar zenith and azimuth; local solar time of overpass for sun-synchronous orbits; seasonal changes in illumination.

Trade-offs
: A simple solar-position formula is good to a few tenths of a degree; precise ones are needed only for accurate radiometry.

Geoscience
: Ocean tides removed at each measurement's time; the 9.9156-day repeat aliases M2 into a period of about 62 days; each pass's local solar time.

ML
: Solar angles and local solar time are standard features; computing them from UTC and longitude avoids time-zone bugs.

:::{dropdown} Toolbox, GeoStack and the other courses
Toolbox
: pvlib or astropy, numpy.

In GeoStack
: Not yet in GeoStack; sensors' L1B products supply angles directly.

Maths for Earth Scientists
: [4 · Navigation and Crustal Geometry](#course-maths-m4); [9 · Cyclicity and Climate](#course-maths-m9)

Data structures
: none

Algorithms
: [10 · Irregular time](#course-algorithms-ch10); [13 · Spectral algorithms](#course-algorithms-ch13)

Databases
: none

Across scales
: Solar angles change by minutes across a scene and by tens of degrees across a year.
:::

:::{caution} Pitfall
Clock time used for solar time; the equation of time ignored for precise angles.
:::

::::{exercise} Build
:label: course-geospatial-build-13
:nonumber:
Remove the tide at each point and compute the M2 alias period of the repeat orbit.
::::

::::{solution} course-geospatial-build-13
:class: dropdown
Tides and local time; the M2 alias of a 9.9156-day repeat.

```python
# Shapes: N_t points

# ocean tide at each measurement time from a tide model (FES2014)   [m]
tide = fes_tide(lon, lat, t_utc)

# local solar time of each pass: alias of the tide by the 9.9156-day repeat   [h]
local_solar_hours = (t_utc.hour + t_utc.minute / 60 + lon / 15) % 24

# M2 aliased by Jason's repeat: period ≈ 62 days   [days]
m2_hours, repeat_days = 12.4206, 9.9156
alias = 1 / abs(repeat_days * 24 / m2_hours % 1 - 1) * repeat_days
```
::::

(course-geospatial-part-5)=
## Part V · Describing and checking

How a file says where and when its values are, the global grids that tile the Earth, and how wrong a position may be.

(course-geospatial-ch14)=
### 14 · Metadata conventions: CF, units and fill values

**Core** · how a file says what it holds · stages 3 · Heights, 6 · Grid

A label on a jar matters as much as what is inside. Metadata conventions are the agreed way to write the label, so any program can read where, when and what a value is.

Builds on
: [4 · Coordinate reference systems in practice](#course-geospatial-ch4); [12 · Time scales: UTC, TAI, GPS time and leap seconds](#course-geospatial-ch12)

Concepts
: the CF conventions: standard names, units, coordinates and bounds, `grid_mapping` for the CRS, time units and calendars; fill values and scale and offset packing; STAC and GeoParquet metadata as the same idea for catalogues and tables.

Trade-offs
: Following CF costs a few attributes per variable and makes files readable by every CF-aware tool.

Geoscience
: CF standard names that say which height a variable is: above sea level, above the geoid, or above the reference ellipsoid.

ML
: Dataset cards and model inputs are only reproducible if their units and coordinates are recorded the same way.

:::{dropdown} Toolbox, GeoStack and the other courses
Toolbox
: xarray, `cf_xarray`, pint-xarray.

In GeoStack
: xarray carriers in GeoStack follow CF where they write NetCDF or Zarr.

Maths for Earth Scientists
: [1 · Planetary Conditions](#course-maths-m1)

Data structures
: [4 · Carriers](#course-data-structures-ch4); [5 · Masks and flags](#course-data-structures-ch5)

Algorithms
: [1 · Quantities](#course-algorithms-ch1)

Databases
: [23 · Catalogues](#course-databases-ch23)

Across scales
: Conventions cost the same for one file as for a million, and only pay off at the million.
:::

:::{caution} Pitfall
Missing units; fill values read as data; scale and offset applied twice.
:::

::::{exercise} Build
:label: course-geospatial-build-14
:nonumber:
Write an L3 file with CF names that distinguish the three heights.
::::

::::{solution} course-geospatial-build-14
:class: dropdown
CF metadata that says which height a variable is.

```python
# Shapes: one L3 file

# CF: say which height it is, in which unit, with which fill value
ds["sla"].attrs.update(
    standard_name="sea_surface_height_above_sea_level",
    units="m",
    _FillValue=np.int32(2_147_483_647),
    scale_factor=0.001,
)
ds["adt"].attrs["standard_name"] = "sea_surface_height_above_geoid"
ds["ssh"].attrs["standard_name"] = "sea_surface_height_above_reference_ellipsoid"
ds.attrs["Conventions"] = "CF-1.10"
```
::::

(course-geospatial-ch15)=
### 15 · Global grids and tiling schemes

*Elective* · MGRS, web tiles, H3 and HEALPix · stages 4 · Tracks, 6 · Grid

Cutting a cake into equal slices is easy for a flat one and hard for a ball. Global grids are the different ways people slice the Earth, each with its own trade-off.

Builds on
: [5 · Map projections for computing](#course-geospatial-ch5); [8 · Georeferencing rasters](#course-geospatial-ch8)

Concepts
: MGRS and the Sentinel-2 tiling; Web Mercator XYZ tiles and zoom levels; discrete global grids: H3 hexagons, HEALPix equal-area pixels, S2 cells; parent–child hierarchies; equal area versus equal shape.

Trade-offs
: H3 has near-equal shapes and unequal areas; HEALPix has exactly equal areas and odd shapes; pick by whether totals or neighbourhoods matter more.

Geoscience
: Tracks named by cycle and pass, tiling the globe by repeat orbit; HEALPix for global statistics.

ML
: Global ML datasets are sampled and split on such grids; equal-area grids avoid oversampling high latitudes.

:::{dropdown} Toolbox, GeoStack and the other courses
Toolbox
: mgrs, mercantile, h3, healpy.

In GeoStack
: Data structures chapter 10 stores these grids; this chapter says what they are.

Maths for Earth Scientists
: [12 · Networks, Grids and Meshes](#course-maths-m12)

Data structures
: [10 · Meshes and global grids](#course-data-structures-ch10)

Algorithms
: [5 · Spatial search](#course-algorithms-ch5)

Databases
: [9 · Hierarchies](#course-databases-ch9); [25 · Hand-off to serving](#course-databases-ch25)

Across scales
: Every global grid is hierarchical: one index, many resolutions.
:::

:::{caution} Pitfall
Assuming H3 cells have equal area; tile coordinates with y flipped between schemes.
:::

::::{exercise} Build
:label: course-geospatial-build-15
:nonumber:
Index passes by (cycle, pass) and compute global SLA variability on HEALPix.
::::

::::{solution} course-geospatial-build-15
:class: dropdown
Tiling: tracks by cycle and pass; HEALPix for global statistics.

```python
# Shapes: passes and cycles; a global grid

# a track is (cycle, pass): the repeat orbit tiles the globe   [–]
key = (int(cycle), int(pass_number))

# HEALPix nside 64 for global statistics: equal-area cells   [–]
pix = hp.ang2pix(64, lon, lat, lonlat=True)
cell_rms = np.sqrt(np.bincount(pix, weights=sla**2) / np.maximum(np.bincount(pix), 1))
```
::::

(course-geospatial-ch16)=
### 16 · Accuracy and uncertainty of position

**Core** · geolocation error, co-registration and their effect · stages 6 · Grid

A dart lands near the bullseye, never exactly on it. Every position has an error, and the question is whether it is small enough for what you want to do with it.

Builds on
: [6 · Distance, area and direction on the ellipsoid](#course-geospatial-ch6); [9 · Sensor geometry: swaths, angles and footprints](#course-geospatial-ch9); [11 · Resampling and reprojection](#course-geospatial-ch11)

Concepts
: absolute geolocation accuracy; relative co-registration between images; error budgets that combine datum, geolocation, resampling and terrain errors; checking against ground control points; propagating position error into distances and attributions.

Trade-offs
: Co-registering images to each other is cheaper and often more useful than making each absolutely accurate.

Geoscience
: An SSH error budget of about 3 cm (orbit, troposphere, sea-state bias, tides, noise), propagated to geostrophic speed.

ML
: Label noise from misregistration sets a floor on how well a segmentation model can score.

:::{dropdown} Toolbox, GeoStack and the other courses
Toolbox
: numpy, scikit-image registration, ground control points.

In GeoStack
: Not yet described in GeoStack.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8)

Data structures
: none

Algorithms
: [14 · Collocation](#course-algorithms-ch14); [15 · Tracking](#course-algorithms-ch15)

Databases
: [19 · Data quality](#course-databases-ch19)

Across scales
: Relative errors shrink when images are co-registered; absolute ones do not.
:::

:::{caution} Pitfall
Treating position as exact; error budgets that add standard deviations linearly.
:::

::::{exercise} Build
:label: course-geospatial-build-16
:nonumber:
Build the SSH error budget and propagate it to geostrophic speed.
::::

::::{solution} course-geospatial-build-16
:class: dropdown
An SSH error budget and its effect on geostrophic speed. f is the Coriolis parameter, L the length scale.

```python
# Shapes: error terms at one point

# SSH error budget, independent terms added in quadrature   [cm]
terms = {
    "orbit": 1.5,
    "wet troposphere": 1.0,
    "sea-state bias": 2.0,
    "ionosphere": 0.5,
    "tides": 1.0,
    "noise": 1.5,
}
sigma_ssh = np.sqrt(sum(v**2 for v in terms.values()))

# propagated to geostrophic speed over 50 km at 38° N: σ_u = (g/f) √2 σ_η / L   [m s⁻¹]
f = 2 * 7.2921e-5 * np.sin(np.deg2rad(38.0))
sigma_u = 9.81 / f * np.sqrt(2) * sigma_ssh / 100 / 50e3
```
::::

(course-geospatial-paths)=
## Connections and paths

What each chapter builds on; nothing depends on a later chapter.
The first route is the core course; the others serve particular readers.

Core course
: The core chapters in order. [0](#course-geospatial-ch0) → [1](#course-geospatial-ch1) → [2](#course-geospatial-ch2) → [3](#course-geospatial-ch3) → [4](#course-geospatial-ch4) → [5](#course-geospatial-ch5) → [6](#course-geospatial-ch6) → [8](#course-geospatial-ch8) → [9](#course-geospatial-ch9) → [11](#course-geospatial-ch11) → [12](#course-geospatial-ch12) → [13](#course-geospatial-ch13) → [14](#course-geospatial-ch14) → [16](#course-geospatial-ch16)

Remote-sensing scientist
: From a scene to a correctly placed, timed and gridded product. [0](#course-geospatial-ch0) → [1](#course-geospatial-ch1) → [4](#course-geospatial-ch4) → [5](#course-geospatial-ch5) → [8](#course-geospatial-ch8) → [9](#course-geospatial-ch9) → [11](#course-geospatial-ch11) → [12](#course-geospatial-ch12) → [13](#course-geospatial-ch13) → [14](#course-geospatial-ch14) → [16](#course-geospatial-ch16)

Data engineer
: Reading anything without moving it. [0](#course-geospatial-ch0) → [4](#course-geospatial-ch4) → [6](#course-geospatial-ch6) → [8](#course-geospatial-ch8) → [11](#course-geospatial-ch11) → [12](#course-geospatial-ch12) → [14](#course-geospatial-ch14) → [15](#course-geospatial-ch15)

Field and facility data
: Matching ground records to satellites. [0](#course-geospatial-ch0) → [2](#course-geospatial-ch2) → [3](#course-geospatial-ch3) → [4](#course-geospatial-ch4) → [6](#course-geospatial-ch6) → [7](#course-geospatial-ch7) → [12](#course-geospatial-ch12) → [16](#course-geospatial-ch16)

:::{table} What each chapter builds on and what builds on it.
:label: tbl-course-geospatial-dependencies
| Chapter | Builds on | Feeds |
| --- | --- | --- |
| [0 · Why geospatial foundations: where and when, exactly](#course-geospatial-ch0) | — | 1, 12 |
| [1 · The Earth's shape: sphere, ellipsoid, geoid](#course-geospatial-ch1) | 0 | 2, 3, 6 |
| [2 · Heights: ellipsoidal, orthometric and DEMs](#course-geospatial-ch2) | 1 | 10 |
| [3 · Datums and reference frames](#course-geospatial-ch3) | 1 | 4 |
| [4 · Coordinate reference systems in practice](#course-geospatial-ch4) | 3 | 5, 7, 8, 14 |
| [5 · Map projections for computing](#course-geospatial-ch5) | 4 | 6, 8, 15 |
| [6 · Distance, area and direction on the ellipsoid](#course-geospatial-ch6) | 1, 5 | 16 |
| [7 · Local frames: ENU, ECEF and directions](#course-geospatial-ch7) | 4 | 9, 13 |
| [8 · Georeferencing rasters](#course-geospatial-ch8) | 4, 5 | 9, 11, 15 |
| [9 · Sensor geometry: swaths, angles and footprints](#course-geospatial-ch9) | 7, 8 | 10, 16 |
| [10 · Terrain and parallax](#course-geospatial-ch10) | 2, 9 | — |
| [11 · Resampling and reprojection](#course-geospatial-ch11) | 8 | 16 |
| [12 · Time scales: UTC, TAI, GPS time and leap seconds](#course-geospatial-ch12) | 0 | 13, 14 |
| [13 · Solar and local time](#course-geospatial-ch13) | 12, 7 | — |
| [14 · Metadata conventions: CF, units and fill values](#course-geospatial-ch14) | 4, 12 | — |
| [15 · Global grids and tiling schemes](#course-geospatial-ch15) | 5, 8 | — |
| [16 · Accuracy and uncertainty of position](#course-geospatial-ch16) | 6, 9, 11 | — |
:::

(course-geospatial-boundaries)=
## Where this course stops and the others start

This course owns the concepts and their traps; the maths course owns the geometry, and the computing courses own how positions and times are stored, searched and queried.

:::{table} What the neighbouring courses cover, and what this one adds.
:label: tbl-course-geospatial-boundaries
| Course | It covers | This course covers |
| --- | --- | --- |
| **Maths for Earth Scientists** | spherical trigonometry and projections as mathematics (Module 4) | the same geometry as practice: datums, EPSG codes, axis order, error budgets |
| **Data structures** | how CRSs, transforms, grids and global cells are stored | what those stored fields mean and when they are wrong |
| **Algorithms** | spatial search, geometry and reprojection algorithms and their cost | which projection, distance and resampling to use, and why |
| **Databases** | spatial indexes, spatial joins and catalogues | the coordinates and times those indexes are built on |
:::

(course-geospatial-capstone)=
## Capstone: one pass, from orbit to map

Your {term}`capstone` is this course's row in the ocean-surface {term}`campaign`: six pieces, one per {term}`phase`, from what each sensor sees to a reanalysis, region by region, each built on the phase before.
The project below is where the row ends up.
The course also has a row in the methane campaign and the land-extremes campaign, and the project is this course's cell in the capstone bank.

::::{exercise} One pass, from orbit to map
:label: course-geospatial-capstone-project
:nonumber:
Take a year of altimetry over the Gulf Stream and give every height a frame, an ellipsoid, a geoid, a time and an error bar a reviewer can check, from the orbit to a gridded map of the currents.

Heights
: SSH, SLA, MDT and ADT with the right ellipsoid and geoid ([1](#course-geospatial-ch1) to [3](#course-geospatial-ch3)).

Where
: Tracks and SWOT swaths placed and clipped without longitude traps ([4](#course-geospatial-ch4), [8](#course-geospatial-ch8), [9](#course-geospatial-ch9)), coastal points flagged ([10](#course-geospatial-ch10)).

When
: Every point on UTC with its tide removed, and the repeat orbit's aliases known ([12](#course-geospatial-ch12), [13](#course-geospatial-ch13)).

On a map
: Binned to grids ([11](#course-geospatial-ch11)), velocities in local frames ([7](#course-geospatial-ch7)), areas and radii geodesic ([5](#course-geospatial-ch5), [6](#course-geospatial-ch6)), written with CF names ([14](#course-geospatial-ch14)).

How sure
: An SSH error budget propagated to geostrophic speed ([16](#course-geospatial-ch16)).

**Deliverable:** a CF-compliant ADT and velocity map of the Gulf Stream for one month, a table of every correction and frame, and a one-page error budget.
**Data:** CMEMS L3 and L4, SWOT L2, CNES-CLS MSS and MDT, PSMSL tide gauges; scored on the [GeoBench](#lens-geobench) card `ocn.ssh.map`.
::::

(course-geospatial-further-reading)=
## Further reading in GeoStack

- **The lenses:** the [data-engineering lens](#lens-data-engineering), the [five lenses](#lens-five-lenses) and the [application stack](#app-application-stack).
- **The courses:** all thirteen, with how they fit together, on [the courses page](#course-hub).

:::{admonition} Sources and status
:class: dropdown
From the artifact "Geospatial foundations: where and when, exactly", draft of 5 December 2026, converted on 7 December 2026.
Every section, chapter, table and sketch of the artifact is here, in the artifact's order; the chapter cards' fields keep their wording.
Changed in conversion: the stage track and chapter chips became text and cross-references; the running-example scene became an SVG file with its own light and dark colours, its three maths labels set as SVG text; "How to read a chapter card" now describes this page's layout, and its stale line about the Permian example names the Gulf Stream instead; the build steps became exercises and their sketches folded solutions.
Not linked yet, because their pages have not moved: the other twelve courses, the maths modules and computing chapters each chapter names, the three campaigns and the capstone bank.
The sketches call no GeoStack library, so they carry no status markers; nothing in them was run, and the numbers quoted for the Gulf Stream are approximate, as the artifact says.
:::
