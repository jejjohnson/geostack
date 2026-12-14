---
title: "Problem classes: a whirlwind tour"
subtitle: "Design · extreme events framework · page 2 of 6 · working title, October 2026"
short_title: "Problem classes"
description: "Six kinds of geoscience problem, one shared structure. Each class is shown with what the sensor measures, what we estimate, what counts as normal, and what each stage of the framework does for it."
label: "design-extremes-classes"
date: 2026-10-01
keywords: ["extreme events", "framework", "discovery", "monitoring", "attribution", "analysis", "design"]
numbering:
  figure: true
  equation: true
---

+++ {"part": "abstract"}

Six kinds of geoscience problem, one shared structure. Each class is shown with what the sensor measures, what we estimate, what counts as normal, and what each stage of the framework does for it.

+++

:::{note} Running example
A methane plume over a monitored well pad in the Permian Basin, 14 September 2026.
:::

(design-extremes-classes-the-common-problem)=
## The common problem

Every problem class on this page is the same inverse problem with different ingredients.

Let $s$ be a location and $t$ a time. Let $y(s,t)$ be what the sensor measures: radiance spectra, SAR backscatter or phase, thermal brightness. Let $x(s,t)$ be the geophysical quantity we care about: a gas column, a sea surface temperature, a water fraction, a displacement. Let $H$ be the forward operator that maps state to measurement, such as a radiative transfer model, and $\varepsilon$ the measurement noise.

Inverting it gives an estimate $\hat{x}$ with uncertainty $\sigma$. Let $x_b(s,t)$ be the background: what the field would be without the event, such as clean-air columns, a day-of-year climatology or a pre-event image. The anomaly is

and an event is a connected region where the anomaly is significant, for a detection threshold $\kappa$:

Each problem class is defined by its choice of $y$, $H$, $x$ and $x_b$. In the running example, $y$ is Tanager SWIR radiance, $H$ a radiative transfer model, $x$ the methane column, and $x_b$ the surrounding clean-air column.

(design-extremes-classes-six-problem-classes)=
## Six problem classes

Each class lists its ingredients ($y$, $x$, $x_b$), concrete examples with sensors, and the four stages.

### Trace-gas enhancements

| Symbol | Is |
| --- | --- |
| $y$ | SWIR, thermal-IR or UV–visible spectra |
| $x$ | Column enhancement of a gas |
| $x_b$ | Surrounding clean-air column |

Examples:

- Methane (CH₄) from oil and gas, coal mines and landfills: Tanager, EMIT, EnMAP, Sentinel-2, Landsat, TROPOMI
- Carbon dioxide (CO₂) from power plants and cities: OCO-2/3, Tanager
- Nitrogen dioxide (NO₂) from power plants, cities and shipping lanes: TROPOMI, TEMPO
- Sulfur dioxide (SO₂) from volcanoes and smelters: TROPOMI
- Carbon monoxide (CO) from fires: TROPOMI
- Ammonia (NH₃) from feedlots and fertilizer: IASI, CrIS

Discovery
: New emitting sources

Monitoring
: Persistence at known sources

Attribution
: Facility and operator, volcano, farm

Analysis
: Emission rates, compared against inventories

### Field anomalies against climatology

| Symbol | Is |
| --- | --- |
| $y$ | Thermal-IR or microwave radiance, or a reanalysis field |
| $x$ | Sea or land surface temperature, soil moisture |
| $x_b$ | Day-of-year climatology, often its 90th percentile |

Examples:

- Marine heatwaves from OSTIA SST
- Atmospheric heatwaves from land surface temperature and ERA5 2 m temperature
- Droughts from SMAP soil moisture
- Marine cold spells

Discovery
: Onset of anomalous regions

Monitoring
: Duration and intensity over protected areas, fisheries and cities

Attribution
: Physical drivers: air–sea fluxes, blocking highs, advection

Analysis
: Intensity against climatology, return periods, trends

### Surface water and land change

| Symbol | Is |
| --- | --- |
| $y$ | SAR backscatter or optical reflectance |
| $x$ | Water fraction or land-cover class |
| $x_b$ | Pre-event reference image |

Examples:

- Floods from Sentinel-1
- Glacial lake outburst floods
- Landslides from Sentinel-2
- Deforestation
- Coastal erosion

Discovery
: Newly changed areas

Monitoring
: River reaches, settlements, forest concessions

Attribution
: Rainfall, snowmelt, dam release, clearing

Analysis
: Extent against return periods, exposed population and assets

### Fire

| Symbol | Is |
| --- | --- |
| $y$ | Mid- and thermal-IR radiance |
| $x$ | Fire radiative power, or burned fraction |
| $x_b$ | Ambient brightness temperature, or the pre-fire surface |

Examples:

- Active fires from VIIRS and MODIS
- Burned area from Sentinel-2
- Gas flaring from VIIRS night-time detections

Discovery
: New ignitions and flares

Monitoring
: Fire progression, flaring at known facilities

Attribution
: Lightning or human ignition, the facility behind a flare

Analysis
: Burned area and emissions

### Water-surface anomalies

| Symbol | Is |
| --- | --- |
| $y$ | Visible reflectance, or SAR backscatter for slicks |
| $x$ | Chlorophyll, a floating-material index, or slick presence |
| $x_b$ | Seasonal clean-water state |

Examples:

- Harmful algal blooms from Sentinel-3 OLCI
- Sargassum rafts
- Cyanobacteria in lakes
- Oil spills from Sentinel-1
- River sediment plumes

Discovery
: New bloom patches and slicks

Monitoring
: Coastlines, aquaculture areas, shipping lanes

Attribution
: Nutrient runoff and upwelling, or the ship or platform behind a spill

Analysis
: Extent, duration and volume

### Ground deformation

| Symbol | Is |
| --- | --- |
| $y$ | SAR interferometric phase (InSAR) |
| $x$ | Surface displacement |
| $x_b$ | Stable reference, or the long-term trend |

Examples:

- Volcanic uplift
- Earthquake ruptures
- Subsidence from groundwater or oil extraction
- Slow-moving landslides

Discovery
: New deforming areas

Monitoring
: Volcanoes, cities, infrastructure

Attribution
: Magma intrusion, fluid extraction or injection

Analysis
: Deformation rates and source models

(design-extremes-classes-classes-share-entities)=
## Classes share entities

A single oil and gas facility can emit methane, flare gas and cause subsidence through extraction. A wildfire shows up both as fire and as a carbon monoxide plume. This is why entities live in one shared table, not one per class.

(design-extremes-classes-open-questions)=
## Open questions

Field anomalies often skip the inversion. A heatwave is detected directly on an SST product or reanalysis field, so $H$ is effectively the identity and the real work is in the climatology $x_b$.

The event definition above has no explicit duration condition. Many real definitions require one: the standard marine heatwave definition needs at least five consecutive days above the 90th-percentile climatology. [Page 5](#design-extremes-monitoring) resolves this: a detection is one significant anomaly in one observation, and an event is an episode with a start and an end built from detections, so a duration condition is simply a rule on the event.

The framework's pages: [The point](#design-extremes) · **Problem classes** · [Discovery](#design-extremes-discovery) · [Monitoring](#design-extremes-monitoring) · [Attribution](#design-extremes-attribution) · [Analysis](#design-extremes-analysis).

:::{admonition} Sources and status
:class: dropdown
From the artifact "Extreme events framework: problem classes", page 2 of the design doc, October 2026, converted on 8 December 2026. Draft. Companion Markdown: 02-problem-classes.md
Every section of the page is here, in its order. Changed in conversion: the stage lists became live flow figures, with their examples listed after them; the maths, rendered in the browser by the source, is MyST maths; the decorative field of isolines at the top of the page is left out.
Not linked, because their pages are not on this site yet: nothing.
:::
