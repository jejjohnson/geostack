---
title: "Follow the methane: the tutorial map"
subtitle: "GeoStack · library tutorials · 22 December 2026"
short_title: "Methane"
description: "From one leaking valve to the whole planet: plumax's own list of 176 notebooks in 35 chapters, each with its level, its role and what you call in it."
label: "tutorials-methane"
date: "2026-12-22"
keywords: ["tutorials", "methane", "plumes", "retrieval", "matched filter", "emission rates", "point sources", "inversion", "plumax", "radtrax", "radiomax", "tracerax"]
---

+++ {"part": "abstract"}

A valve is open somewhere: the gas drifts away in the wind, dims a few colours of the sunlight that passes through it, and a satellite writes down a slightly darker pixel.
This page lists plumax's 176 notebooks, which follow the gas from the valve to that pixel and then go back, from the pixel to the plume, to the kilograms and to the site that should be fixed.
The later parts ask how often a source leaks, what we never saw, and what a basin and the whole planet give off.

+++

The list was copied from the library's own contents page on 22 December 2026, so its chapters, numbers and tags are the ones you find there.
[Levels, roles and what you call](#library-tutorials-tags) says what the tags mean.

Ownership notes.

- plumax owns the plumes, the emission rates and the leak statistics, radtrax the light and the retrievals, radiomax the angles and the light path, and tracerax the particles. They have one list between them, in plumax.

(tutorials-methane-plumax)=
## plumax: Follow the methane (176 notebooks)

These are plumax's own chapters and notebooks, with plumax's numbers, so 1.1 is the same notebook here and there.
[plumax's page](https://jejjohnson.github.io/plumax/tutorials/) is the source: it also gives each chapter's objectives and equations, and lists what has to be built first.
★ marks its core path, and ⚒ a notebook that needs code we don't have yet.

:::{dropdown} The contents as a tree
```text
L1    sentence                Follow the methane (176)   ★ core path (91)   ⚒ needs new code (32)

                              I · The whole chain (2)
L1    sentence                └── 1 One leak, once through
L2  ✓ sentence     primitive      ├── ★ 1.1 From a valve to kilograms an hour, in one pass  [compressor station]
L2  ✓ noun         primitive      └── ★ 1.2 ppb, ppm·m, kg/m², kg/h: the units and the sizes  [compressor station]

                              II · The gas in the wind (19)
L2    noun                    ├── 2 The weather near the ground
L3  ✓ noun         structure  │   ├── ★ 2.1 Wind profile, friction velocity, heat: Monin–Obukhov  [open plain]
L3  ✓ noun         primitive  │   ├──   2.2 Stability classes and the mixing height  [open plain]
L3  ✓ noun         structure  │   └── ★ 2.3 Which wind? ERA5, WRF, and how wrong they are  [compressor station]
L2    noun                    ├── 3 The Gaussian plume
L3  ✓ noun         primitive  │   ├── ★ 3.1 From advection–diffusion to the plume formula  [compressor station]
L3  ✓ noun         primitive  │   ├── ★ 3.2 Ground, lid and dispersion curves  [compressor station]
L3  ✓ adjective    structure  │   ├──   3.3 Plume rise: hot gas, stacks and effective height  [flare]
L3  ✓ adjective    model      │   ├──   3.4 A meandering centreline  [pipeline blowout]
L3  ✓ noun                    │   └──   3.5 Several sources, lines and areas  ⚒  [landfill]
L2    noun                    ├── 4 The Gaussian puff
L3  ✓ noun         primitive  │   ├── ★ 4.1 One puff, then many: when puffs become a plume  [compressor station]
L3  ✓ adjective    structure  │   ├── ★ 4.2 Wind and leak that change with time  [gas well]
L3  ✓ adjective    structure  │   └──   4.3 Random puff paths: why one image isn't the mean  [pipeline blowout]
L2    noun                    ├── 5 Turbulence and particles
L3  ✓ noun         primitive  │   ├── ★ 5.1 Random walk or Langevin: the memory of an eddy  [compressor station]
L3  ✓ adjective    structure  │   ├──   5.2 Turbulence that changes with height (Hanna)  [open plain]
L3  ✓ adverb       primitive  │   └──   5.3 How many particles? Noise, kernels and cost  [compressor station]
L2    noun                    └── 6 Finite volumes and large eddies
L3  ✓ noun         primitive      ├── ★ 6.1 The plume on a grid: advection, diffusion, walls  [compressor station]
L3  ✓ noun         primitive      ├──   6.2 Closures: K-theory, Monin–Obukhov, Smagorinsky  [open plain]
L3  ✓ noun                        ├── ★ 6.3 Large-eddy simulation: what it resolves  ⚒  [pipeline blowout]
L3  ✓ verb                        ├──   6.4 One leak through all five transport models  ⚒  [compressor station]
L3  ✓ adverb                      └──   6.5 Learn the transport: an emulator and its adjoint  ⚒  [compressor station]

                              III · The light through the gas (14)
L2    noun                    ├── 7 Spectroscopy
L3  ✓ noun                    │   ├── ★ 7.1 Lines from HITRAN: strength, width, pressure  [column of air]
L3  ✓ noun         structure  │   ├── ★ 7.2 Voigt profiles and cross-section tables  [column of air]
L3  ✓ adverb                  │   └──   7.3 Line by line and the continuum, differentiable  [column of air]
L2    noun                    ├── 8 Beer–Lambert
L3  ○ noun         primitive  │   ├── ★ 8.1 One slab of gas: transmittance and optical depth  [column of air]
L3  ○ adverb       setup      │   ├── ★ 8.2 Linear, Taylor or exact: where the line bends  [compressor station]
L3  ○ noun         structure  │   └── ★ 8.3 The light path: Sun, ground, sensor, air mass  [desert scene]
L2    noun                    ├── 9 The full radiative-transfer model
L3  ✓ noun         setup      │   ├── ★ 9.1 An atmosphere in layers: pressure, heat, opacity  [column of air]
L3  ✓ noun         model      │   ├── ★ 9.2 Sun, surface, layers, sensor: radiance end to end  [desert scene]
L3  ✓ adjective    model      │   ├──   9.3 Layers against the slab: the error you accept  [desert scene]
L3  ✓ noun                    │   ├──   9.4 Scattering: Rayleigh, aerosol, two-stream  ⚒  [city scene]
L3  ✓ verb                    │   └──   9.5 Jacobians, and an emulator of the whole model  ⚒  [desert scene]
L2    noun                    └── 10 The instrument
L3  ✓ noun         structure      ├── ★ 10.1 Spectral response: from a spectrum to bands  [desert scene]
L3  ✓ noun         structure      ├──   10.2 Blur, pixels and noise  [desert scene]
L3  ✓ adjective                   └── ★ 10.3 Who sees what: point, area and global mappers  [world]

                              IV · Find the gas (27)
L2    verb                    ├── 11 Band ratios
L3  ✓ verb         primitive  │   ├── ★ 11.1 One pass, two bands: MBSP, SBMP and MBMP  [desert scene]
L3  ✓ noun         primitive  │   └──   11.2 Reference day, scale factor, and what fools them  [farmland scene]
L2    verb                    ├── 12 The matched filter
L3  ✓ verb         primitive  │   ├── ★ 12.1 Derive it: whitening, target, best linear score  [desert scene]
L3  ✓ noun         primitive  │   ├── ★ 12.2 The target: unit absorption, linear or finite plume  [desert scene]
L3  ✓ noun         setup      │   ├── ★ 12.3 The covariance: shrinkage and low rank  [desert scene]
L3  ✓ noun         primitive  │   └── ★ 12.4 Noise, threshold, and the smallest plume you can see  [desert scene]
L2    adjective               ├── 13 Advanced matched filters
L3  ✓ adjective    setup      │   ├── ★ 13.1 Clusters: a Gaussian mixture of backgrounds  [city scene]
L3  ✓ noun         primitive  │   ├── ★ 13.2 How many clusters? Size, shrinkage, soft or hard  [city scene]
L3  ✓ adjective    setup      │   ├──   13.3 Local windows, and one filter per detector column  ⚒  [farmland scene]
L3  ✓ adverb                  │   ├──   13.4 The plume in its own background: two passes  ⚒  [compressor station]
L3  ✓ adjective               │   ├──   13.5 Sparse, positive and albedo-corrected  ⚒  [desert scene]
L3  ✓ adjective               │   ├──   13.6 Heavy tails: log-normal, Student-t, ACE  ⚒  [city scene]
L3  ✓ noun                    │   ├──   13.7 Several gases at once  ⚒  [flare]
L3  ✓ adverb       setup      │   └──   13.8 One background from many scenes, streamed  [desert scene]
L2    noun                    ├── 14 The background
L3  ✓ noun                    │   ├── ★ 14.1 What would we see without the plume? Four answers  [farmland scene]
L3  ✓ adverb                  │   ├── ★ 14.2 Predict it from the other bands: PCA, kernels, GP  ⚒  [farmland scene]
L3  ✓ adverb       model      │   ├── ★ 14.3 Simulate it: surfaces through the full light model  [city scene]
L3  ✓ adverb                  │   ├── ★ 14.4 Learn it: an autoencoder and a flow  [farmland scene]
L3  ✓ adverb                  │   ├──   14.5 Simulate, then learn: pretrain and fine-tune  [city scene]
L3  ✓ adjective               │   └──   14.6 Carry the background's error into the gas  [farmland scene]
L2    verb                    ├── 15 The full retrieval
L3  ✓ verb         algorithm  │   ├── ★ 15.1 Optimal estimation: prior, Jacobian, posterior  [column of air]
L3  ✓ adjective    primitive  │   ├──   15.2 The matched filter as its flat-prior limit  [desert scene]
L3  ✓ noun                    │   └──   15.3 Methane, water and surface, fitted together  ⚒  [farmland scene]
L2    adverb                  └── 16 Learned detectors
L3  ✓ verb         primitive      ├── ★ 16.1 Implant a plume, and see if you find it  [desert scene]
L3  ✓ verb         model          ├── ★ 16.2 Train a U-Net on simulated plumes in real scenes  [desert scene]
L3  ✓ noun                        ├──   16.3 Simulated or real labels: mixing and domain shift  [city scene]
L3  ✓ verb                        └──   16.4 Matched filter or network? Score them fairly  [city scene]

                              V · Draw the plume, then doubt it (24)
L2    verb                    ├── 17 Plume segmentation
L3  ✓ verb                    │   ├── ★ 17.1 Smooth first: Gaussian, median and total variation  [desert scene]
L3  ✓ adverb       strategy   │   ├── ★ 17.2 One threshold: fixed, percentile, Otsu  [desert scene]
L3  ✓ adverb                  │   ├──   17.3 Two thresholds: hysteresis and growing regions  [compressor station]
L3  ✓ verb         strategy   │   ├── ★ 17.4 Connected components: area, merging and suppression  [compressor station]
L3  ✓ verb                    │   ├──   17.5 Morphology: open, close, fill holes, skeleton  [pipeline blowout]
L3  ✓ adverb       strategy   │   ├──   17.6 Watershed: plumes that touch  [gas field]
L3  ✓ adverb       strategy   │   ├──   17.7 Level sets and active contours  [compressor station]
L3  ✓ noun         structure  │   ├──   17.8 A wind cone and a source as priors  [compressor station]
L3  ✓ adverb                  │   ├── ★ 17.9 From a U-Net's probabilities to masks  [desert scene]
L3  ✓ noun                    │   ├──   17.10 One mask for each plume: instance segmentation  ⚒  [gas field]
L3  ✓ verb                    │   ├──   17.11 Score masks: overlap, matching and size  [city scene]
L3  ✓ adverb                  │   ├──   17.12 Markov random fields: graph cut and Gibbs sampling  ⚒  [compressor station]
L3  ✓ noun phrase             │   ├── ★ 17.13 Ensembles: a probability for each pixel  [desert scene]
L3  ✓ noun phrase             │   └──   17.14 A latent Gaussian field and its excursion set  ⚒  [compressor station]
L2    verb                    └── 18 Plume vetting
L3  ✓ noun                        ├── ★ 18.1 What fools a filter: carbonates, roofs, water, shadows, flares  [city scene]
L3  ✓ noun         primitive      ├── ★ 18.2 From a candidate to seeds and a background pool  [coal-mine vent]
L3  ✓ verb         algorithm      ├── ★ 18.3 The absorption-shape test: pairs, a ratio and its misfit  [coal-mine vent]
L3  ✓ verb         primitive      ├── ★ 18.4 The scene null: copies of the shape, and an honest p-value  [coal-mine vent]
L3  ✓ adjective    strategy       ├──   18.5 Is it shaped like a plume? Length, width and skeleton  [gas field]
L3  ✓ adjective    structure      ├──   18.6 Does it follow the wind? A cone and an origin  [compressor station]
L3  ✓ noun                        ├──   18.7 The connected-area score  ⚒  [desert scene]
L3  ✓ adverb       structure      ├──   18.8 A false-plume classifier: features and a random forest  [city scene]
L3  ✓ verb                        ├──   18.9 The decision: a cut, a p-value or a likelihood ratio  ⚒  [coal-mine vent]
L3  ✓ verb         strategy       └── ★ 18.10 Vet a whole scene with one operator  [desert scene]

                              VI · How much? (14)
L2    verb                    ├── 19 Mass balance
L3  ✓ noun         strategy   │   ├── ★ 19.1 What the mask costs: thresholds and lost mass  [compressor station]
L3  ✓ adverb       strategy   │   ├── ★ 19.2 Integrated mass enhancement (IME)  [compressor station]
L3  ✓ adverb       strategy   │   ├── ★ 19.3 Cross-sectional flux  [compressor station]
L3  ✓ noun         strategy   │   ├── ★ 19.4 Effective wind, and the full error budget  [compressor station]
L3  ✓ adjective               │   └──   19.5 Plumes cut by the image, in pieces, overlapping  ⚒  [pipeline blowout]
L2    verb                    ├── 20 Fit the image
L3  ✓ verb         algorithm  │   ├── ★ 20.1 A plume or puff that predicts the picture  [compressor station]
L3  ✓ adjective    primitive  │   ├── ★ 20.2 Rate and wind trade off: what can't be told apart  [compressor station]
L3  ✓ adverb       algorithm  │   ├──   20.3 Sample it: rate, source, wind and error model  [pipeline blowout]
L3  ✓ noun         algorithm  │   ├──   20.4 Two leaks in one plume  [gas field]
L3  ✓ adverb                  │   └──   20.5 Amortised: a posterior in milliseconds  ⚒  [compressor station]
L2    adverb                  └── 21 From radiance to rate, in one model
L3  ✓ adverb       algorithm      ├── ★ 21.1 The plume inside the light model  [desert scene]
L3  ✓ noun         algorithm      ├──   21.2 A leak that changes: 4D-Var on the grid model  [gas well]
L3  ✓ noun         primitive      ├──   21.3 Two satellites, one rate  [compressor station]
L3  ✓ adverb                      └──   21.4 No gradient? Ensemble inversion  ⚒  [compressor station]

                              VII · What is on the ground? (10)
L2    noun                    ├── 22 Find the infrastructure
L3  ✓ noun                    │   ├── ★ 22.1 Wells, tanks, flares, mines, landfills, farms from above  [gas field]
L3  ✓ noun                    │   ├── ★ 22.2 Labels from open maps: shifted, missing, out of date  [gas field]
L3  ✓ verb                    │   ├── ★ 22.3 What is in this tile? A classifier  [gas field]
L3  ✓ verb                    │   ├── ★ 22.4 Where exactly? Centres and boxes  ⚒  [gas field]
L3  ✓ verb         model      │   ├──   22.5 Outlines: segment the pad, count the tanks  [gas field]
L3  ✓ noun                    │   ├──   22.6 Beyond colour: radar, heat and night lights  [flare]
L3  ✓ adjective               │   └──   22.7 A new country: transfer, and an honest split by region  [gas field]
L2    noun                    └── 23 From detections to a map
L3  ✓ verb                        ├── ★ 23.1 One site seen many times: merge, match, deduplicate  [gas field]
L3  ✓ adjective                   ├── ★ 23.2 How complete is it? Missed sites, calibrated scores  [gas field]
L3  ✓ noun                        └──   23.3 New since last year: changes on the ground  [gas field]

                              VIII · Who did it? (7)
L2    verb                    └── 24 Attribution
L3  ✓ verb         primitive      ├── ★ 24.1 Run the air backwards: footprints  [gas field]
L3  ✓ verb         primitive      ├── ★ 24.2 Which site? Linear inversion, or none of them  [gas field]
L3  ✓ noun         algorithm      ├── ★ 24.3 The site map as a prior: footprint × infrastructure  [gas field]
L3  ✓ verb                        ├──   24.4 A plume with no site: send the detector back  [gas field]
L3  ✓ adjective    primitive      ├──   24.5 Rates can't be negative: log-normal inversion  [gas field]
L3  ✓ adjective    primitive      ├──   24.6 The wrong wind: an ensemble of footprints  [gas field]
L3  ✓ adverb       model          └──   24.7 A footprint emulator  [gas field]

                              IX · What can we see? (4)
L2    noun                    └── 25 Probability of detection
L3  ✓ noun         model          ├── ★ 25.1 Detection curves: logistic, log-logistic, probit  [controlled release]
L3  ✓ noun         model          ├── ★ 25.2 Wind, surface, Sun and clouds as covariates  [controlled release]
L3  ✓ verb                        ├──   25.3 Fit it from releases and implanted plumes  [controlled release]
L3  ✓ noun         primitive      └──   25.4 Several satellites: seen by at least one  [compressor station]

                              X · How often? (18)
L2    noun                    ├── 26 Persistency
L3  ✓ noun                    │   ├── ★ 26.1 Seen k times out of n: the detection fraction  [gas well]
L3  ✓ noun         structure  │   ├── ★ 26.2 Clear looks, misses and false alarms  [gas well]
L3  ✓ noun         primitive  │   ├── ★ 26.3 From a fraction to a rate: binomial to Poisson  [gas well]
L3  ✓ noun         primitive  │   ├── ★ 26.4 Wait time, occurrence, survival and hazard  [gas well]
L3  ✓ noun                    │   └──   26.5 False alarms that come back: a rate for each site  ⚒  [gas field]
L2    adjective               ├── 27 Advanced persistency
L3  ✓ adjective    model      │   ├── ★ 27.1 Day and season: satellites that pass at one hour  [landfill]
L3  ✓ adjective    model      │   ├── ★ 27.2 Leaks with memory: Weibull renewal  [gas well]
L3  ✓ adjective    algorithm  │   ├──   27.3 On and off: episodes that last hours to days  [gas well]
L3  ✓ adjective    model      │   ├──   27.4 Leaks that trigger leaks: Hawkes  [gas field]
L3  ✓ adjective               │   ├──   27.5 A rate that drifts: log-Gaussian Cox  ⚒  [gas well]
L3  ✓ adjective               │   ├──   27.6 The emission between overpasses: an OU process  ⚒  [landfill]
L3  ✓ adjective    primitive  │   ├── ★ 27.7 Found because it leaked: discovery bias  [gas well]
L3  ✓ adverb                  │   └──   27.8 Many sites: share what you know, keep them apart  [gas field]
L2    noun phrase             └── 28 Populations
L3  ✓ noun phrase  model          ├── ★ 28.1 When, how big, seen or not: the thinned process  [gas field]
L3  ✓ adjective    algorithm      ├── ★ 28.2 Heavy tails: a few leaks make most of the gas  [gas field]
L3  ✓ noun         primitive      ├── ★ 28.3 The missing-mass paradox  [gas field]
L3  ✓ noun                        ├──   28.4 The next blowout: extremes  [gas field]
L3  ✓ verb                        └──   28.5 Can you trust it? Simulation-based calibration  [gas field]

                              XI · From one leak to a basin (11)
L2    verb                    ├── 29 The total
L3  ✓ verb         primitive  │   ├── ★ 29.1 Seen, missed and diffuse: one account  [Permian basin]
L3  ✓ noun                    │   ├── ★ 29.2 Annual totals from snapshots  [Permian basin]
L3  ✓ noun         setup      │   ├──   29.3 Wide pixels: a basin from TROPOMI  [Permian basin]
L3  ✓ verb                    │   └──   29.4 Bottom-up and top-down don't agree  [Permian basin]
L2    verb                    └── 30 Across the scales
L3  ○ noun                        ├── ★ 30.1 One emission field, three kinds of satellite  [Permian basin]
L3  ○ verb                        ├── ★ 30.2 Going up: add leaks into wide pixels, lose no mass  [Permian basin]
L3  ○ verb                        ├── ★ 30.3 Going down: share a wide pixel among its sites  [Permian basin]
L3  ○ adverb                      ├── ★ 30.4 All at once: one joint estimate, no double counting  [Permian basin]
L3  ○ noun                        ├──   30.5 A plume inside a grid cell: nested transport  ⚒  [Permian basin]
L3  ○ noun                        ├──   30.6 A snapshot, a day, a year: the same link in time  [gas well]
L3  ○ verb                        └── ★ 30.7 From surveyed basins to the world, site by site  [world]

                              XII · The whole globe (21)
L2    noun                    ├── 31 The planet as a few boxes
L3  ✓ noun                    │   ├── ★ 31.1 One box: sources, sinks and a nine-year lifetime  [world]
L3  ✓ noun                    │   ├── ★ 31.2 Two boxes: north, south, and the OH between them  [world]
L3  ✓ noun                    │   ├── ★ 31.3 Isotopes: microbes, fossil gas or fire?  [world]
L3  ✓ adjective               │   ├── ★ 31.4 More leaks or less OH? Why the growth is ambiguous  [world]
L3  ✓ verb                    │   └──   31.5 What a cut buys: forcing, GWP and the delay  [world]
L2    noun                    ├── 32 Methane around the planet
L3  ✓ verb                    │   ├── ★ 32.1 Carry a gas on a sphere: poles, mass, real winds  ⚒  [world]
L3  ✓ noun                    │   ├──   32.2 Up and over: mixing, convection, stratosphere  ⚒  [world]
L3  ✓ noun                    │   ├── ★ 32.3 Burn it: OH, soils and the seasons  ⚒  [world]
L3  ✓ noun                    │   ├──   32.4 Emission maps: farms, fossil, waste, wetlands, fire  [world]
L3  ✓ noun                    │   └──   32.5 What the model should see: stations, satellite columns  [world]
L2    verb                    ├── 33 Invert the planet
L3  ✓ adverb                  │   ├── ★ 33.1 Regions and responses: the analytical inversion  [world]
L3  ✓ adverb                  │   ├── ★ 33.2 Global 4D-Var: a flux for every cell  ⚒  [world]
L3  ✓ adverb       strategy   │   ├── ★ 33.3 The ensemble way: a localised filter (LETKF)  [world]
L3  ✓ noun                    │   ├──   33.4 Sources and OH together: what data can't separate  [world]
L3  ✓ adjective               │   ├──   33.5 Bright deserts, stripes: bias that looks like gas  [world]
L3  ✓ noun                    │   └──   33.6 Wetlands: water, heat, and a season that peaks late  [wetland]
L2    verb                    └── 34 The planet's plumes
L3  ✓ verb         setup          ├── ★ 34.1 Scan the world: find every plume in TROPOMI  [world]
L3  ✓ verb                        ├── ★ 34.2 Real plume or artefact? The second model  [world]
L3  ✓ adverb                      ├──   34.3 Faint but steady: stack the days, turn with the wind  [world]
L3  ✓ verb                        ├──   34.4 Wide eyes call sharp eyes: tip and cue  [world]
L3  ✓ noun                        └── ★ 34.5 Global statistics: giants, small leaks, diffuse gas  [world]

                              XIII · Put it to work (5)
L1    sentence                └── 35 Capstones
L1  ○ sentence     algorithm      ├──   35.1 One scene, from photons to kilograms an hour  [compressor station]
L1  ○ sentence                    ├──   35.2 One facility, one year, four satellites  [gas well]
L1  ○ sentence                    ├──   35.3 One basin, 40 km wide, with its total  [Permian basin]
L1  ○ sentence                    ├──   35.4 One planet, one year, and its budget by region  ⚒  [world]
L1  ○ sentence                    └──   35.5 Leaks with a meter on them: blind test  ⚒  [controlled release]
```
:::

### Part I · The whole chain

*What happens before anyone knows?*

(tutorials-methane-plumax-1)=
#### 1 · One leak, once through

**Level 1 · sentence.** One leak, from the valve to kilograms an hour. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch1).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 1.1 ★ | From a valve to kilograms an hour, in one pass | sentence | `simulate_plume` (primitive) | compressor station | source, wind, light, picture, rate; what each step throws away | exists, [one leak from the valve to a picture of a real desert and back, one link of the real world at a time, and five teams against a meter](https://jejjohnson.github.io/plumax/ftm-one-pass/) |
| 1.2 ★ | ppb, ppm·m, kg/m², kg/h: the units and the sizes | noun | `ppm_m_to_column_mass` (primitive) | compressor station | mixing ratio, column, mass, rate; the size of a leak in every unit | exists, [one leak in every unit, the weight of a ppm·m through a real year, and leaks from a stove to a blowout](https://jejjohnson.github.io/plumax/ftm-units-and-sizes/) |

### Part II · The gas in the wind

*Where does it go?*

(tutorials-methane-plumax-2)=
#### 2 · The weather near the ground

**Level 2 · noun.** The wind and the heat near the ground. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch2).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 2.1 ★ | Wind profile, friction velocity, heat: Monin–Obukhov | noun | `SurfaceLayer` (structure) | open plain | log wind, friction velocity, Obukhov length, day against night | exists, [the law of the wind and the heat, tried on a year of wind over a plain, and where it stops](https://jejjohnson.github.io/plumax/ftm-wind-profile/) |
| 2.2 | Stability classes and the mixing height | noun | `golder_stability_class` (primitive) | open plain | classes A to F, Golder's curves, bulk Richardson number | exists, [the letter two ways, which one knows more, and the mixing height from balloons and ERA5](https://jejjohnson.github.io/plumax/ftm-six-letters/) |
| 2.3 ★ | Which wind? ERA5, WRF, and how wrong they are | noun | `MetField` (structure) | compressor station | wind at 10 m and at the plume, time gaps, an error bar for the wind | exists, [ERA5 and HRRR against airports and masts, and an error bar that holds on calm days](https://jejjohnson.github.io/plumax/ftm-which-wind/) |

(tutorials-methane-plumax-3)=
#### 3 · The Gaussian plume

**Level 2 · noun.** The transport model: a steady plume. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch3).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 3.1 ★ | From advection–diffusion to the plume formula | noun | `plume_concentration` (primitive) | compressor station | carrying against mixing, the steady plume, conserved flux | exists, [the bell, how it opens and a wall that weighs the gas, tried on 68 real releases](https://jejjohnson.github.io/plumax/ftm-plume-formula/) |
| 3.2 ★ | Ground, lid and dispersion curves | noun | `simulate_plume` (primitive) | compressor station | mirror sources, widths that grow, the mixing height | exists, [mirrors for the ground and the lid, and six curves against 68 real releases, by day and by night](https://jejjohnson.github.io/plumax/ftm-ground-and-lid/) |
| 3.3 | Plume rise: hot gas, stacks and effective height | adjective | `BriggsPlumeRise` (structure) | flare | momentum, buoyancy, final rise | exists, [one slice that climbs, Briggs' 1.6 and 2.6 from one number, and a year of flares](https://jejjohnson.github.io/plumax/ftm-hot-gas/) |
| 3.4 | A meandering centreline | adjective | `CentrelinePrior` (model) | pipeline blowout | a wavy axis, a prior on curves, widths on a snapshot | exists, [a prior on the middle learned from 545 satellite plumes, and a ruler that beats it in a gap](https://jejjohnson.github.io/plumax/ftm-wavy-axis/) |
| 3.5 | Several sources, lines and areas | noun | — | landfill | sums of plumes, lines, areas, moving sources | exists, [sums, lines and squares, when a field is a point, and how wide real landfill plumes start](https://jejjohnson.github.io/plumax/ftm-many-sources/) |

(tutorials-methane-plumax-4)=
#### 4 · The Gaussian puff

**Level 2 · noun.** The transport model: a row of puffs. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch4).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 4.1 ★ | One puff, then many: when puffs become a plume | noun | `simulate_puff` (primitive) | compressor station | release interval, overlap, the plume as a limit | exists, [how close puffs must be to make a plume, when a new leak arrives, and why a cut picture hides how wide a puff is](https://jejjohnson.github.io/plumax/ftm-one-puff/) |
| 4.2 ★ | Wind and leak that change with time | adjective | `WindSchedule` (structure) | gas well | wind schedules, history in a picture, a random walk on the rate | exists, [a real film of a metered leak read as a history, with and without the wind of those minutes, and a spring of wind beside the straight plume](https://jejjohnson.github.io/plumax/ftm-film/) |
| 4.3 | Random puff paths: why one image isn't the mean | adjective | `OUTurbulence` (structure) | pipeline blowout | correlated gusts, one snapshot, the average of many | exists, [gusts from a wind record against 400 simulated pictures, who shares a gust on 545 real plumes, and how many pictures make a mean](https://jejjohnson.github.io/plumax/ftm-random-paths/) |

(tutorials-methane-plumax-5)=
#### 5 · Turbulence and particles

**Level 2 · noun.** The transport model: particles in turbulence. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch5).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 5.1 ★ | Random walk or Langevin: the memory of an eddy | noun | `simulate_lagrangian` (primitive) | compressor station | eddy memory, early and late spreading | exists, [particles that toss a coin against gusts with a memory, and how long a real gust lasts, from the widths of 54 releases](https://jejjohnson.github.io/plumax/ftm-eddy-memory/) |
| 5.2 | Turbulence that changes with height (Hanna) | adjective | `HannaTurbulence` (structure) | open plain | profiles of gusts, the well-mixed test, reflection | exists, [three recipes for gusts that change with height, the test that mixed air stays mixed, and the gas of 63 real releases](https://jejjohnson.github.io/plumax/ftm-gusts-by-height/) |
| 5.3 | How many particles? Noise, kernels and cost | adverb | `simulate_lagrangian` (primitive) | compressor station | counting noise, boxes against kernels, time spent in a box | exists, [the noise of counting for a nose, a pixel and a whole plume, and four ways to need fewer particles](https://jejjohnson.github.io/plumax/ftm-how-many-particles/) |

(tutorials-methane-plumax-6)=
#### 6 · Finite volumes and large eddies

**Level 2 · noun.** The transport model: a grid of boxes. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch6).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 6.1 ★ | The plume on a grid: advection, diffusion, walls | noun | `simulate_eulerian_dispersion` (primitive) | compressor station | boxes, fluxes, a source smaller than a box, step size | exists, [what boxes do to a plume near its leak, a source that stays in its box, two winds that meet, and the test with even air](https://jejjohnson.github.io/plumax/ftm-boxes/) |
| 6.2 | Closures: K-theory, Monin–Obukhov, Smagorinsky | noun | `smagorinsky_k_h` (primitive) | open plain | eddy diffusivity from stability, height or shear | exists, [three recipes for the swirls inside a box on 63 real releases, two explanations that fit the same data, and heat that flows uphill](https://jejjohnson.github.io/plumax/ftm-closures/) |
| 6.3 ★ | Large-eddy simulation: what it resolves | noun | — | pipeline blowout | resolved and unresolved eddies, snapshots, averages | exists, [a large-eddy run of a warm afternoon in JAX, against a law from aeroplanes and the widths of real plumes](https://jejjohnson.github.io/plumax/ftm-large-eddies/) |
| 6.4 | One leak through all five transport models | verb | — | compressor station | plume, puff, particles, grid, large eddies, side by side | exists, [plume, puffs, particles, grid and large eddies on one leak, and which question needs which](https://jejjohnson.github.io/plumax/ftm-five-models/) |
| 6.5 | Learn the transport: an emulator and its adjoint | adverb | — | compressor station | training on runs, gradients that must match too | exists, [four networks that copy a grid model, the slopes of each, and nine sites found with them](https://jejjohnson.github.io/plumax/ftm-learned-transport/) |

### Part III · The light through the gas

*How does gas cast a shadow?*

(tutorials-methane-plumax-7)=
#### 7 · Spectroscopy

**Level 2 · noun.** The gas, as lines in a spectrum. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch7).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 7.1 ★ | Lines from HITRAN: strength, width, pressure | noun | — | column of air | line lists, intensity, broadening, temperature | exists, [125,509 lines and one record](https://jejjohnson.github.io/plumax/ftm-lines/) |
| 7.2 ★ | Voigt profiles and cross-section tables | noun | `radtrax.spectroscopy.TableOpacity` (structure) | column of air | Doppler and pressure widths, spectral sampling, tables in pressure and temperature | exists, [from lines to a table](https://jejjohnson.github.io/plumax/ftm-voigt-tables/) |
| 7.3 | Line by line and the continuum, differentiable | adverb | — | column of air | gradients in line parameters, water vapour between the lines | exists, [one gradient back to the list](https://jejjohnson.github.io/plumax/ftm-line-by-line/) |

(tutorials-methane-plumax-8)=
#### 8 · Beer–Lambert

**Level 2 · noun.** The light through one slab of gas. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch8).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 8.1 ★ | One slab of gas: transmittance and optical depth | noun | `radtrax.slab.forward_nonlinear` (primitive) | column of air | optical depth, transmittance, absorption that saturates | new |
| 8.2 ★ | Linear, Taylor or exact: where the line bends | adverb | `radtrax.slab.build_nb_lut` (setup) | compressor station | three forward models, strong plumes, a look-up table | new |
| 8.3 ★ | The light path: Sun, ground, sensor, air mass | noun | `radtrax.atmosphere.ViewingGeometry` (structure) | desert scene | two-way path, air-mass factor, the gas already there | new |

(tutorials-methane-plumax-9)=
#### 9 · The full radiative-transfer model

**Level 2 · noun.** The light through an atmosphere in layers. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch9).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 9.1 ★ | An atmosphere in layers: pressure, heat, opacity | noun | `radtrax.atmosphere.afgl_us_standard` (setup) | column of air | standard atmosphere, layers, optical depth level by level | exists, [49 layers](https://jejjohnson.github.io/plumax/ftm-layers/) |
| 9.2 ★ | Sun, surface, layers, sensor: radiance end to end | noun | `radtrax.ForwardModel` (model) | desert scene | solar spectrum, reflectance, solver, instrument | exists, [a desert as a lamp](https://jejjohnson.github.io/plumax/ftm-sun-to-sensor/) |
| 9.3 | Layers against the slab: the error you accept | adjective | `radtrax.ForwardModel` (model) | desert scene | surface-only pressure, error by band | exists, [what one slab gets wrong](https://jejjohnson.github.io/plumax/ftm-slab-or-layers/) |
| 9.4 | Scattering: Rayleigh, aerosol, two-stream | noun | — | city scene | light that takes another path, haze that hides or fakes gas | exists, [dust over Madrid](https://jejjohnson.github.io/plumax/ftm-haze/) ⚒ |
| 9.5 | Jacobians, and an emulator of the whole model | verb | — | desert scene | sensitivities by layer, a fast copy, checks on its slopes | exists, [a network that copies the model](https://jejjohnson.github.io/plumax/ftm-slopes/) ⚒ |

(tutorials-methane-plumax-10)=
#### 10 · The instrument

**Level 2 · noun.** The instrument that turns light into a picture. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch10).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 10.1 ★ | Spectral response: from a spectrum to bands | noun | `radtrax.instrument.SpectralResponseFunction` (structure) | desert scene | band integrals, order of averaging, response curves | exists, [eight satellites' bands](https://jejjohnson.github.io/plumax/ftm-spectral-response/) |
| 10.2 | Blur, pixels and noise | noun | `radtrax.instrument.PointSpreadFunction` (structure) | desert scene | point spread, pixel size, signal to noise | exists, [a leak over the desert](https://jejjohnson.github.io/plumax/ftm-blur-pixels-noise/) |
| 10.3 ★ | Who sees what: point, area and global mappers | adjective | — | world | pixel, swath, revisit, detection limit | exists, [eleven satellites](https://jejjohnson.github.io/plumax/ftm-who-sees-what/) |

### Part IV · Find the gas

*Is there a plume in this picture?*

(tutorials-methane-plumax-11)=
#### 11 · Band ratios

**Level 2 · verb.** Find the gas by dividing two bands. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch11).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 11.1 ★ | One pass, two bands: MBSP, SBMP and MBMP | verb | `radtrax.retrieval.mbmp.mbmp_signal` (primitive) | desert scene | two bands, two days, both at once | exists, [one leak, three ways](https://jejjohnson.github.io/plumax/ftm-two-bands/) |
| 11.2 | Reference day, scale factor, and what fools them | noun | `radtrax.retrieval.mbmp.scale_factor` (primitive) | farmland scene | choice of reference, calibration, surfaces that change | exists, [fields against a desert](https://jejjohnson.github.io/plumax/ftm-reference-day/) |

(tutorials-methane-plumax-12)=
#### 12 · The matched filter

**Level 2 · verb.** Find the gas with the best linear score. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch12).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 12.1 ★ | Derive it: whitening, target, best linear score | verb | `radtrax.retrieval.matched_filter.apply_image` (primitive) | desert scene | unmixing the background, unit response, signal to noise | exists, [the matched filter on a desert](https://jejjohnson.github.io/plumax/ftm-matched-filter/) |
| 12.2 ★ | The target: unit absorption, linear or finite plume | noun | `radtrax.retrieval.matched_filter.unit_absorption_target` (primitive) | desert scene | a fingerprint from the light model, strong plumes | exists, [methane's fingerprint](https://jejjohnson.github.io/plumax/ftm-target/) |
| 12.3 ★ | The covariance: shrinkage and low rank | noun | `radtrax.retrieval.matched_filter.estimate_cov_lowrank` (setup) | desert scene | too few pixels, shrinkage, low-rank plus noise | exists, [a covariance from few pixels](https://jejjohnson.github.io/plumax/ftm-covariance/) |
| 12.4 ★ | Noise, threshold, and the smallest plume you can see | noun | `radtrax.retrieval.matched_filter.detection_threshold` (primitive) | desert scene | score noise, sensitivity, false alarms against misses | exists, [false alarms and missed leaks](https://jejjohnson.github.io/plumax/ftm-smallest-plume/) |

(tutorials-methane-plumax-13)=
#### 13 · Advanced matched filters

**Level 2 · adjective.** Mixed, local or heavy-tailed: a background that isn't one Gaussian. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch13).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 13.1 ★ | Clusters: a Gaussian mixture of backgrounds | adjective | `radtrax.retrieval.matched_filter.gmm_cluster_background` (setup) | city scene | one background per surface, mixtures | exists, [kinds of ground in a city](https://jejjohnson.github.io/plumax/ftm-clusters/) |
| 13.2 ★ | How many clusters? Size, shrinkage, soft or hard | noun | `radtrax.retrieval.matched_filter.apply_cluster_mf` (primitive) | city scene | small clusters, choosing the number, shared strength | exists, [how small a cluster may get](https://jejjohnson.github.io/plumax/ftm-how-many-clusters/) |
| 13.3 | Local windows, and one filter per detector column | adjective | `radtrax.retrieval.matched_filter.adaptive_window_background` (setup) | farmland scene | moving statistics, stripes, grouping by any map | exists, [neighbours, columns or kinds](https://jejjohnson.github.io/plumax/ftm-local-windows/) ⚒ |
| 13.4 | The plume in its own background: two passes | adverb | — | compressor station | contamination, masking, estimating again | exists, [a plume in its own background](https://jejjohnson.github.io/plumax/ftm-two-passes/) ⚒ |
| 13.5 | Sparse, positive and albedo-corrected | adjective | — | desert scene | few pixels hold gas, bright and dark ground | exists, [a price on gas](https://jejjohnson.github.io/plumax/ftm-sparse/) ⚒ |
| 13.6 | Heavy tails: log-normal, Student-t, ACE | adjective | — | city scene | outliers, log scale, angle in place of size | exists, [strange pixels in a city](https://jejjohnson.github.io/plumax/ftm-heavy-tails/) ⚒ |
| 13.7 | Several gases at once | noun | — | flare | CO₂, water vapour and methane fitted together | exists, [methane beside carbon monoxide](https://jejjohnson.github.io/plumax/ftm-several-gases/) ⚒ |
| 13.8 | One background from many scenes, streamed | adverb | `radtrax.retrieval.matched_filter.streaming_background` (setup) | desert scene | running mean and covariance, archives that don't fit in memory | exists, [twelve deserts for a thirteenth](https://jejjohnson.github.io/plumax/ftm-many-scenes/) |

(tutorials-methane-plumax-14)=
#### 14 · The background

**Level 2 · noun.** The scene as it would be without the plume. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch14).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 14.1 ★ | What would we see without the plume? Four answers | noun | — | farmland scene | scene statistics, other bands, simulation, learning | exists, [four backgrounds for one leak](https://jejjohnson.github.io/plumax/ftm-four-backgrounds/) |
| 14.2 ★ | Predict it from the other bands: PCA, kernels, GP | adverb | — | farmland scene | regression, masked pixels, an error bar | exists, [the methane bands from the others](https://jejjohnson.github.io/plumax/ftm-other-bands/) ⚒ |
| 14.3 ★ | Simulate it: surfaces through the full light model | adverb | `radtrax.ForwardModel` (model) | city scene | surface spectra, geometry, water vapour, synthetic scenes | exists, [a city computed from surfaces](https://jejjohnson.github.io/plumax/ftm-simulated-ground/) |
| 14.4 ★ | Learn it: an autoencoder and a flow | adverb | — | farmland scene | a low-dimensional scene, likelihood, anomaly | exists, [an autoencoder and a flow](https://jejjohnson.github.io/plumax/ftm-learned-ground/) |
| 14.5 | Simulate, then learn: pretrain and fine-tune | adverb | — | city scene | synthetic first, real second, what carries over | exists, [simulated pixels first](https://jejjohnson.github.io/plumax/ftm-pretrain/) |
| 14.6 | Carry the background's error into the gas | adjective | — | farmland scene | predictive variance, correlated errors, honest pixels | exists, [from the background to the kilograms](https://jejjohnson.github.io/plumax/ftm-error-into-gas/) |

(tutorials-methane-plumax-15)=
#### 15 · The full retrieval

**Level 2 · verb.** Retrieve the gas, with a prior and an error bar. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch15).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 15.1 ★ | Optimal estimation: prior, Jacobian, posterior | verb | `radtrax.retrieval.var3d.run_gauss_newton` (algorithm) | column of air | prior, forward model, averaging kernel, degrees of freedom | exists, [a guess and the light, weighed together](https://jejjohnson.github.io/plumax/ftm-optimal-estimation/) |
| 15.2 | The matched filter as its flat-prior limit | adjective | `radtrax.retrieval.matched_filter.apply_image` (primitive) | desert scene | one gas, one pass, no prior | exists, [the filter and the retrieval on one desert](https://jejjohnson.github.io/plumax/ftm-flat-prior/) |
| 15.3 | Methane, water and surface, fitted together | noun | — | farmland scene | a joint state, trade-offs between causes | exists, [two days over Dutch fields](https://jejjohnson.github.io/plumax/ftm-together/) ⚒ |

(tutorials-methane-plumax-16)=
#### 16 · Learned detectors

**Level 2 · adverb.** With a network that has seen many plumes. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch16).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 16.1 ★ | Implant a plume, and see if you find it | verb | `radtrax.slab.inject_plume` (primitive) | desert scene | injection, recovery curves, real backgrounds | exists, [the same desert, with leaks of our own in it](https://jejjohnson.github.io/plumax/ftm-implant/) |
| 16.2 ★ | Train a U-Net on simulated plumes in real scenes | verb | `geonnax.UNet` (model) | desert scene | simulated gas, real ground, a probability for each pixel | exists, [eight deserts to learn from, a ninth to test](https://jejjohnson.github.io/plumax/ftm-unet/) |
| 16.3 | Simulated or real labels: mixing and domain shift | noun | — | city scene | domain gap, label noise, mixtures | exists, [trained here, tested there, and who drew the outline](https://jejjohnson.github.io/plumax/ftm-labels/) |
| 16.4 | Matched filter or network? Score them fairly | verb | — | city scene | same false alarms, hard cases, plumes by size | exists, [four detectors, one promise, the same leaks](https://jejjohnson.github.io/plumax/ftm-fair/) |

### Part V · Draw the plume, then doubt it

*Which pixels are the plume, and is it really gas?*

(tutorials-methane-plumax-17)=
#### 17 · Plume segmentation

**Level 2 · verb.** Draw the plume. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch17).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 17.1 ★ | Smooth first: Gaussian, median and total variation | verb | — | desert scene | noise, edges kept or lost, how much to blur | exists, [squint at a leak, without finding more](https://jejjohnson.github.io/plumax/ftm-smooth/) |
| 17.2 ★ | One threshold: fixed, percentile, Otsu | adverb | `PlumeMask` (strategy) | desert scene | histograms, false alarms, small plumes | exists, [four rules for one line, and the one that keeps its promise](https://jejjohnson.github.io/plumax/ftm-one-threshold/) |
| 17.3 | Two thresholds: hysteresis and growing regions | adverb | — | compressor station | seeds, faint tails, regions that leak | exists, [a strict line that finds, a loose one that draws](https://jejjohnson.github.io/plumax/ftm-two-thresholds/) |
| 17.4 ★ | Connected components: area, merging and suppression | verb | `PlumeMask` (strategy) | compressor station | 4 or 8 neighbours, a smallest area, overlapping pieces | exists, [how small, how near, and which of two](https://jejjohnson.github.io/plumax/ftm-pieces/) |
| 17.5 | Morphology: open, close, fill holes, skeleton | verb | — | pipeline blowout | structuring elements, gaps, the centreline | exists, [a leak of 15 tons an hour, opened and closed](https://jejjohnson.github.io/plumax/ftm-morphology/) |
| 17.6 | Watershed: plumes that touch | adverb | `geoops.segment.Watershed` (strategy) | gas field | markers, basins, two plumes in one mask | exists, [flood the map from its peaks](https://jejjohnson.github.io/plumax/ftm-touching/) |
| 17.7 | Level sets and active contours | adverb | `geoops.segment.ChanVese` (strategy) | compressor station | a smooth edge, Chan–Vese, a moving front | exists, [a front that stops at the edge, and what beats it](https://jejjohnson.github.io/plumax/ftm-level-sets/) |
| 17.8 | A wind cone and a source as priors | noun | `WindAdvectionCone` (structure) | compressor station | a downwind sector, the origin, masks that start at a source | exists, [ask one place instead of the whole map](https://jejjohnson.github.io/plumax/ftm-wind-cone/) |
| 17.9 ★ | From a U-Net's probabilities to masks | adverb | — | desert scene | calibration, a threshold from false alarms, pieces | exists, [one line that finds, one that draws](https://jejjohnson.github.io/plumax/ftm-network-masks/) |
| 17.10 | One mask for each plume: instance segmentation | noun | — | gas field | boxes and masks, plumes that overlap, shape gates | exists, [each pixel walks to its source](https://jejjohnson.github.io/plumax/ftm-one-each/) |
| 17.11 | Score masks: overlap, matching and size | verb | — | city scene | IoU, matched plumes, scores by size of plume | exists, [five ways to draw, five scores](https://jejjohnson.github.io/plumax/ftm-score-masks/) |
| 17.12 | Markov random fields: graph cut and Gibbs sampling | adverb | — | compressor station | neighbours that agree, the best mask, samples of masks | exists, [the best of all masks, and how sure it is](https://jejjohnson.github.io/plumax/ftm-neighbours/) |
| 17.13 ★ | Ensembles: a probability for each pixel | noun phrase | — | desert scene | members, their spread, a calibrated probability | exists, [eight networks and their quarrel](https://jejjohnson.github.io/plumax/ftm-ensemble/) |
| 17.14 | A latent Gaussian field and its excursion set | noun phrase | — | compressor station | a field under the map, a level, a region above it | exists, [a region that is right as a whole](https://jejjohnson.github.io/plumax/ftm-excursion/) |

(tutorials-methane-plumax-18)=
#### 18 · Plume vetting

**Level 2 · verb.** Doubt the plume, and test it. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch18).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 18.1 ★ | What fools a filter: carbonates, roofs, water, shadows, flares | noun | — | city scene | surfaces that look like methane, heat, dark pixels | exists, [the false finds of three real scenes, one by one](https://jejjohnson.github.io/plumax/ftm-fools/) |
| 18.2 ★ | From a candidate to seeds and a background pool | noun | `select_seeds` (primitive) | coal-mine vent | the top pixels, growth, similar ground outside | exists, [strong pixels are lucky pixels](https://jejjohnson.github.io/plumax/ftm-seeds/) |
| 18.3 ★ | The absorption-shape test: pairs, a ratio and its misfit | verb | `vet_candidate` (algorithm) | coal-mine vent | pixel pairs, a ratio spectrum, shape against size | exists, [a low misfit is strong evidence, a middling one says little](https://jejjohnson.github.io/plumax/ftm-ratio/) |
| 18.4 ★ | The scene null: copies of the shape, and an honest p-value | verb | `null_pvalue` (primitive) | coal-mine vent | copies turned and moved, scores where there is no gas | exists, [a p-value that breaks its promise, and a repair](https://jejjohnson.github.io/plumax/ftm-null/) |
| 18.5 | Is it shaped like a plume? Length, width and skeleton | adjective | `PlumeShapeFilter` (strategy) | gas field | fibre length, major axis, compact impostors | exists, [the default gate drops half of the published plumes](https://jejjohnson.github.io/plumax/ftm-shape/) |
| 18.6 | Does it follow the wind? A cone and an origin | adjective | `WindAdvectionCone` (structure) | compressor station | a downwind sector, the source at the tip, the direction | exists, [a second witness, and what it costs](https://jejjohnson.github.io/plumax/ftm-wind/) |
| 18.7 | The connected-area score | noun | — | desert scene | the highest threshold that keeps an area, scenes ranked by extent | exists, [23 scenes ranked; the page brings its own code](https://jejjohnson.github.io/plumax/ftm-area/) |
| 18.8 | A false-plume classifier: features and a random forest | adverb | `PlumeQNDFeatures` (structure) | city scene | contrast, z-score, quantile features, labels | exists, [trained on 16 scenes, tested on seven others](https://jejjohnson.github.io/plumax/ftm-forest/) |
| 18.9 | The decision: a cut, a p-value or a likelihood ratio | verb | — | coal-mine vent | thresholds that depend on the sensor, the fit's noise | exists, [subtract or divide; the page brings its own code](https://jejjohnson.github.io/plumax/ftm-decide/) |
| 18.10 ★ | Vet a whole scene with one operator | verb | `PlumeVetting` (strategy) | desert scene | every candidate, its null, a table of scores | exists, [67 candidates in one table](https://jejjohnson.github.io/plumax/ftm-whole/) |

### Part VI · How much?

*How many kilograms an hour?*

(tutorials-methane-plumax-19)=
#### 19 · Mass balance

**Level 2 · verb.** Turn the mass in the picture into a rate. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch19).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 19.1 ★ | What the mask costs: thresholds and lost mass | noun | `PlumeMask` (strategy) | compressor station | threshold, connected pixels, what the mask leaves out | exists, [kilograms, and which pixels count](https://jejjohnson.github.io/plumax/ftm-mask-cost/) |
| 19.2 ★ | Integrated mass enhancement (IME) | adverb | `IMEEstimate` (strategy) | compressor station | mass, length, residence time | exists, [one mass, three lengths, and twelve published plumes weighed again](https://jejjohnson.github.io/plumax/ftm-mass-enhancement/) |
| 19.3 ★ | Cross-sectional flux | adverb | `CrossSectionalFlux` (strategy) | compressor station | mass through a line, many lines, scatter | exists, [a plume cut into slices, each with an answer of its own](https://jejjohnson.github.io/plumax/ftm-flux-lines/) |
| 19.4 ★ | Effective wind, and the full error budget | noun | `EffectiveWindSpeed` (strategy) | compressor station | wind and length that belong together, calibration, sources of error | exists, [a wind for each length, and an error bar that holds](https://jejjohnson.github.io/plumax/ftm-effective-wind/) |
| 19.5 | Plumes cut by the image, in pieces, overlapping | adjective | — | pipeline blowout | fetch, fragments, two plumes in one mask | exists, [a cut, a hole and a neighbour; the page brings its own code](https://jejjohnson.github.io/plumax/ftm-broken-plumes/) |

(tutorials-methane-plumax-20)=
#### 20 · Fit the image

**Level 2 · verb.** Fit a plume model to the picture. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch20).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 20.1 ★ | A plume or puff that predicts the picture | verb | `infer_emission_rate` (algorithm) | compressor station | image as data, likelihood, start points | exists, [a plume fitted to the picture, and why its error bar is too small](https://jejjohnson.github.io/plumax/ftm-fit-plume/) |
| 20.2 ★ | Rate and wind trade off: what can't be told apart | adjective | `fit_diagnostics` (primitive) | compressor station | ratio of rate to wind, priors that decide | exists, [the picture fixes the leak over the wind, and the wind's error does the rest](https://jejjohnson.github.io/plumax/ftm-rate-or-wind/) |
| 20.3 | Sample it: rate, source, wind and error model | adverb | `infer_emission_rate` (algorithm) | pipeline blowout | NUTS, heavy-tailed noise, posterior checks | exists, [every answer that fits, three ideas of an error, and bars that hold](https://jejjohnson.github.io/plumax/ftm-posterior/) |
| 20.4 | Two leaks in one plume | noun | `infer_multi_source` (algorithm) | gas field | how many sources, switches, shared wind | exists, [switches for four wells, and why a bent plume makes leaks that don't exist](https://jejjohnson.github.io/plumax/ftm-two-leaks/) |
| 20.5 | Amortised: a posterior in milliseconds | adverb | — | compressor station | train once, many images, checks on calibration | exists, [a network that answers at once, and what it must have seen; the page brings its own code](https://jejjohnson.github.io/plumax/ftm-amortised/) |

(tutorials-methane-plumax-21)=
#### 21 · From radiance to rate, in one model

**Level 2 · adverb.** In one model, straight from the radiance. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch21).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 21.1 ★ | The plume inside the light model | adverb | `solve_coupled` (algorithm) | desert scene | no separate retrieval, radiance residuals | exists, [a plume fitted to the light, when that beats the map, and what the leftover says](https://jejjohnson.github.io/plumax/ftm-one-fit/) |
| 21.2 | A leak that changes: 4D-Var on the grid model | noun | `solve_4dvar` (algorithm) | gas well | adjoint, window, background gas | exists, [a burst found from a few pictures, and bars that hold in torn gas](https://jejjohnson.github.io/plumax/ftm-changing-leak/) |
| 21.3 | Two satellites, one rate | noun | `fuse_observations` (primitive) | compressor station | offsets, quality flags, shared error | exists, [offsets that never average out, shared leaks and a cloud](https://jejjohnson.github.io/plumax/ftm-two-satellites/) |
| 21.4 | No gradient? Ensemble inversion | adverb | — | compressor station | ensembles in place of slopes, spread | exists, [a crowd of guesses, and a simulator of torn gas in the box; the page brings its own code](https://jejjohnson.github.io/plumax/ftm-no-slopes/) |

### Part VII · What is on the ground?

*What could be leaking here?*

(tutorials-methane-plumax-22)=
#### 22 · Find the infrastructure

**Level 2 · noun.** The infrastructure on the ground. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch22).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 22.1 ★ | Wells, tanks, flares, mines, landfills, farms from above | noun | — | gas field | what each one looks like, and how it leaks | exists, [nine kinds of sites in real pictures, their size in pixels, and how they leak](https://jejjohnson.github.io/plumax/ftm-from-above/) |
| 22.2 ★ | Labels from open maps: shifted, missing, out of date | noun | — | gas field | registers, offsets, absent labels | exists, [how far off, how incomplete and how old the open map is, and what that does to a detector](https://jejjohnson.github.io/plumax/ftm-open-maps/) |
| 22.3 ★ | What is in this tile? A classifier | verb | — | gas field | image tiles, rare classes, bands beyond colour | exists, [eight kinds, weights for the rare ones, and how many alarms are true](https://jejjohnson.github.io/plumax/ftm-tile/) |
| 22.4 ★ | Where exactly? Centres and boxes | verb | — | gas field | heatmaps, boxes, small objects | exists, [hills on the middles, a box at each, and a look at the mistakes; the page brings its own code](https://jejjohnson.github.io/plumax/ftm-where/) |
| 22.5 | Outlines: segment the pad, count the tanks | verb | `geonnax.UNet` (model) | gas field | masks, shapes, counts | exists, [outlines that work, and tanks that are smaller than a pixel](https://jejjohnson.github.io/plumax/ftm-count-tanks/) |
| 22.6 | Beyond colour: radar, heat and night lights | noun | — | flare | metal in radar, hot spots, lights in the desert | exists, [echoes of tanks, flames at night, and the lights of the field](https://jejjohnson.github.io/plumax/ftm-beyond-colour/) |
| 22.7 | A new country: transfer, and an honest split by region | adjective | — | gas field | leakage between tiles, new regions, few labels | exists, [nine fields on four continents, and a split that doesn't flatter](https://jejjohnson.github.io/plumax/ftm-new-country/) |

(tutorials-methane-plumax-23)=
#### 23 · From detections to a map

**Level 2 · noun.** The map of sites, and what it is missing. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch23).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 23.1 ★ | One site seen many times: merge, match, deduplicate | verb | — | gas field | radius, names, one row per site | exists, [6,239 finds in eight pictures become one row for each site](https://jejjohnson.github.io/plumax/ftm-one-site/) |
| 23.2 ★ | How complete is it? Missed sites, calibrated scores | adjective | — | gas field | base rates, precision, recall, capture twice | exists, [three lists, a check by eye, and a score that means the map](https://jejjohnson.github.io/plumax/ftm-how-complete/) |
| 23.3 | New since last year: changes on the ground | noun | — | gas field | change between dates, new pads, abandoned ones | exists, [nine autumns of the same 1,248 places, checked by eye](https://jejjohnson.github.io/plumax/ftm-since-last-year/) |

### Part VIII · Who did it?

*Where did it come from?*

(tutorials-methane-plumax-24)=
#### 24 · Attribution

**Level 2 · verb.** Attribute the gas to a site. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch24).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 24.1 ★ | Run the air backwards: footprints | verb | `compute_footprint` (primitive) | gas field | backward particles, sensitivity to the ground | exists, [the ground that one pixel listens to, and why a real plume looks different](https://jejjohnson.github.io/plumax/ftm-footprint/) |
| 24.2 ★ | Which site? Linear inversion, or none of them | verb | `linear_gaussian_inversion` (primitive) | gas field | rates per site, an extra class for nobody | exists, [182 real sites, a wind that is off, and the answer nobody](https://jejjohnson.github.io/plumax/ftm-which/) |
| 24.3 ★ | The site map as a prior: footprint × infrastructure | noun | `infer_masked_k_sources` (algorithm) | gas field | wind evidence times what is there | exists, [what stands at a site as a prior, and what a wrong map costs](https://jejjohnson.github.io/plumax/ftm-prior/) |
| 24.4 | A plume with no site: send the detector back | verb | — | gas field | surprise as a signal, looking again | exists, [the ground to search after one plume and after two, and ten real places that the map lacks](https://jejjohnson.github.io/plumax/ftm-nobody/) |
| 24.5 | Rates can't be negative: log-normal inversion | adjective | `lognormal_inversion` (primitive) | gas field | positive rates, skewed errors | exists, [why negatives must not be set to zero, and a log-normal solve that takes many steps](https://jejjohnson.github.io/plumax/ftm-positive/) |
| 24.6 | The wrong wind: an ensemble of footprints | adjective | `ensemble_footprints` (primitive) | gas field | many winds, transport error as covariance | exists, [452 real plumes against a weather model, and twenty winds averaged or weighed](https://jejjohnson.github.io/plumax/ftm-winds/) |
| 24.7 | A footprint emulator | adverb | `FootprintEmulator` (model) | gas field | a network for the footprint, calibration | exists, [a network that runs in the browser, against a plain interpolation](https://jejjohnson.github.io/plumax/ftm-emulator/) |

### Part IX · What can we see?

*How likely were we to catch it?*

(tutorials-methane-plumax-25)=
#### 25 · Probability of detection

**Level 2 · noun.** The chance that a satellite sees a leak. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch25).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 25.1 ★ | Detection curves: logistic, log-logistic, probit | noun | `LogisticPOD` (model) | controlled release | half-point, slope, choice of link | exists, [five tests with a meter on the gas, and four shapes that only differ where nobody tested](https://jejjohnson.github.io/plumax/ftm-detection-curve/) |
| 25.2 ★ | Wind, surface, Sun and clouds as covariates | noun | `FullVaryingCoefficientPOD` (model) | controlled release | rate over wind, brightness, angle | exists, [real wind, 16 real scenes, and one number that replaces all conditions](https://jejjohnson.github.io/plumax/ftm-conditions/) |
| 25.3 | Fit it from releases and implanted plumes | verb | — | controlled release | misses are data, simulated against metered | exists, [1,200 leaks of our own and nine real ones, and how far they agree](https://jejjohnson.github.io/plumax/ftm-metered/) |
| 25.4 | Several satellites: seen by at least one | noun | `pod_union` (primitive) | compressor station | union, coverage, uncertain curves | exists, [two sensors on one plane, two satellites under one sky, and what goes inside the product](https://jejjohnson.github.io/plumax/ftm-at-least-one/) |

### Part X · How often?

*What did we not see?*

(tutorials-methane-plumax-26)=
#### 26 · Persistency

**Level 2 · noun.** How often a site leaks. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch26).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 26.1 ★ | Seen k times out of n: the detection fraction | noun | — | gas well | looks, detections, small numbers | exists, [84 plumes in 121 passes, and how little 15 looks can say](https://jejjohnson.github.io/plumax/ftm-seen-k-of-n/) |
| 26.2 ★ | Clear looks, misses and false alarms | noun | `OverpassObservation` (structure) | gas well | cloud, valid looks, hidden on and off | exists, [from 69 to 89 % of the time, look by look](https://jejjohnson.github.io/plumax/ftm-clear-looks/) |
| 26.3 ★ | From a fraction to a rate: binomial to Poisson | noun | `fit_poisson_rate` (primitive) | gas well | events per day, looks per day, the limit | exists, [leaks a day need the length of a leak](https://jejjohnson.github.io/plumax/ftm-share-to-rate/) |
| 26.4 ★ | Wait time, occurrence, survival and hazard | noun | `expected_wait_time` (primitive) | gas well | next event, chance in a shift, quiet spells | exists, [the chance fades with every quiet day](https://jejjohnson.github.io/plumax/ftm-next-leak/) |
| 26.5 | False alarms that come back: a rate for each site | noun | — | gas field | impostors that stay, false alarms by site, a channel for them | exists, [sites told from fools with plumes turned inside out](https://jejjohnson.github.io/plumax/ftm-fools-back/) |

(tutorials-methane-plumax-27)=
#### 27 · Advanced persistency

**Level 2 · adjective.** Seasonal, ageing, clustered: a rate that depends on the past. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch27).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 27.1 ★ | Day and season: satellites that pass at one hour | adjective | `DiurnalSeasonalIntensity` (model) | landfill | daily and yearly cycles, aliasing | exists, [a leak is on 39 % of the time, and a 10:30 satellite says 32](https://jejjohnson.github.io/plumax/ftm-same-hour/) |
| 27.2 ★ | Leaks with memory: Weibull renewal | adjective | `WeibullRenewalIntensity` (model) | gas well | age since the last event, recharge, wear | exists, [after a leak at the tanks the next one is soon, and no geyser](https://jejjohnson.github.io/plumax/ftm-recharge/) |
| 27.3 | On and off: episodes that last hours to days | adjective | `fit_persistence` (algorithm) | gas well | hidden two-state source, duty cycle, shared episodes | exists, [twenty looks a quarter of an hour apart are worth two](https://jejjohnson.github.io/plumax/ftm-on-and-off/) |
| 27.4 | Leaks that trigger leaks: Hawkes | adjective | `pyrox_xtreme.point_processes.operators.ExponentialHawkes` (model) | gas field | clusters, branching ratio, background rate | exists, [how the wind makes an echo out of nothing](https://jejjohnson.github.io/plumax/ftm-one-sets-off/) |
| 27.5 | A rate that drifts: log-Gaussian Cox | adjective | — | gas well | random intensity, smoothness, overdispersion | exists, [an echo against a drift at the tanks, and how sure the winner is](https://jejjohnson.github.io/plumax/ftm-drifting-rate/) |
| 27.6 | The emission between overpasses: an OU process | adjective | — | landfill | mean reversion, smoothing, gaps | exists, [67 looks at one landfill, and what one look is worth](https://jejjohnson.github.io/plumax/ftm-between-passes/) |
| 27.7 ★ | Found because it leaked: discovery bias | adjective | `log_prob_given_discovery` (primitive) | gas well | conditioning on the first sighting | exists, [count only after the find, and when that isn't enough](https://jejjohnson.github.io/plumax/ftm-found-leaking/) |
| 27.8 | Many sites: share what you know, keep them apart | adverb | — | gas field | partial pooling, shrinkage, sites seen once | exists, [332 sources, a few visits each, and a promise that holds](https://jejjohnson.github.io/plumax/ftm-many-sites/) |

(tutorials-methane-plumax-28)=
#### 28 · Populations

**Level 2 · noun phrase.** A population of leaks: when, how big, and seen or not. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch28).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 28.1 ★ | When, how big, seen or not: the thinned process | noun phrase | `tmtpp_iw_model` (model) | gas field | events, marks, thinning, one likelihood | exists, [1,378 plumes, and 54 leaks an hour where the table has 31](https://jejjohnson.github.io/plumax/ftm-seen-or-not/) |
| 28.2 ★ | Heavy tails: a few leaks make most of the gas | adjective | `fit_size_distribution_iw` (algorithm) | gas field | log-normal, power law, mixtures | exists, [six laws for one table, and a laser's list that doesn't agree](https://jejjohnson.github.io/plumax/ftm-few-leaks/) |
| 28.3 ★ | The missing-mass paradox | noun | `simulate_paradox` (primitive) | gas field | selection, seen average, missing mass | exists, [one camera that gets blind in the wind, and the way back](https://jejjohnson.github.io/plumax/ftm-missing-mass/) |
| 28.4 | The next blowout: extremes | noun | — | gas field | tails beyond the data, return levels | exists, [29 t/h once in 1,000 hours, and a year that broke the forecast](https://jejjohnson.github.io/plumax/ftm-next-blowout/) |
| 28.5 | Can you trust it? Simulation-based calibration | verb | — | gas field | rank tests, prior swaps, coverage | exists, [1,000 made campaigns, seven broken machines and 13 real flights](https://jejjohnson.github.io/plumax/ftm-trust-it/) |

### Part XI · From one leak to a basin

*How much in total?*

(tutorials-methane-plumax-29)=
#### 29 · The total

**Level 2 · verb.** Add up a basin. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch29).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 29.1 ★ | Seen, missed and diffuse: one account | verb | `total_emission` (primitive) | Permian basin | three terms, no overlap, shared error | exists, [what a plane saw, what it missed and what's too small to see, for New Mexico's Permian: 151 t/h, with errors that the lines share](https://jejjohnson.github.io/plumax/ftm-seen-missed-diffuse/) |
| 29.2 ★ | Annual totals from snapshots | noun | — | Permian basin | means under heavy tails, sampling error, time | exists, [six campaigns over one square, why most small surveys come out too low, and what one snapshot says about a year](https://jejjohnson.github.io/plumax/ftm-annual-totals/) |
| 29.3 | Wide pixels: a basin from TROPOMI | noun | `load_tropomi_l2` (setup) | Permian basin | background, transport, a flux for an area | exists, [a year of TROPOMI over the Permian, fitted with winds, and tested on 1,200 basins with a known answer](https://jejjohnson.github.io/plumax/ftm-wide-pixels/) |
| 29.4 | Bottom-up and top-down don't agree | verb | — | Permian basin | inventories, reconciling two error bars | exists, [the EPA's list against a plane and a satellite, which error bar would have to be wrong, and what to report](https://jejjohnson.github.io/plumax/ftm-bottom-up-top-down/) |

(tutorials-methane-plumax-30)=
#### 30 · Across the scales

**Level 2 · verb.** Go up and down between a leak, a pixel and a basin. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch30).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 30.1 ★ | One emission field, three kinds of satellite | noun | — | Permian basin | the same field, three observation maps | new |
| 30.2 ★ | Going up: add leaks into wide pixels, lose no mass | verb | — | Permian basin | conservative coarsening, correction for misses | new |
| 30.3 ★ | Going down: share a wide pixel among its sites | verb | — | Permian basin | subtract, then share by the site map | new |
| 30.4 ★ | All at once: one joint estimate, no double counting | adverb | — | Permian basin | joint likelihood, offsets, shared pixels | new |
| 30.5 | A plume inside a grid cell: nested transport | noun | — | Permian basin | near field and far field, handing over the gas | new ⚒ |
| 30.6 | A snapshot, a day, a year: the same link in time | noun | — | gas well | episodes, overpasses, annual mass | new |
| 30.7 ★ | From surveyed basins to the world, site by site | verb | — | world | leaks per site type, counts, extrapolation | new |

### Part XII · The whole globe

*Why does methane keep rising?*

(tutorials-methane-plumax-31)=
#### 31 · The planet as a few boxes

**Level 2 · noun.** The planet, as one box or two. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch31).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 31.1 ★ | One box: sources, sinks and a nine-year lifetime | noun | — | world | budget, lifetime, steady state | exists, [a tap and a drain, a forecast from 1997, and the day that people stop](https://jejjohnson.github.io/plumax/ftm-one-box/) |
| 31.2 ★ | Two boxes: north, south, and the OH between them | noun | — | world | mixing across the equator, gradient | exists, [the time to mix, a tap for each half, and how much the OH moves](https://jejjohnson.github.io/plumax/ftm-two-boxes/) |
| 31.3 ★ | Isotopes: microbes, fossil gas or fire? | noun | — | world | isotope ratio, signatures, fractionation | exists, [light and heavy carbon since 2000, and what each doubt costs](https://jejjohnson.github.io/plumax/ftm-isotopes/) |
| 31.4 ★ | More leaks or less OH? Why the growth is ambiguous | adjective | — | world | two causes, one curve, extra tracers | exists, [two worlds with one curve, a ridge, and the gases that cut it](https://jejjohnson.github.io/plumax/ftm-leaks-or-oh/) |
| 31.5 | What a cut buys: forcing, GWP and the delay | verb | — | world | warming per tonne, time horizons, response | exists, [the price of a tonne, four futures, and when the air shows a cut](https://jejjohnson.github.io/plumax/ftm-what-a-cut-buys/) |

(tutorials-methane-plumax-32)=
#### 32 · Methane around the planet

**Level 2 · noun.** The gas, carried around a globe. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch32).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 32.1 ★ | Carry a gas on a sphere: poles, mass, real winds | verb | — | world | fluxes on a globe, consistent winds, small boxes | exists, [a year of real winds that don't add up, the push that mends them, and a puff that goes around the globe](https://jejjohnson.github.io/plumax/ftm-globe/) |
| 32.2 | Up and over: mixing, convection, stratosphere | noun | — | world | columns, storms, exchange above | exists, [storms and mixing in a column, the way over the equator, and the age of the air up high](https://jejjohnson.github.io/plumax/ftm-up-and-over/) |
| 32.3 ★ | Burn it: OH, soils and the seasons | noun | — | world | loss rates, reaction speed, seasons | exists, [a drain with a map and a calendar, and who makes the seasons at the stations](https://jejjohnson.github.io/plumax/ftm-burn/) |
| 32.4 | Emission maps: farms, fossil, waste, wetlands, fire | noun | — | world | inventories, seasons, error by sector | exists, [ten public maps and their rivals, a dye for each source, and what the stations would notice](https://jejjohnson.github.io/plumax/ftm-emission-maps/) |
| 32.5 | What the model should see: stations, satellite columns | noun | — | world | averaging kernels, stations, sampling | exists, [the averaging kernel, the days that a satellite sees, stations on mountains, and a plane from pole to pole](https://jejjohnson.github.io/plumax/ftm-what-it-sees/) |

(tutorials-methane-plumax-33)=
#### 33 · Invert the planet

**Level 2 · verb.** Invert the planet for its fluxes. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch33).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 33.1 ★ | Regions and responses: the analytical inversion | adverb | — | world | response functions, closed form, aggregation | exists, [24 sources and 12 months solved in closed form from TROPOMI and flasks, and a made-up world that shows where the ranges are too narrow](https://jejjohnson.github.io/plumax/ftm-regions/) |
| 33.2 ★ | Global 4D-Var: a flux for every cell | adverb | — | world | adjoint, window, long memory | exists ⚒, [a transport model that JAX runs backwards, footprints on the globe, and a flux for each of 79,488 boxes and months](https://jejjohnson.github.io/plumax/ftm-backwards/) |
| 33.3 ★ | The ensemble way: a localised filter (LETKF) | adverb | `filterax.LETKF` (strategy) | world | local analysis, lag, inflation | exists, [32 worlds in place of a backward model, ties that aren't there, and how far a box may look](https://jejjohnson.github.io/plumax/ftm-local-filter/) |
| 33.4 | Sources and OH together: what data can't separate | noun | — | world | null directions, extra species | exists, [less OH looks like more gas, how wide the range gets, and how well OH has to be known](https://jejjohnson.github.io/plumax/ftm-sources-and-oh/) |
| 33.5 | Bright deserts, stripes: bias that looks like gas | adjective | — | world | bias in the data, bias in the flux | exists, [10 ppb painted over the deserts and the false sources they make, an error that the inversion learns, and stripes](https://jejjohnson.github.io/plumax/ftm-bright-deserts/) |
| 33.6 | Wetlands: water, heat, and a season that peaks late | noun | — | wetland | temperature, flooding, seasonality | exists, [wet ground times warmth, a soil that runs behind, and the season of the northern wetlands seen through the air](https://jejjohnson.github.io/plumax/ftm-late-peak/) |

(tutorials-methane-plumax-34)=
#### 34 · The planet's plumes

**Level 2 · verb.** Find the planet's plumes, and count them. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch34).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 34.1 ★ | Scan the world: find every plume in TROPOMI | verb | `load_tropomi_l2` (setup) | world | tiles of a global map, a plume classifier | exists, [a small network reads a year of TROPOMI, 723,269 tiles, and tells you which leaks it can see](https://jejjohnson.github.io/plumax/ftm-scan-the-world/) |
| 34.2 ★ | Real plume or artefact? The second model | verb | — | world | coastlines, albedo, features that explain | exists, [25 clues and a forest tell plumes from tricks of the ground, tested at places it has never seen](https://jejjohnson.github.io/plumax/ftm-plume-or-artefact/) |
| 34.3 | Faint but steady: stack the days, turn with the wind | adverb | — | world | averaging, rotation, sources below the limit | exists, [turn each day with its wind and average, for leaks that no single day shows, at eight real places](https://jejjohnson.github.io/plumax/ftm-stack-the-days/) |
| 34.4 | Wide eyes call sharp eyes: tip and cue | verb | — | world | hotspots, tasking, what to look at next | exists, [let TROPOMI's list point the sharp satellites, replayed with 49,000 real looks, to find gas or to know the total](https://jejjohnson.github.io/plumax/ftm-tip-and-cue/) |
| 34.5 ★ | Global statistics: giants, small leaks, diffuse gas | noun | — | world | size distribution, shares, limits of each satellite | exists, [what giants, small leaks and diffuse sources add up to, and what the budget allows](https://jejjohnson.github.io/plumax/ftm-global-statistics/) |

### Part XIII · Put it to work

*Would you defend it?*

(tutorials-methane-plumax-35)=
#### 35 · Capstones

**Level 1 · sentence.** One scene, one facility, one basin, one planet, and a blind test. [The chapter in plumax](https://jejjohnson.github.io/plumax/tutorials/#ftm-ch35).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 35.1 | One scene, from photons to kilograms an hour | sentence | `EmitPlumes` (algorithm) | compressor station | the whole chain, with one error bar | new |
| 35.2 | One facility, one year, four satellites | sentence | — | gas well | looks, misses, on and off, an annual mass | new |
| 35.3 | One basin, 40 km wide, with its total | sentence | — | Permian basin | points, wide pixels, sites, diffuse gas | new |
| 35.4 | One planet, one year, and its budget by region | sentence | — | world | transport, inversion, regions, stations held out | new ⚒ |
| 35.5 | Leaks with a meter on them: blind test | sentence | — | controlled release | metered truth, coverage, what the chain gets wrong | new ⚒ |

(tutorials-methane-elsewhere)=
## Owned elsewhere

- **Methane as a GP application**: [pyrox GP chapter 21](#tutorials-gp-pyrox-21), whose three notebooks will live in plumax.
- **Methane as an assimilation problem**: [vardax chapter 25](#tutorials-var-vardax-25), one rate over time from several satellites.
- **From a sensor's counts to a calibrated scene**: the geotoolz series, on [the data page](#tutorials-data).
