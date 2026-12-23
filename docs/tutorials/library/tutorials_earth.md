---
title: "The Earth in formulas: the tutorial map"
subtitle: "GeoStack · library tutorials · 23 December 2026"
short_title: "The Earth in formulas"
description: "The shape of the Earth, its spin, its air and its sea, in formulas you can work by hand: geophysix's own list of 28 notebooks in 12 chapters, each with its level, its role and what you call in it."
label: "tutorials-earth"
date: "2026-12-23"
keywords: ["tutorials", "physical constants", "ellipsoid", "Coriolis parameter", "potential temperature", "humidity", "sea water", "columns", "tides", "geophysix"]
---

+++ {"part": "abstract"}

Every other series leans on a few facts about the planet: how long a degree is, how strongly the turning acts at a latitude, how high a pressure level stands, what makes water sink.
This page lists geophysix's 28 notebooks on them, from the weight of the air to a weather balloon read from the ground up.
Each one works at a single place or in a single column, and asks how far the formula can be trusted.

+++

The list was copied from the library's own contents page on 23 December 2026, so its chapters, numbers and tags are the ones you find there.
[Levels, roles and what you call](#library-tutorials-tags) says what the tags mean.

Ownership notes.

- geophysix owns the closed-form facts at a point: the constants, the ellipsoid and the sphere, rotation, the thermodynamics of air, the wind, the equation of state of sea water and the column units.
- Anything that needs a neighbour (a gradient, a budget, a stability profile on a grid) belongs to gridax or diagnostix, and anything that moves in time to sesmax.
- The physics course of geoknowledge derives the laws; this list uses them.

(tutorials-earth-geophysix)=
## geophysix: A planet on an envelope (28 notebooks)

These are geophysix's own chapters and notebooks, with geophysix's numbers, so 1.1 is the same notebook here and there.
[geophysix's page](https://jejjohnson.github.io/geophysix/tutorials/) is the source: it also gives each chapter's objectives and equations, and lists what has to be built first.
★ marks its core path, and ⚒ a notebook that needs code we don't have yet.

:::{dropdown} The contents as a tree
```text
L1    sentence                A planet on an envelope (28)        ★ = core path, ⚒ = needs new code
                              ├── I · Before the physics (2): which numbers do we agree on?
L1    sentence                │   └── 1  Guess, then check
L2  ○ sentence     structure  │       ├── ★ 1.1  Weigh the atmosphere with three numbers  [world]
L2  ○ adverb       structure  │       └── ★ 1.2  Same formula, two answers: whose gravity, whose radius?  [world]
                              ├── II · The shape (4): where am I, and how big is this?
L2    noun                    │   ├── 2  Not quite a ball
L3  ○ noun         primitive  │   │   ├── ★ 2.1  Which summit is farthest from the Earth's centre? Latitude, height, x-y-z  [Chimborazo]
L3  ○ noun         primitive  │   │   └── ★ 2.2  How long is a degree?  [Iberia, Svalbard]
L2    verb                    │   └── 3  Distance and area
L3  ○ verb         primitive  │       ├──   3.1  The shortest way across an ocean, and what calling it a ball costs  [North Atlantic]
L3  ○ verb         primitive  │       └── ★ 3.2  How big is a pixel? Cell areas from equator to pole  [Greenland]
                              ├── III · The spin (4): when does turning matter?
L2    adjective               │   └── 4  A turning planet
L3  ○ noun         primitive  │       ├── ★ 4.1  Why drifters loop: the Coriolis parameter and its clock  [Baltic Sea]
L3  ○ adverb       primitive  │       ├──   4.2  Pretend it's flat: the β-plane, and how far it holds  [North Atlantic]
L3  ○ adjective    primitive  │       ├── ★ 4.3  A bathtub, a hurricane, the Gulf Stream: who feels the spin?  [three sizes]
L3  ○ noun                    │       └──   4.4  Squash a column of water and it turns: potential vorticity  ⚒  [seamount]
                              ├── IV · The air (6): what does a pressure tell you?
L2    noun                    │   ├── 5  Dry air
L3  ○ verb         primitive  │   │   ├── ★ 5.1  How high is this pressure? From the gas law to a height  [Everest]
L3  ○ adjective    primitive  │   │   ├── ★ 5.2  Cold, or just high up? Potential temperature, and air that stays put  [Alps]
L3  ○ noun         primitive  │   │   └──   5.3  Wind from, wind to, wind up: directions, and rising air in pascals  [Valencia]
L2    adjective               │   ├── 6  Moist air
L3  ○ noun         primitive  │   │   ├── ★ 6.1  How much water can air hold?  [Mediterranean autumn]
L3  ○ noun         primitive  │   │   └──   6.2  Why the wind off the mountain is warm and dry  [Alps]
L2    noun phrase             │   └── 7  A column of air
L3  ○ noun phrase  primitive  │       └── ★ 7.1  Less air above a plateau: columns, mole fractions, and which one to compare  [Altiplano]
                              ├── V · The sea (3): what sinks?
L2    noun                    │   └── 8  Heavy water
L3  ○ noun         structure  │       ├── ★ 8.1  Warm but salty, and still it sinks  [Mediterranean outflow]
L3  ○ adjective    primitive  │       ├── ★ 8.2  Gravity, turned down: two layers and slow hidden waves  [Strait of Gibraltar]
L3  ○ adverb                  │       └──   8.3  Where the straight line fails: cold and deep water  ⚒  [Weddell Sea]
                              ├── VI · Where they meet (5): what crosses the surface?
L2    noun                    │   ├── 9  Sun and Moon
L3  ○ noun                    │   │   ├──   9.1  The pole beats the equator, for a few weeks: daily sunlight  ⚒  [Arctic summer]
L3  ○ noun                    │   │   └──   9.2  The tide with no coasts: the Moon's and the Sun's pull  ⚒  [open ocean]
L2    noun                    │   └── 10 The last few metres
L3  ○ noun                    │       ├──   10.1 Wind near the ground, by day and by night  ⚒  [open plain]
L3  ○ noun                    │       ├──   10.2 The satellite sees the skin, the model holds the bulk  ⚒  [Mediterranean]
L3  ○ verb                    │       └──   10.3 From gas in the water to gas in the air  ⚒  [methane seep]
                              └── VII · Put it to work (4): does it hold up in real code?
L2    adverb                      ├── 11 One formula, any array
L3  ○ adverb       primitive      │   ├──   11.1 One number, a map, a GPU: the same function everywhere  [Mediterranean]
L3  ○ verb         primitive      │   └── ★ 11.2 How wrong could it be? Gradients, error bars, and the points where they break  [weather balloon]
L1    sentence                    └── 12 Capstones
L1  ○ sentence     primitive          ├── ★ 12.1 Read one weather balloon from the ground up  [Valencia]
L1  ○ sentence     structure          └──   12.2 Same formulas, another planet: change the record, not the code  [Mars]
```
:::

### Part I · Before the physics

*Which numbers do we agree on?*

(tutorials-earth-geophysix-1)=
#### 1 · Guess, then check

**Level 1 · sentence.** The whole method on one question: how heavy is the air? [The chapter in geophysix](https://jejjohnson.github.io/geophysix/tutorials/#poe-ch1).

| # | Tutorial | Role | You call | Place | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 1.1 ★ | Weigh the atmosphere with three numbers | sentence | `STANDARD` (structure) | world | a pressure as a weight, kilograms on a square metre, an answer to compare with | new |
| 1.2 ★ | Same formula, two answers: whose gravity, whose radius? | adverb | `Constants` (structure) | world | records of constants, derived values, a record of your own | new |

### Part II · The shape

*Where am I, and how big is this?*

(tutorials-earth-geophysix-2)=
#### 2 · Not quite a ball

**Level 2 · noun.** The body that every place sits on. [The chapter in geophysix](https://jejjohnson.github.io/geophysix/tutorials/#poe-ch2).

| # | Tutorial | Role | You call | Place | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 2.1 ★ | Which summit is farthest from the Earth's centre? Latitude, height, x-y-z | noun | `geodetic_to_ecef` (primitive) | Chimborazo | the ellipsoid, geodetic latitude, height above the ellipsoid, there and back | new |
| 2.2 ★ | How long is a degree? | noun | `meridian_degree_length` (primitive) | Iberia, Svalbard | radii of curvature, a degree north and a degree east | new |

(tutorials-earth-geophysix-3)=
#### 3 · Distance and area

**Level 2 · verb.** Measure on it. [The chapter in geophysix](https://jejjohnson.github.io/geophysix/tutorials/#poe-ch3).

| # | Tutorial | Role | You call | Place | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 3.1 | The shortest way across an ocean, and what calling it a ball costs | verb | `great_circle_distance` (primitive) | North Atlantic | great circles, initial bearing, the error of a sphere | new |
| 3.2 ★ | How big is a pixel? Cell areas from equator to pole | verb | `cell_area` (primitive) | Greenland | cell areas on the ellipsoid, weighted means | new |

### Part III · The spin

*When does turning matter?*

(tutorials-earth-geophysix-4)=
#### 4 · A turning planet

**Level 2 · adjective.** The planet turns, and that decides which motions feel it. [The chapter in geophysix](https://jejjohnson.github.io/geophysix/tutorials/#poe-ch4).

| # | Tutorial | Role | You call | Place | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 4.1 ★ | Why drifters loop: the Coriolis parameter and its clock | noun | `coriolis` (primitive) | Baltic Sea | the Coriolis parameter, inertial circles and their period | new |
| 4.2 | Pretend it's flat: the β-plane, and how far it holds | adverb | `beta_plane` (primitive) | North Atlantic | $f_0$, $\beta$, the error against distance | new |
| 4.3 ★ | A bathtub, a hurricane, the Gulf Stream: who feels the spin? | adjective | `coriolis` (primitive) | three sizes | the Rossby number, geostrophic flow | new |
| 4.4 | Squash a column of water and it turns: potential vorticity | noun | — | seamount | potential vorticity, stretching and squashing | new ⚒ |

### Part IV · The air

*What does a pressure tell you?*

(tutorials-earth-geophysix-5)=
#### 5 · Dry air

**Level 2 · noun.** The air, with no water in it. [The chapter in geophysix](https://jejjohnson.github.io/geophysix/tutorials/#poe-ch5).

| # | Tutorial | Role | You call | Place | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 5.1 ★ | How high is this pressure? From the gas law to a height | verb | `hypsometric_height` (primitive) | Everest | the gas law, hydrostatic balance, layer thickness, scale height | new |
| 5.2 ★ | Cold, or just high up? Potential temperature, and air that stays put | adjective | `potential_temperature` (primitive) | Alps | the Exner function, stable and unstable air | new |
| 5.3 | Wind from, wind to, wind up: directions, and rising air in pascals | noun | `wind_components` (primitive) | Valencia | bearings, two conventions, vertical and pressure velocity | new |

(tutorials-earth-geophysix-6)=
#### 6 · Moist air

**Level 2 · adjective.** The same air with water in it, which carries heat. [The chapter in geophysix](https://jejjohnson.github.io/geophysix/tutorials/#poe-ch6).

| # | Tutorial | Role | You call | Place | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 6.1 ★ | How much water can air hold? | noun | `saturation_vapour_pressure` (primitive) | Mediterranean autumn | vapour pressure, relative humidity, virtual temperature | new |
| 6.2 | Why the wind off the mountain is warm and dry | noun | `equivalent_potential_temperature` (primitive) | Alps | condensation, equivalent potential temperature, the foehn | new |

(tutorials-earth-geophysix-7)=
#### 7 · A column of air

**Level 2 · noun phrase.** All the air above one place, held in one number. [The chapter in geophysix](https://jejjohnson.github.io/geophysix/tutorials/#poe-ch7).

| # | Tutorial | Role | You call | Place | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 7.1 ★ | Less air above a plateau: columns, mole fractions, and which one to compare | noun phrase | `dry_air_column` (primitive) | Altiplano | the dry-air column, column units, dry-air mole fraction | new |

### Part V · The sea

*What sinks?*

(tutorials-earth-geophysix-8)=
#### 8 · Heavy water

**Level 2 · noun.** The sea, and what makes it sink. [The chapter in geophysix](https://jejjohnson.github.io/geophysix/tutorials/#poe-ch8).

| # | Tutorial | Role | You call | Place | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 8.1 ★ | Warm but salty, and still it sinks | noun | `LinearEOS` (structure) | Mediterranean outflow | thermal expansion, haline contraction, the density anomaly | new |
| 8.2 ★ | Gravity, turned down: two layers and slow hidden waves | adjective | `reduced_gravity` (primitive) | Strait of Gibraltar | buoyancy, reduced gravity, internal waves | new |
| 8.3 | Where the straight line fails: cold and deep water | adverb | — | Weddell Sea | a curved equation of state, pressure, the speed of sound | new ⚒ |

### Part VI · Where they meet

*What crosses the surface?*

(tutorials-earth-geophysix-9)=
#### 9 · Sun and Moon

**Level 2 · noun.** What reaches the planet from outside: light and a pull. [The chapter in geophysix](https://jejjohnson.github.io/geophysix/tutorials/#poe-ch9).

| # | Tutorial | Role | You call | Place | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 9.1 | The pole beats the equator, for a few weeks: daily sunlight | noun | — | Arctic summer | declination, the length of a day, daily mean sunlight | new ⚒ |
| 9.2 | The tide with no coasts: the Moon's and the Sun's pull | noun | — | open ocean | constituents, the equilibrium tide, a solid Earth that yields | new ⚒ |

(tutorials-earth-geophysix-10)=
#### 10 · The last few metres

**Level 2 · noun.** The thin layers where air and sea touch. [The chapter in geophysix](https://jejjohnson.github.io/geophysix/tutorials/#poe-ch10).

| # | Tutorial | Role | You call | Place | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 10.1 | Wind near the ground, by day and by night | noun | — | open plain | the log law, friction velocity, the Obukhov length | new ⚒ |
| 10.2 | The satellite sees the skin, the model holds the bulk | noun | — | Mediterranean | the cool skin, the warm layer | new ⚒ |
| 10.3 | From gas in the water to gas in the air | verb | — | methane seep | transfer velocity, the Schmidt number, squared winds | new ⚒ |

### Part VII · Put it to work

*Does it hold up in real code?*

(tutorials-earth-geophysix-11)=
#### 11 · One formula, any array

**Level 2 · adverb.** How a formula runs: on which arrays, and with what error. [The chapter in geophysix](https://jejjohnson.github.io/geophysix/tutorials/#poe-ch11).

| # | Tutorial | Role | You call | Place | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 11.1 | One number, a map, a GPU: the same function everywhere | adverb | `potential_temperature` (primitive) | Mediterranean | the array API, labelled arrays, `jit` and `vmap`, single precision | new |
| 11.2 ★ | How wrong could it be? Gradients, error bars, and the points where they break | verb | `hypsometric_height` (primitive) | weather balloon | `jax.grad`, propagation of error, singular points | new |

(tutorials-earth-geophysix-12)=
#### 12 · Capstones

**Level 1 · sentence.** The whole method, on a real sky and on another planet. [The chapter in geophysix](https://jejjohnson.github.io/geophysix/tutorials/#poe-ch12).

| # | Tutorial | Role | You call | Place | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 12.1 ★ | Read one weather balloon from the ground up | sentence | `hypsometric_height` (primitive) | Valencia | heights, stability, moisture and wind of one ascent, with error bars | new |
| 12.2 | Same formulas, another planet: change the record, not the code | sentence | `Constants` (structure) | Mars | new records for the air and the body, which formulas still hold | new |

(tutorials-earth-elsewhere)=
## Owned elsewhere

- **Forces on a grid, and models that step in time**: gridax and sesmax, on [the PDE page](#tutorials-pde). [sesmax chapter 5](#tutorials-pde-sesmax-5) builds on the Coriolis parameter of [chapter 4](#tutorials-earth-geophysix-4) here.
- **The same formulas on whole fields**, with units, gaps and file formats: geotoolz and xrtoolz, on [the data page](#tutorials-data).
- **Methane in the air**, with the wind near the ground and the units of a column: [plumax chapters 1](#tutorials-methane-plumax-1) and [2](#tutorials-methane-plumax-2), on [the methane page](#tutorials-methane).
- **Means over the planet**, weighted by area: [integrix chapter 2](#tutorials-integ-integrix-2), on [the integration page](#tutorials-integ).
