---
title: "Particles in a flow: the tutorial map"
subtitle: "GeoStack · library tutorials · 23 December 2026"
short_title: "Particles in a flow"
description: "Where does it go, and where did it come from: tracerax's own list of 38 notebooks in 16 chapters on particles carried by currents and winds, each with its level, its role and what you call in it."
label: "tutorials-particles"
date: "2026-12-23"
keywords: ["tutorials", "Lagrangian particles", "trajectories", "dispersion", "connectivity", "residence time", "FTLE", "oil spill", "footprints", "tracerax"]
---

+++ {"part": "abstract"}

Oil from a damaged tanker, larvae from a reef, gas from a chimney: each is carried by a flow and spread by its turbulence.
This page lists tracerax's 38 notebooks, which put particles in a flow, move them forward and backward in time, count where they are, and ask which places the flow connects.

+++

The list was copied from the library's own contents page on 23 December 2026, so its chapters, numbers and tags are the ones you find there.
[Levels, roles and what you call](#library-tutorials-tags) says what the tags mean.

Ownership notes.

- tracerax owns what needs particles and a run: the particle state and its seeding, the velocity at a particle, the steps and the one loop that runs them, the counts, and the analysis of where the particles went.
- functax reads the grid at each particle, integrix supplies the Runge–Kutta tableaux and the adjoints, and geophysix the sphere.
- diagnostix scores a trajectory against an observed one, and plumax builds its plumes and footprints on tracerax's pieces.

(tutorials-particles-tracerax)=
## tracerax: Go with the flow (38 notebooks)

These are tracerax's own chapters and notebooks, with tracerax's numbers, so 1.1 is the same notebook here and there.
[tracerax's page](https://jejjohnson.github.io/tracerax/tutorials/) is the source: it also gives each chapter's objectives and equations, and lists what has to be built first.
★ marks its core path, and ⚒ a notebook that needs code we don't have yet.

:::{dropdown} The contents as a tree
```text
L1    sentence                Go with the flow (38)        ★ = core path, ⚒ = needs new code

                              I · Particles and the flow that moves them                    tracerax.particles, tracerax.velocity
L2    noun                      1  A cloud of particles
L3  ○ noun         setup           1.1 ★ A spill as particles: at a point, along a line, in a box, over hours
L3  ○ noun         structure       1.2   Masses, release times and the active flag
L2    noun                      2  The velocity at a particle
L3  ○ noun         model           2.1 ★ A current from a grid, each component on its own nodes
L3  ○ noun         model           2.2 ★ Leeway: a current plus three per cent of the wind
L3  ○ adverb                       2.3   A wind on its own clock                                           ⚒
L3  ○ noun                         2.4   Coasts: a velocity extended onto land, and particles that stop    ⚒

                              II · Moving them                                              tracerax.advect
L2    verb                      3  Following the current
L3  ○ verb         algorithm       3.1 ★ One loop for every step: forward in time, the trajectory, the domain
L3  ○ adverb       algorithm       3.2 ★ Backward in time: where did this water come from?
L3  ○ adverb       model           3.3   Releases inside a step, the step size and the order
L2    adjective                 4  On the sphere
L3  ○ adverb       model           4.1 ★ Across the date line and over the pole, on unit vectors
L3  ○ adverb       model           4.2   Single precision on the sphere: why the steps must be long
L2    noun                      5  Turbulence in the boundary layer
L3  ○ noun         model           5.1 ★ A Langevin step and the well-mixed condition
L3  ○ noun         structure       5.2   Walls: the ground, the lid and any number of crossings
L2    noun                      6  Diffusion at the sea surface
L3  ○ noun         model           6.1 ★ A random displacement, and the drift that keeps a cloud uniform
L3  ○ noun         model           6.2   A diffusivity read from a grid
L2    noun                      7  Objects with inertia
L3  ○ noun         model           7.1 ★ Sargassum rafts: the Maxey–Riley step for buoyant objects
L3  ○ adverb       model           7.2   The slow manifold: inertia without memory, and where it fails
L2    verb                      8  Gradients through a run
L3  ○ verb         algorithm       8.1 ★ How far the landing point moves when the release or the windage moves
L3  ○ verb         algorithm       8.2   Find the source: a backward problem solved with gradients

                              III · Counting them                                           tracerax.bin
L2    verb                      9  From particles to concentrations
L3  ○ verb         primitive       9.1 ★ Cells, deposits and a concentration map
L3  ○ adverb       primitive       9.2   How many particles: counting noise and cloud-in-cell
L3  ○ verb         primitive       9.3   Columns: from a cloud in three dimensions to what a satellite sees
L2    verb                      10 Sums without trajectories
L3  ○ verb         structure       10.1 ★ Residence in each cell, summed during the run
L3  ○ adverb       primitive       10.2   A continuous source from one puff
L3  ○ noun         structure       10.3   Your own accumulator
L2    noun phrase               11 Footprints
L3  ○ noun phrase  structure       11.1   A satellite pixel's surface footprint, from a backward run

                              IV · Where it goes                                            tracerax.analysis, diagnostix
L2    noun phrase               12 Regions and connectivity
L3  ○ noun phrase  primitive       12.1 ★ Larvae between reefs: the connectivity matrix
L3  ○ noun         structure       12.2 ★ Retention in a bay: the time spent in each region
L3  ○ verb         primitive       12.3   Ending in a region, or ever visiting it
L2    noun                      13 Transport barriers
L3  ○ noun         primitive       13.1 ★ Ridges of the finite-time Lyapunov exponent: the walls the flow builds
L3  ○ adverb       primitive       13.2   Forward and backward: repelling and attracting ridges
L3  ○ adverb       primitive       13.3   On the sphere, over long windows
L2    verb                      14 Scoring trajectories
L3  ○ verb         primitive       14.1 ★ A simulated drifter against an observed one: separation and skill
L3  ○ verb         primitive       14.2   Absolute and pair dispersion: from ballistic to diffusive
L2    noun phrase               15 Trajectories as labelled data
L3  ○ noun phrase                  15.1   Particles and times as an xarray Dataset, seeded and advected as operators  ⚒

                              V · Capstones
L1    sentence                  16 Capstones
L1  ○ sentence                     16.1 ★ An oil spill: an ensemble of winds, a concentration and where it beaches  ⚒
L1  ○ sentence     primitive       16.2 ★ A reef network: connectivity over ten years of currents
L1  ○ sentence     algorithm       16.3   Where did the debris come from: backward runs and a gradient search
```
:::

### Part I · Particles and the flow that moves them

*What is a particle, and what velocity does it feel?*

(tutorials-particles-tracerax-1)=
#### 1 · A cloud of particles

**Level 2 · noun.** The cloud of particles that everything else moves. [The chapter in tracerax](https://jejjohnson.github.io/tracerax/tutorials/#gf-ch1).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 1.1 ★ | A spill as particles: at a point, along a line, in a box, over hours | noun | `at_point` (setup) | an oil spill | `at_point`, `along_line`, `in_box`, `release_times` | new |
| 1.2 | Masses, release times and the active flag | noun | `ParticleState` (structure) | an oil spill | `ParticleState`, masses that add up, release times, the active flag | new |

(tutorials-particles-tracerax-2)=
#### 2 · The velocity at a particle

**Level 2 · noun.** What pushes each particle: the velocity where it is. [The chapter in tracerax](https://jejjohnson.github.io/tracerax/tutorials/#gf-ch2).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 2.1 ★ | A current from a grid, each component on its own nodes | noun | `GriddedVelocity` (model) | a wind-driven gyre | `GriddedVelocity.fit`, `cgrid_grids`, staggered nodes | new |
| 2.2 ★ | Leeway: a current plus three per cent of the wind | noun | `WeightedSum` (model) | an oil spill | `WeightedSum`, windage, a gradient with respect to $\beta$ | new |
| 2.3 | A wind on its own clock | adverb | — | a gas plume | a time shift, single precision far from the epoch | new ⚒ |
| 2.4 | Coasts: a velocity extended onto land, and particles that stop | noun | — | an oil spill | extension onto land, a slip coefficient, particles on land | new ⚒ |

### Part II · Moving them

*How does each kind of particle move, and how much does where it ends up depend on where it started?*

(tutorials-particles-tracerax-3)=
#### 3 · Following the current

**Level 2 · verb.** Carry the particles along. [The chapter in tracerax](https://jejjohnson.github.io/tracerax/tutorials/#gf-ch3).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 3.1 ★ | One loop for every step: forward in time, the trajectory, the domain | verb | `integrate` (algorithm) | an oil spill | `integrate`, `Deterministic`, `save_every`, `Box`, `Result` | new |
| 3.2 ★ | Backward in time: where did this water come from? | adverb | `integrate` (algorithm) | a wind-driven gyre | a negative duration, where the water was a week ago | new |
| 3.3 | Releases inside a step, the step size and the order | adverb | `Deterministic` (model) | a wind-driven gyre | each particle's own duration, error against a fine run, RK orders | new |

(tutorials-particles-tracerax-4)=
#### 4 · On the sphere

**Level 2 · adjective.** The same motion, on a round Earth. [The chapter in tracerax](https://jejjohnson.github.io/tracerax/tutorials/#gf-ch4).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 4.1 ★ | Across the date line and over the pole, on unit vectors | adverb | `DeterministicSphere` (model) | surface drifters | `DeterministicSphere`, unit vectors, `earth` | new |
| 4.2 | Single precision on the sphere: why the steps must be long | adverb | `DeterministicSphere` (model) | surface drifters | rounding per step, a bias that adds up, float64 | new |

(tutorials-particles-tracerax-5)=
#### 5 · Turbulence in the boundary layer

**Level 2 · noun.** What the turbulence of the air adds to each step. [The chapter in tracerax](https://jejjohnson.github.io/tracerax/tutorials/#gf-ch5).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 5.1 ★ | A Langevin step and the well-mixed condition | noun | `Langevin` (model) | a gas plume | `Langevin`, `TurbulenceModel`, $\sigma_w(z)$, $\tau_L(z)$, the drift term | new |
| 5.2 | Walls: the ground, the lid and any number of crossings | noun | `Walls` (structure) | a gas plume | `Walls`, folding, a uniform cloud that stays uniform | new |

(tutorials-particles-tracerax-6)=
#### 6 · Diffusion at the sea surface

**Level 2 · noun.** What the eddies too small to see add to each step. [The chapter in tracerax](https://jejjohnson.github.io/tracerax/tutorials/#gf-ch6).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 6.1 ★ | A random displacement, and the drift that keeps a cloud uniform | noun | `RandomDisplacement` (model) | an oil spill | `RandomDisplacement`, `ConstantDiffusivity`, the drift $\partial K / \partial x$ | new |
| 6.2 | A diffusivity read from a grid | noun | `GriddedDiffusivity` (model) | an oil spill | `GriddedDiffusivity`, a piled-up cloud without the drift | new |

(tutorials-particles-tracerax-7)=
#### 7 · Objects with inertia

**Level 2 · noun.** Objects that don't quite follow the water. [The chapter in tracerax](https://jejjohnson.github.io/tracerax/tutorials/#gf-ch7).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 7.1 ★ | Sargassum rafts: the Maxey–Riley step for buoyant objects | noun | `Inertial` (model) | sargassum rafts | `Inertial`, $\tau$, buoyancy, clustering in eddies | new |
| 7.2 | The slow manifold: inertia without memory, and where it fails | adverb | `SlowManifold` (model) | sargassum rafts | `SlowManifold`, the order in $\tau$, cubic reads | new |

(tutorials-particles-tracerax-8)=
#### 8 · Gradients through a run

**Level 2 · verb.** Differentiate the run. [The chapter in tracerax](https://jejjohnson.github.io/tracerax/tutorials/#gf-ch8).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 8.1 ★ | How far the landing point moves when the release or the windage moves | verb | `integrate` (algorithm) | an oil spill | `jax.jacfwd`, `jax.grad`, a check against small changes | new |
| 8.2 | Find the source: a backward problem solved with gradients | verb | `integrate` (algorithm) | an oil spill | a misfit, `adjoint`, checkpointed and truncated runs | new |

### Part III · Counting them

*How much of it is here, and how long does it stay?*

(tutorials-particles-tracerax-9)=
#### 9 · From particles to concentrations

**Level 2 · verb.** Count the particles into cells. [The chapter in tracerax](https://jejjohnson.github.io/tracerax/tutorials/#gf-ch9).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 9.1 ★ | Cells, deposits and a concentration map | verb | `concentration` (primitive) | an oil spill | `Cells`, `deposit`, `concentration`, mass kept at the walls | new |
| 9.2 | How many particles: counting noise and cloud-in-cell | adverb | `deposit` (primitive) | an oil spill | `"nearest"` and `"linear"`, noise against $N$ | new |
| 9.3 | Columns: from a cloud in three dimensions to what a satellite sees | verb | `column` (primitive) | a gas plume | `column`, a vertical sum | new |

(tutorials-particles-tracerax-10)=
#### 10 · Sums without trajectories

**Level 2 · verb.** Count during the run, without keeping the paths. [The chapter in tracerax](https://jejjohnson.github.io/tracerax/tutorials/#gf-ch10).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 10.1 ★ | Residence in each cell, summed during the run | verb | `Residence` (structure) | a bay | `Residence`, `accumulate`, no trajectory stored | new |
| 10.2 | A continuous source from one puff | adverb | `steady_concentration` (primitive) | a gas plume | `steady_concentration`, puffs superposed | new |
| 10.3 | Your own accumulator | noun | `Accumulator` (structure) | a bay | the `Accumulator` protocol, `init` and `update` | new |

(tutorials-particles-tracerax-11)=
#### 11 · Footprints

**Level 2 · noun phrase.** One pixel and all the ground it saw, held in one map. [The chapter in tracerax](https://jejjohnson.github.io/tracerax/tutorials/#gf-ch11).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 11.1 | A satellite pixel's surface footprint, from a backward run | noun phrase | `Residence` (structure) | a gas plume | a backward run, residence near the ground, sensitivity | new |

### Part IV · Where it goes

*Which places does the flow connect, where are its walls, and how good was the forecast?*

(tutorials-particles-tracerax-12)=
#### 12 · Regions and connectivity

**Level 2 · noun phrase.** Who sends particles to whom, held in one matrix. [The chapter in tracerax](https://jejjohnson.github.io/tracerax/tutorials/#gf-ch12).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 12.1 ★ | Larvae between reefs: the connectivity matrix | noun phrase | `connectivity` (primitive) | coral reefs | `Regions`, `connectivity`, rows and their sums | new |
| 12.2 ★ | Retention in a bay: the time spent in each region | noun | `RegionTime` (structure) | a bay | `RegionTime`, residence time of a region | new |
| 12.3 | Ending in a region, or ever visiting it | verb | `visited_connectivity` (primitive) | coral reefs | `visited_connectivity`, passing over a reef | new |

(tutorials-particles-tracerax-13)=
#### 13 · Transport barriers

**Level 2 · noun.** The lines that water doesn't cross. [The chapter in tracerax](https://jejjohnson.github.io/tracerax/tutorials/#gf-ch13).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 13.1 ★ | Ridges of the finite-time Lyapunov exponent: the walls the flow builds | noun | `ftle` (primitive) | a wind-driven gyre | `ftle`, forward mode, Cauchy–Green, ridges | new |
| 13.2 | Forward and backward: repelling and attracting ridges | adverb | `ftle` (primitive) | a wind-driven gyre | the sign of the duration, attracting and repelling lines | new |
| 13.3 | On the sphere, over long windows | adverb | `ftle` (primitive) | surface drifters | `earth`, `n_windows`, renormalised products | new |

(tutorials-particles-tracerax-14)=
#### 14 · Scoring trajectories

**Level 2 · verb.** Compare a run with what was observed. [The chapter in tracerax](https://jejjohnson.github.io/tracerax/tutorials/#gf-ch14).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 14.1 ★ | A simulated drifter against an observed one: separation and skill | verb | `diagnostix.trajectories.trajectory_skill` (primitive) | surface drifters | `separation`, `cumulative_separation`, `trajectory_skill` | new |
| 14.2 | Absolute and pair dispersion: from ballistic to diffusive | verb | `diagnostix.trajectories.absolute_dispersion` (primitive) | surface drifters | `absolute_dispersion`, `pair_dispersion`, $T_L$ | new |

(tutorials-particles-tracerax-15)=
#### 15 · Trajectories as labelled data

**Level 2 · noun phrase.** A run with its names, held in one dataset. [The chapter in tracerax](https://jejjohnson.github.io/tracerax/tutorials/#gf-ch15).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 15.1 | Particles and times as an xarray Dataset, seeded and advected as operators | noun phrase | — | surface drifters | dims of particle and time, xrops operators | new ⚒ |

### Part V · Capstones

*Can the pieces answer the questions people actually ask?*

(tutorials-particles-tracerax-16)=
#### 16 · Capstones

**Level 1 · sentence.** The whole method, on three real questions. [The chapter in tracerax](https://jejjohnson.github.io/tracerax/tutorials/#gf-ch16).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 16.1 ★ | An oil spill: an ensemble of winds, a concentration and where it beaches | sentence | — | an oil spill | an ensemble of winds, `vmap`, the chance of beaching | new ⚒ |
| 16.2 ★ | A reef network: connectivity over ten years of currents | sentence | `connectivity` (primitive) | coral reefs | a run per year, robust and occasional links | new |
| 16.3 | Where did the debris come from: backward runs and a gradient search | sentence | `integrate` (algorithm) | surface drifters | backward runs, a misfit, a gradient search | new |

(tutorials-particles-elsewhere)=
## Owned elsewhere

- **The atmospheric side**, with turbulence that changes with height, footprints of a satellite and leaks to find: [plumax chapters 5](#tutorials-methane-plumax-5) and [24](#tutorials-methane-plumax-24), on [the methane page](#tutorials-methane).
- **A field or a cloud of particles**, the same release carried both ways: [gridax chapter 11](#tutorials-pde-gridax-11), on [the PDE page](#tutorials-pde).
- **Trajectories as a test of a model**: [diagnostix chapter 14](#tutorials-eval-diagnostix-14), on [the scoring page](#tutorials-eval).
- **From paths to a density**: [integrix chapter 15](#tutorials-integ-integrix-15), on [the integration page](#tutorials-integ).
- **Particles that stand for a probability**, weighted and resampled: filterax and [vardax chapter 17](#tutorials-var-vardax-17). They share the word and nothing else.
