---
title: "Fields, bases and operators: the tutorial map"
subtitle: "GeoStack · library tutorials · 22 December 2026"
short_title: "Fields and operators"
description: "One expansion of a field, from fixed bases to learned ones and to operators: geonnax's own list of 50 notebooks in 16 chapters, each with its level, its role and what you call in it, with the topics other libraries teach and what is missing."
label: "tutorials-nf"
date: "2026-12-22"
keywords: ["tutorials", "fields", "basis functions", "functa", "neural fields", "neural operators", "functax", "geonnax", "vardax", "integrix"]
---

+++ {"part": "abstract"}

A geophysical field is a function of coordinates, and almost everything done with it reads one expansion, a sum of coefficients times basis functions.
This page follows that expansion from fixed bases to learned ones and on to operators.
Then it lists geonnax's 50 notebooks on neural fields and neural operators; the fixed bases that come before them are in [functax's list](#tutorials-disc-functax).

+++

Each library's list was copied from its own contents page on 22 December 2026, so its chapters, numbers and tags are the ones you find there.
[Levels, roles and what you call](#library-tutorials-tags) says what the tags mean, and most of the text around the lists is from 8 December.
The list this page had before, with the master-list IDs, the key equations and the sources, is [in the history](https://github.com/jejjohnson/geostack/blob/e27578d/docs/tutorials/library/tutorials_neural_fields.md).

Ownership notes.

- functax owns the field as a function and its five operations (interpolate, differentiate, integrate, project, transform), the coordinates and grids, and every fixed and parametrised basis (`functax.basis`). Its README names it after functa and says it takes the first half of that idea.
- geonnax owns the other half, in two tracks: the coordinate networks and encoders (`SIREN`, `MultiScaleSIREN`, `FourierNet`, `GaborNet`, `GaussianFourierEncoder`, `CyclicEncoder`, `SphericalHarmonicEncoder`, `ConditionedINR`, `HyperSIREN`, `SeparableINR`) and the neural operators (`FNO`, `SFNO`, `WNO`, `CNO`, `LNO`, `GeoFNO`, `ManifoldNO`). Both families take their bases from functax.
- `pyrox_nn` re-exports several geonnax cores (`SIREN`, MFN, encoders), so the pyrox notebooks that import them are ports into geonnax.
- pyrox-nn owns the Bayesian variants (`BayesianSIREN`, `BayesianFourierNet`, `BayesianNeuralField`, `BayesianSlepianEncoder`). None of this list's IDs is a Bayesian tutorial: those are Part G of the Bayesian-NN master list, taught as [pyrox-nn chapter 10](#tutorials-bnn-pyrox-nn-10) · Bayesian neural fields on [the Bayesian-NN page](#tutorials-bnn).
- kernellib and pyrox own the kernel and GP reading of a parametrised basis, so random features as a kernel are taught on [the GP page](#tutorials-gp), and [functax chapter 5](#tutorials-disc-functax-5) links there.
- Master-list Part H (case studies) stays in the research notebook, except H.2 and H.8, which teach geonnax names.

(tutorials-nf-one-expansion)=
## One expansion, from fixed to learned

A field $x$ over coordinates $\vect{s} \in \Omega$ (a point on the plane or the sphere, with time if there is one) is written as one expansion,

$$
x(\vect{s}) \approx \sum_{d=1}^{D_z} z_d \phi_d(\vect{s}; \gvect{\theta})
$$ (eq-nf-one-expansion)

where the $\phi_d$ are basis functions with parameters $\gvect{\theta}$ and $\vect{z} \in \mathbb{R}^{D_z}$ are the coefficients.
A vector field $\vect{u}(\vect{s})$ has one such expansion per component, or one built from a potential.
Each step of the curriculum changes one thing in this expansion.

| Step | What changes | Examples | Owner |
| --- | --- | --- | --- |
| A field is a function | the coordinates and what is sampled | grids, point sets, the sphere; scalar and vector fields | [functax chapter 1](#tutorials-disc-functax-1) |
| Fixed basis | φ fixed, fit z | Fourier, Legendre, spherical harmonics, Slepian, wavelets, EOFs | [functax chapter 5](#tutorials-disc-functax-5) |
| Parametrised basis | φ has parameters θ | random Fourier features, RBF and Gabor atoms | [functax chapter 5](#tutorials-disc-functax-5) |
| Composed basis | φ built by composing layers, evaluated at a point | MLP, encodings, SIREN, multiplicative filter networks, conditioning | geonnax chapters [1](#tutorials-nf-geonnax-1) to [8](#tutorials-nf-geonnax-8) |
| Operators | a map from one field's coefficients to another's | spectral derivative, FNO, SFNO, wavelet and local operators | geonnax chapters [9](#tutorials-nf-geonnax-9) to [12](#tutorials-nf-geonnax-12) and [14](#tutorials-nf-geonnax-14) |
| Functa and hybrids | one z per field, and the two tracks combined | codes per field, operators queried anywhere, GeoFNO | geonnax chapters [8](#tutorials-nf-geonnax-8) and [13](#tutorials-nf-geonnax-13) |

After functax, geonnax splits into two tracks that answer different questions, and most methods in practice combine them.

| | Coordinate-based | Operator-based |
| --- | --- | --- |
| Input and output | one point s in, the value x(s) out | a whole field in, a whole field out |
| What is fitted | one field, or one code per field | a map learnt across many fields |
| Discretisation | none: query anywhere | the grid or basis the operator is written in |
| Derivatives | autodiff at a point | multipliers in a basis, or stencils |
| Typical geoscience job | reconstruction from sparse observations | emulation, downscaling, forecasting |

The coordinate track (geonnax chapters [1](#tutorials-nf-geonnax-1) to [8](#tutorials-nf-geonnax-8)) builds the basis by composition and evaluates it at a point.
The operator track (geonnax chapters [9](#tutorials-nf-geonnax-9) to [12](#tutorials-nf-geonnax-12) and [14](#tutorials-nf-geonnax-14)) acts on a whole field through its coefficients or its grid.
The hybrid part (geonnax chapters [8](#tutorials-nf-geonnax-8) and [13](#tutorials-nf-geonnax-13)) is where they meet, and the expansion shows why that is easy: a code per field can be the input of an operator, and an operator's output coefficients can be evaluated at any coordinate.

**The machinery, read off the expansion.** A network's last layer is linear in its weights, so its hidden layers are a basis built by composition, and that basis starts smooth: this is spectral bias. An encoding puts a fixed basis from functax in front of the network to give the high frequencies back. A SIREN composes sines, and a multiplicative filter network multiplies Fourier or Gabor atoms, so both are bases that make their own high frequencies.

**Operators.** An operator maps a field to a field, and in a basis it acts on coefficients. A convolution is diagonal in Fourier and a rotation-invariant operator on the sphere is diagonal by harmonic degree, so differentiation and smoothing are multipliers there. A Fourier neural operator learns that multiplier and puts a pointwise nonlinearity between layers; geonnax's `BasisSpectralConv` does the same in any functax basis, which is the same choice of form as the GP page's [spectral form](#tutorials-gp-four-forms).

**Functa, the seam between the tracks.** Dupont et al. (2022) store each datum as the parameters of a field and call the data functa. The coefficient vector of a fixed basis already does this: the spherical-harmonic coefficients of a field are a compact, comparable representation of it. A latent-modulated network learns that code instead of fixing it, and once every field is a code, an operator or a network can act on the codes.

(tutorials-nf-geonnax)=
## geonnax: Functions in, functions out (50 notebooks)

These are geonnax's own chapters and notebooks, with geonnax's numbers, so 1.1 is the same notebook here and there.
[geonnax's page](https://jejjohnson.github.io/geonnax/tutorials/) is the source: it also gives each chapter's objectives and equations, and lists what has to be built first.
★ marks its core path, and ⚒ a notebook that needs code we don't have yet.

:::{dropdown} The contents as a tree
```text
L1    sentence                Functions in, functions out (50)        ★ = core path, ⚒ = needs new code, ✎ = reworks a page these docs already have
                              ├── I · A network you can call anywhere (8): can a network be the field itself?
L2    noun                    │   ├── 1  A field as a network
L3  ○ noun         model      │   │   ├── ★ 1.1  Feed it coordinates, get a temperature back: a plain network fitted to cloudy pixels, and the blur it leaves  [sea surface temperature]
L3  ○ adjective               │   │   ├── ★ 1.2  Why the fronts go soft: spectral bias, measured as the spectrum the fit misses  [sea surface temperature]
L3  ○ noun                    │   │   └──   1.3  Grid, basis or network? The same gap filled three ways, with memory and error  [sea surface temperature]
L2    noun                    │   └── 2  Encode the coordinates
L3  ○ noun         structure  │       ├── ★ 2.1  Sines of the coordinates: Gaussian Fourier features and the one knob that sets the finest scale  [sea surface temperature]
L3  ○ adjective    structure  │       ├── ★ 2.2  Too sharp is noise: choosing the bandwidth on held-out pixels  [sea surface temperature]
L3  ○ adjective    structure  │       ├──   2.3  Seasons and days come round: cyclic time encoders and standardised coordinates  [air temperature at stations]
L3  ○ noun         model      │       ├──   2.4  Features that talk to each other: interaction features and the BayesNF core  [air quality stations]
L3  ○ noun         structure  │       └──   2.5  Fourier features are random features: the kernel a network starts from  [sea surface temperature]
                              ├── II · Networks built for fields (8): which architecture draws a sharp front?
L2    noun                    │   ├── 3  Sine networks
L3  ○ noun         model      │   │   ├── ★ 3.1  SIREN: sine activations, the initialisation that keeps them alive, and what ω₀ does  [sea surface height]
L3  ○ noun         model      │   │   ├── ★ 3.2  Fine and coarse in one network: MultiScaleSIREN and log-spaced frequencies  [sea surface height]
L3  ○ adjective    model      │   │   └──   3.3  When SIREN fits the noise: frequency too high, data too sparse  [sea surface height]
L2    noun                    │   ├── 4  Multiply, don't stack
L3  ○ noun         model      │   │   ├──   4.1  Multiplicative filter networks: FourierNet and GaborNet, and why they are sums of sines  [sea surface height]
L3  ○ adjective    model      │   │   └──   4.2  Local wiggles: Gabor filters for a field with a sharp, small feature  [methane plume]
L2    adjective               │   └── 5  Space and time at scale
L3  ○ adjective    model      │       ├── ★ 5.1  One network per axis: SeparableINR and a year of daily maps at the cost of one  [sea surface temperature]
L3  ○ adverb       strategy   │       ├──   5.2  Minibatches of points: fitting millions of observations with pipekit-train  [along-track sea level]
L3  ○ noun                    │       └──   5.3  Read the field anywhere: decode a coarse map at any resolution with a local implicit decoder  ⚒  [sea surface temperature]
                              ├── III · Fields on a round planet (5): what changes on the sphere?
L2    noun                    │   └── 6  Encoders for the sphere
L3  ○ noun         structure  │       ├── ★ 6.1  Longitude wraps, the pole is a point: why raw lon/lat fails, and 3D Cartesian features  [surface air temperature]
L3  ◐ noun         structure  │       ├── ★ 6.2  Spherical-harmonic features: a band limit as a resolution  [global methane]
L3  ○ noun         structure  │       ├──   6.3  A region on the globe: Slepian and hybrid encoders for a basin  [Mediterranean sea level]
L3  ○ noun                    │       ├──   6.4  Equal-area pixels as features: a HEALPix feature grid  ⚒  [global methane]
L3  ○ noun         structure  │       └──   6.5  Context as input: elevation, land fraction and a GeoContextEncoder  [surface air temperature]
                              ├── IV · Slopes and physics (5): can the field obey the equations?
L2    verb                    │   └── 7  Differentiate the network
L3  ○ verb         primitive  │       ├── ★ 7.1  The slope of the sea is the current: geostrophic velocities from a fitted SIREN  [sea surface height]
L3  ○ verb         primitive  │       ├── ★ 7.2  Gradients on the sphere: surface gradient and Laplace–Beltrami of a global field  [global methane]
L3  ○ noun         model      │       ├──   7.3  Fit the slope, not the value: supervising a field through its derivatives  [wind and pressure]
L3  ○ noun                    │       ├── ★ 7.4  Physics as a penalty: an advection–diffusion residual at collocation points, and where it fails  [tracer in a river]
L3  ○ adjective    primitive  │       └──   7.5  Water that cannot pile up: divergence-free fields by construction  [ocean currents]
                              ├── V · Many fields, one network (5): what if every day is a new field?
L2    adjective               │   └── 8  Conditioning
L3  ○ adjective    model      │       ├── ★ 8.1  A code per day: FiLM conditioning with ConditionedINR  [sea surface temperature]
L3  ○ adverb       setup      │       ├──   8.2  A network that writes networks: HyperSIREN and GeneratedSiren  [sea surface temperature]
L3  ○ adverb                  │       ├──   8.3  No encoder at all: an auto-decoder with a latent table and shift modulation  ⚒  [sea surface temperature]
L3  ○ verb                    │       ├──   8.4  Learn to fit fast: a meta-learned starting point for each new field  [sea surface temperature]
L3  ○ adjective               │       └──   8.5  Filters under a code: FourierNet and GaborNet inside ConditionedINR  ⚒  [sea surface height]
                              ├── VI · Learn the map between fields (12): can a network learn the physics, not one solution?
L2    noun                    │   ├── 9  From a field to an operator
L3  ○ noun         model      │   │   ├── ★ 9.1  Vorticity now, vorticity tomorrow: what an operator learns, and a U-Net baseline  [ocean eddies]
L3  ○ adjective    model      │   │   └── ★ 9.2  Train at one resolution, run at another: what discretisation-invariant means, tested  [ocean eddies]
L2    noun                    │   ├── 10 Fourier neural operators
L3  ○ noun         model      │   │   ├── ★ 10.1 A convolution done in Fourier space: SpectralConv, kept modes, and the FNO  [ocean eddies]
L3  ○ adjective    structure  │   │   ├──   10.2 Walls are not periodic: domain padding for a closed basin  [wind-driven gyre]
L3  ○ adjective    model      │   │   ├──   10.3 Fewer weights, same skill: CP, Tucker and tensor-train factorised kernels  [ocean eddies]
L3  ○ noun         model      │   │   └──   10.4 Aliasing in the activation: CNO, anti-aliased activations and band-limited resizing  [ocean eddies]
L2    adjective               │   ├── 11 Local and multiscale operators
L3  ○ adjective    model      │   │   ├──   11.1 Fronts are local: wavelet neural operators and the multiscale wavelet transformer  [sea surface temperature fronts]
L3  ○ adjective    model      │   │   └──   11.2 A stencil plus a spectrum: the local neural operator  [ocean eddies]
L2    noun                    │   ├── 12 Operators on the sphere
L3  ○ noun         model      │   │   ├── ★ 12.1 The globe has no corners: the spherical FNO on a rotating shallow-water planet  [global shallow water]
L3  ○ adjective    structure  │   │   └──   12.2 Local on the sphere: spherical wavelet convolutions  [global shallow water]
L2    noun                    │   └── 13 Coasts, islands and swaths
L3  ◐ adverb       model      │       ├── ★ 13.1 Three routes round a coast: a regridded FNO, a Slepian ManifoldNO and a GeoFNO  ✎  [Mediterranean sea level]
L3  ◐ noun         model      │       └──   13.2 A curved swath without regridding: an FNO on index space with coordinates as channels  ✎  [satellite swath]
                              ├── VII · Step forward in time (4): what happens when the output is the next input?
L2    verb                    │   └── 14 Rollouts
L3  ○ verb         model      │       ├── ★ 14.1 One step is easy, a hundred are not: autoregressive rollouts and how the error grows  [ocean eddies]
L3  ○ adverb       model      │       ├──   14.2 Train on the rollout: multi-step losses, unrolled through time  [ocean eddies]
L3  ○ noun         primitive  │       ├──   14.3 Memory in the network: ConvLSTM and ConvGRU cells scanned over a sequence  [rain radar nowcasting]
L3  ○ noun         structure  │       └──   14.4 Attention over the field: windowed, linear and wavelet attention in a U-Net  [rain radar nowcasting]
                              ├── VIII · Know when the field is a guess (1): where should you not trust it?
L2    noun phrase             │   └── 15 Uncertainty heads
L3  ○ noun phrase  model      │       └──   15.1 Distance-aware heads on an operator: spectral normalisation and a random-feature GP output  [ocean eddies]
                              └── IX · Put it to work (2): does it beat the method people use today?
L1    sentence                    └── 16 Capstones
L1  ○ sentence     model              ├── ★ 16.1 Sea level from tracks: a neural field against the operators and optimal interpolation  [along-track sea level]
L1  ○ sentence     model              └──   16.2 An eddy emulator for one season: operator, rollout and the energy it loses  [ocean eddies]
```
:::

### Part I · A network you can call anywhere

*Can a network be the field itself?*

(tutorials-nf-geonnax-1)=
#### 1 · A field as a network

**Level 2 · noun.** The field, held as a network you can call anywhere. [The chapter in geonnax](https://jejjohnson.github.io/geonnax/tutorials/#nf-ch1).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 1.1 ★ | Feed it coordinates, get a temperature back | noun | `equinox.nn.MLP` (model) | sea surface temperature | a coordinate network, reading a fit anywhere | new |
| 1.2 ★ | Why the fronts go soft | adjective | — | sea surface temperature | spectral bias, the spectrum of a fit | new |
| 1.3 | Grid, basis or network? | noun | — | sea surface temperature | interpolation, a fitted basis, memory against error | new |

(tutorials-nf-geonnax-2)=
#### 2 · Encode the coordinates

**Level 2 · noun.** The features the network is fed in place of raw coordinates. [The chapter in geonnax](https://jejjohnson.github.io/geonnax/tutorials/#nf-ch2).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 2.1 ★ | Sines of the coordinates | noun | `GaussianFourierEncoder` (structure) | sea surface temperature | Gaussian Fourier features, the bandwidth | new |
| 2.2 ★ | Too sharp is noise | adjective | `GaussianFourierEncoder` (structure) | sea surface temperature | choosing the bandwidth on held-out pixels | new |
| 2.3 | Seasons and days come round | adjective | `CyclicEncoder` (structure) | air temperature at stations | cyclic encoders, standardised coordinates | new |
| 2.4 | Features that talk to each other | noun | `NeuralFieldMLP` (model) | air quality stations | interaction features, the BayesNF network | new |
| 2.5 | Fourier features are random features | noun | `OrthogonalRandomFeatures` (structure) | sea surface temperature | random features, the kernel at initialisation | new |

### Part II · Networks built for fields

*Which architecture draws a sharp front?*

(tutorials-nf-geonnax-3)=
#### 3 · Sine networks

**Level 2 · noun.** Another network: sines all the way down. [The chapter in geonnax](https://jejjohnson.github.io/geonnax/tutorials/#nf-ch3).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 3.1 ★ | SIREN: sine activations, their initialisation, and $\omega_0$ | noun | `SIREN` (model) | sea surface height | sine layers, the SIREN initialisation | new |
| 3.2 ★ | Fine and coarse in one network | noun | `MultiScaleSIREN` (model) | sea surface height | frequency bands, log-spaced $\omega_0$ | new |
| 3.3 | When SIREN fits the noise | adjective | `SIREN` (model) | sea surface height | overfitting between samples, choosing $\omega_0$ | new |

(tutorials-nf-geonnax-4)=
#### 4 · Multiply, don't stack

**Level 2 · noun.** Another network: filters that are multiplied, not stacked. [The chapter in geonnax](https://jejjohnson.github.io/geonnax/tutorials/#nf-ch4).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 4.1 | Multiplicative filter networks | noun | `FourierNet` (model) | sea surface height | FourierNet, GaborNet, sums of sines | new |
| 4.2 | Local wiggles | adjective | `GaborNet` (model) | methane plume | Gabor envelopes, ringing far from the feature | new |

(tutorials-nf-geonnax-5)=
#### 5 · Space and time at scale

**Level 2 · adjective.** Separable, so that a long record stays cheap. [The chapter in geonnax](https://jejjohnson.github.io/geonnax/tutorials/#nf-ch5).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 5.1 ★ | One network per axis | adjective | `SeparableINR` (model) | sea surface temperature | separable fields, rank | new |
| 5.2 | Minibatches of points | adverb | `pipekit_train.TrainingLoop` (strategy) | along-track sea level | minibatch training, pipekit-train | new |
| 5.3 | Read the field anywhere | noun | — | sea surface temperature | local implicit decoders, a latent grid | new ⚒ |

### Part III · Fields on a round planet

*What changes on the sphere?*

(tutorials-nf-geonnax-6)=
#### 6 · Encoders for the sphere

**Level 2 · noun.** The features of a round planet. [The chapter in geonnax](https://jejjohnson.github.io/geonnax/tutorials/#nf-ch6).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 6.1 ★ | Longitude wraps, the pole is a point | noun | `Cartesian3DEncoder` (structure) | surface air temperature | the date-line seam, 3D coordinates | new |
| 6.2 ★ | Spherical-harmonic features | noun | `SphericalHarmonicEncoder` (structure) | global methane | real spherical harmonics, a band limit as a resolution | rework, the methane guide |
| 6.3 | A region on the globe | noun | `SlepianEncoder` (structure) | Mediterranean sea level | Slepian functions, hybrid encoders | new |
| 6.4 | Equal-area pixels as features | noun | — | global methane | HEALPix, multiresolution feature grids | new ⚒ |
| 6.5 | Context as input | noun | `GeoContextEncoder` (structure) | surface air temperature | elevation, land fraction, the date | new |

### Part IV · Slopes and physics

*Can the field obey the equations?*

(tutorials-nf-geonnax-7)=
#### 7 · Differentiate the network

**Level 2 · verb.** Differentiate the field, and hold its slopes to the physics. [The chapter in geonnax](https://jejjohnson.github.io/geonnax/tutorials/#nf-ch7).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 7.1 ★ | The slope of the sea is the current | verb | `functax.diffops.gradient` (primitive) | sea surface height | autodiff of a field, geostrophy | new |
| 7.2 ★ | Gradients on the sphere | verb | `functax.diffops.surface_grad` (primitive) | global methane | surface gradient, Laplace–Beltrami | new |
| 7.3 | Fit the slope, not the value | noun | `SIREN` (model) | wind and pressure | derivative supervision | new |
| 7.4 ★ | Physics as a penalty | noun | — | tracer in a river | PDE residuals, collocation points, loss weights | new |
| 7.5 | Water that cannot pile up | adjective | `functax.diffops.curl2d` (primitive) | ocean currents | stream functions, divergence-free fields | new |

### Part V · Many fields, one network

*What if every day is a new field?*

(tutorials-nf-geonnax-8)=
#### 8 · Conditioning

**Level 2 · adjective.** Conditioned: one network for many days. [The chapter in geonnax](https://jejjohnson.github.io/geonnax/tutorials/#nf-ch8).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 8.1 ★ | A code per day | adjective | `ConditionedINR` (model) | sea surface temperature | FiLM, a conditioned SIREN | new |
| 8.2 | A network that writes networks | adverb | `HyperSIREN` (setup) | sea surface temperature | hypernetworks, generated weights | new |
| 8.3 | No encoder at all | adverb | — | sea surface temperature | auto-decoders, shift modulation | new ⚒ |
| 8.4 | Learn to fit fast | verb | — | sea surface temperature | meta-learning, a learned initialisation | new |
| 8.5 | Filters under a code | adjective | — | sea surface height | conditioned FourierNet and GaborNet | new ⚒ |

### Part VI · Learn the map between fields

*Can a network learn the physics, not one solution?*

(tutorials-nf-geonnax-9)=
#### 9 · From a field to an operator

**Level 2 · noun.** The map from one field to the next. [The chapter in geonnax](https://jejjohnson.github.io/geonnax/tutorials/#nf-ch9).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 9.1 ★ | Vorticity now, vorticity tomorrow | noun | `UNet` (model) | ocean eddies | operator learning, a U-Net baseline | new |
| 9.2 ★ | Train at one resolution, run at another | adjective | `FNO` (model) | ocean eddies | discretisation invariance, tested | new |

(tutorials-nf-geonnax-10)=
#### 10 · Fourier neural operators

**Level 2 · noun.** An operator with its weights on Fourier modes. [The chapter in geonnax](https://jejjohnson.github.io/geonnax/tutorials/#nf-ch10).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 10.1 ★ | A convolution done in Fourier space | noun | `FNO` (model) | ocean eddies | spectral convolution, kept modes, the FNO | new |
| 10.2 | Walls are not periodic | adjective | `DomainPadding` (structure) | wind-driven gyre | domain padding, boundary layers | new |
| 10.3 | Fewer weights, same skill | adjective | `FNO` (model) | ocean eddies | CP, Tucker and tensor-train weights | new |
| 10.4 | Aliasing in the activation | noun | `CNO` (model) | ocean eddies | anti-aliased activations, band-limited resizing, the CNO | new |

(tutorials-nf-geonnax-11)=
#### 11 · Local and multiscale operators

**Level 2 · adjective.** Local, so that a front stays where it is. [The chapter in geonnax](https://jejjohnson.github.io/geonnax/tutorials/#nf-ch11).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 11.1 | Fronts are local | adjective | `WNO` (model) | sea surface temperature fronts | wavelet neural operators, wavelet attention | new |
| 11.2 | A stencil plus a spectrum | adjective | `LNO` (model) | ocean eddies | local neural operators, receptive radius | new |

(tutorials-nf-geonnax-12)=
#### 12 · Operators on the sphere

**Level 2 · noun.** An operator on the globe. [The chapter in geonnax](https://jejjohnson.github.io/geonnax/tutorials/#nf-ch12).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 12.1 ★ | The globe has no corners | noun | `SFNO` (model) | global shallow water | the SFNO, one weight per degree | new |
| 12.2 | Local on the sphere | adjective | `SphericalWaveletConv` (structure) | global shallow water | needlets, spherical wavelet convolutions | new |

(tutorials-nf-geonnax-13)=
#### 13 · Coasts, islands and swaths

**Level 2 · noun.** An operator on a domain with coasts, islands or a curved grid. [The chapter in geonnax](https://jejjohnson.github.io/geonnax/tutorials/#nf-ch13).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 13.1 ★ | Three routes round a coast | adverb | `GeoFNO` (model) | Mediterranean sea level | regridding, ManifoldNO, GeoFNO | rework, Mediterranean SSH, three ways |
| 13.2 | A curved swath without regridding | noun | `FNO` (model) | satellite swath | index space, coordinates as channels | rework, FNO on curvilinear grids |

### Part VII · Step forward in time

*What happens when the output is the next input?*

(tutorials-nf-geonnax-14)=
#### 14 · Rollouts

**Level 2 · verb.** Step it forward, a hundred times over. [The chapter in geonnax](https://jejjohnson.github.io/geonnax/tutorials/#nf-ch14).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 14.1 ★ | One step is easy, a hundred are not | verb | `FNO` (model) | ocean eddies | rollouts, error growth, lost small scales | new |
| 14.2 | Train on the rollout | adverb | `FNO` (model) | ocean eddies | multi-step losses, unrolling | new |
| 14.3 | Memory in the network | noun | `scan_cell` (primitive) | rain radar nowcasting | ConvLSTM, ConvGRU, `scan_cell` | new |
| 14.4 | Attention over the field | noun | `WindowedAttention` (structure) | rain radar nowcasting | windowed, linear and wavelet attention | new |

### Part VIII · Know when the field is a guess

*Where should you not trust it?*

(tutorials-nf-geonnax-15)=
#### 15 · Uncertainty heads

**Level 2 · noun phrase.** The answer with a sign of how far it is from the training data. [The chapter in geonnax](https://jejjohnson.github.io/geonnax/tutorials/#nf-ch15).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 15.1 | Distance-aware heads on an operator | noun phrase | `RandomFeatureGaussianProcess` (model) | ocean eddies | spectral normalisation, an SNGP head | new |

### Part IX · Put it to work

*Does it beat the method people use today?*

(tutorials-nf-geonnax-16)=
#### 16 · Capstones

**Level 1 · sentence.** Sea level from tracks, and an emulator that lasts a season. [The chapter in geonnax](https://jejjohnson.github.io/geonnax/tutorials/#nf-ch16).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 16.1 ★ | Sea level from tracks | sentence | `SIREN` (model) | along-track sea level | a neural field against operators and optimal interpolation | new, [geonnax#135](https://github.com/jejjohnson/geonnax/issues/135) |
| 16.2 | An eddy emulator for one season | sentence | `FNO` (model) | ocean eddies | long rollouts, energy spectra, eddy statistics | new |

(tutorials-nf-others)=
## Taught in the lists of other subjects

These belong to this subject too, and each one is taught in the list of the library that owns it.

| Topic | Chapters |
| --- | --- |
| A field is a function | [functax 1 · Samples and coefficients](#tutorials-disc-functax-1) |
| Fixed bases: fit the coefficients | [functax 5 · Bases](#tutorials-disc-functax-5) |
| Parametrised bases | [functax 5 · Bases](#tutorials-disc-functax-5) |
| Physics penalties on a continuous field | [vardax 10 · Make it affordable](#tutorials-var-vardax-10), [geonnax 7 · Differentiate the network](#tutorials-nf-geonnax-7) |
| Neural differential equations | [integrix 14 · Gradients through time](#tutorials-integ-integrix-14) |

(tutorials-nf-elsewhere)=
## Owned elsewhere

- **RFF as a positional encoding** [A.4] 🔁: pyrox GP 9.4 Random-feature GPs [GP 7.7, 7.8, 7.17] (exists P `random_fourier_features`, P `rff_as_neural_networks`), [kernellib chapter 17](#tutorials-gp-kernellib-17) Random Fourier and orthogonal random features [GP 7.11], and the Bayesian-NN master list [BNN A.8], on [the Bayesian-NN page](#tutorials-bnn). The neural-field reading of the same map is a link from geonnax chapters [2](#tutorials-nf-geonnax-2) and [6](#tutorials-nf-geonnax-6), not a second tutorial.
- **Slepian positional encodings** [E.1] 🔁: pyrox GP 10.5 Spherical-harmonic and Slepian inducing features [GP 7.18, 7.19] and [kernellib chapter 2](#tutorials-gp-kernellib-2) Kernels on the sphere [GP 7.19–7.21]. geonnax's `SlepianEncoder` and `HybridSphericalSlepianEncoder` are linked from geonnax chapters [2](#tutorials-nf-geonnax-2) and [6](#tutorials-nf-geonnax-6).
- **Spherical-harmonic INRs on S²** [E.2] 🔁: [kernellib chapter 2](#tutorials-gp-kernellib-2) [GP 7.19–7.21] and pyrox GP 10.5 [GP 7.18]. The master list cites GP 7.21 here and GP 7.18 in its summary table; both are covered by those two chapters.
- **Neural SDE** [F.4] 🔁: not placed on [the Gaussianization page](#tutorials-gauss) either, and listed as missing there (`gauss_flows` has continuous-time flows but no SDE class was found).
- **pyrox-nn** has no tutorial from this list. Bayesian SIREN, Bayesian conditioning and the Bayesian Neural Field are Part G of the Bayesian-NN master list, taught as [pyrox-nn chapter 10](#tutorials-bnn-pyrox-nn-10) · Bayesian neural fields on [the Bayesian-NN page](#tutorials-bnn).

(tutorials-nf-missing)=
## Missing

Reported, not written. Nothing in the indexes or in the repos' docs implements these.

- Lazy training and feature learning in INRs [A.7] (no NTK or training-regime diagnostics).
- WIRE, the Gabor wavelet INR [B.5] (`GaborNet` is a multiplicative filter network, not WIRE).
- Volumetric rendering: NeRF, camera poses and ray marching, mip-NeRF, Plenoxels, Gaussian splatting, TensoRF [C.1–C.6], and with them H.4 and H.5.
- Signed-distance fields and occupancy networks [C.7, C.8].
- Set and function-space hypernetworks: DeepSets, Set Transformer [D.3].
- Meta-learning INRs (MAML, Reptile) and learned initialisations [D.4, D.5].
- Hashgrid encodings, instant-NGP and their collisions [E.3, E.4].
- Tri-plane encodings (EG3D) [E.5].
- XPINN and domain-decomposed PINNs [G.2].
- Adaptive loss weighting (NTK-based) [G.3] (`decomposed_loss` reports weighted terms but does not adapt the weights).
- Equivariant INRs [G.4].
- Total-variation and smoothness penalties [G.7] (only the graph-smoothness `laplacian_penalty` in kernellib exists).
- Sparsity-promoting regularisation: L1, group lasso [G.8].
- DeepONet and other branch-and-trunk operators (not on the master list; geonnax's operators are all spectral, wavelet, convolutional or local).
