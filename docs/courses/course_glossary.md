---
title: "Course glossary"
subtitle: "GeoStack · courses · the words the courses share, defined once"
short_title: "Glossary"
description: "The vocabulary of the GeoStack courses, defined once: how a course is built (running example, stage, chapter, build step, sketch, capstone, campaign, phase) and the terms several courses lean on. Every course page links its first use of a term here."
label: "course-glossary"
date: "2026-12-07"
keywords: ["glossary", "courses", "vocabulary"]
---

+++ {"part": "abstract"}

The vocabulary of the GeoStack courses, defined once.
The first group is how a course is built; the second is the geoscience every course leans on.
A course page links its first use of a term here, so a reader can check a word without leaving the page.

+++

(course-glossary-courses)=
## How a course is built

:::{glossary}
Running example
: The one problem a course follows from its first chapter to its capstone, drawn as a scene at the top of the course with numbered stages. Each course has its own, taken from one of the GeoStack applications.

Stage
: One step of a course's running example, numbered on its scene. A chapter names the stages it serves.

Core chapter
: A chapter that belongs to the standard course in its subject; the core chapters, read in order, make up the course for anyone who handles geoscience data.

Elective chapter
: A chapter that serves geoscience data, modelling or a platform beyond the standard course.

Build step
: The task at the end of a chapter that adds the chapter's piece to the running example.

Sketch
: A build step written as code: a sentence defining the symbols, a shapes header, then above each line its equation in Unicode with its units, then its shape. The sketches are not run.

Capstone
: A course's final project: its row in a campaign, one piece per phase.

Campaign
: One GeoStack application worked through six phases, each with its own data, model, pipeline and app; every course has a row in it.

Phase
: One of a campaign's six steps: explore, reference, learn, monitor, attribute, analyse.

Capstone bank
: The entry point to the campaigns, listing every course's project in each application: [the capstone bank](#course-capstone-bank).
:::

(course-glossary-geoscience)=
## Geoscience the courses share

:::{glossary}
Ellipsoid
: The smooth surface of revolution, set by a semi-major axis and a flattening, that positions and ellipsoidal heights are measured on; WGS84 and GRS80 are two.

Geoid
: The surface of equal gravity potential that mean sea level would follow without currents or tides; its height above the ellipsoid is the geoid undulation $N$.

Reference frame
: A realisation of a reference system by coordinates of real stations at an epoch, such as ITRF2020; the ground moves within it by centimetres a year.

Datum
: The agreed tie between coordinates and the Earth: an ellipsoid and how it is placed. A plate-fixed datum such as NAD83 moves with its continent.

Coordinate reference system
: A datum, a coordinate system and, if the coordinates are flat, a projection, usually named by an EPSG code. Its axis order is part of its definition.

Swath
: The strip of ground an instrument images as it moves, sampled in the instrument's own rows and columns rather than on a map grid.

Time scale
: A way of counting time: UTC with its leap seconds, TAI without them, GPS time offset from TAI by a fixed 19 s.

Data level
: How far a dataset has come from the instrument, from L0 telemetry to L5 derived products; see the [data levels lens](#lens-data-levels).
:::
