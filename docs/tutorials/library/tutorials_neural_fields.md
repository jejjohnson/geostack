---
title: "Neural fields: the tutorial map"
subtitle: "GeoStack · library tutorials · 8 December 2026"
short_title: "Neural fields"
description: "The neural-field master list placed in the libraries that teach it: 22 notebooks across geonnax, vardax and integrix, with what is owned elsewhere and what is missing."
label: "tutorials-nf"
date: "2026-12-08"
keywords: ["tutorials", "neural fields", "geonnax", "vardax", "integrix"]
---

+++ {"part": "abstract"}

This page maps the neural-field master list onto the libraries that will teach it.
geonnax owns 17 notebooks (the network cores, encoders and conditioning), vardax owns 3 (physics penalties on a continuous field) and integrix owns 2 (neural differential equations).
Six items are owned elsewhere (pyrox, kernellib, the Gaussianization list and the research notebook), and thirteen groups of items are missing from the stack.

+++

The master list is `research_notebook/projects/neural_fields/TUTORIAL_MASTER_LIST.md`, with IDs in brackets.
Owners were checked against the capability indexes and each repo's `origin/main` on 8 December 2026.

Status marks (port, new, exists, missing) and the source codes (R research notebook, P pyrox docs, G gauss_flows docs) are defined on [the map](#library-tutorials).
IDs quoted from another list carry that list's prefix, such as `[GP 7.7]` and `[BNN A.8]`.

Ownership notes.

- geonnax owns the network cores and coordinate encoders (`SIREN`, `MultiScaleSIREN`, `FourierNet`, `GaborNet`, `GaussianFourierEncoder`, `CyclicEncoder`, `SphericalHarmonicEncoder`, `ConditionedINR`, `HyperSIREN`, `SeparableINR`).
- `pyrox_nn` re-exports several of these (`SIREN`, MFN, encoders), so the pyrox notebooks that import them are ports into geonnax.
- pyrox-nn owns the Bayesian variants (`BayesianSIREN`, `BayesianFourierNet`, `BayesianNeuralField`, `BayesianSlepianEncoder`).
- None of this list's IDs is a Bayesian tutorial: those are Part G of the Bayesian-NN master list, taught as pyrox Part 19 · Bayesian neural fields on [the Bayesian-NN page](#tutorials-bnn).
- The Bayesian sections of two existing pyrox notebooks go there when those are split.
- kernellib owns RFF as a feature map, so the RFF-as-encoding item is cross-listed (🔁) and goes under "Owned elsewhere".
- Master-list Part H (case studies) stays in the research notebook, except H.2 and H.8, which teach geonnax names and are scoped below.

(tutorials-nf-geonnax)=
## geonnax: neural fields (17 notebooks)

**Part 0 · Fields as functions**
- 00 An MLP as a continuous function approximator, in 1-D and 2-D [A.1] new (a plain Equinox MLP is not a geonnax name; the notebook uses geonnax fields for the second half)
- 01 Spectral bias: why a ReLU MLP cannot fit high frequencies [A.2] new

**Part 1 · Encodings**
- 00 Positional and Fourier-feature encodings [A.3] new, on `GaussianFourierEncoder` (the dyadic NeRF form is `functax.fourier_features`)
- 01 Choosing the encoding bandwidth [A.5] new
- 02 Encoding periodic and spherical inputs: the torus and the sphere [B.6] new, on `CyclicEncoder`, `Cartesian3DEncoder`, `SphericalHarmonicEncoder`

**Part 2 · The SIREN family**
- 00 SIREN: sinusoidal representation networks [B.1] port P `siren_inr` (its Bayesian section goes to pyrox-nn)
- 01 SIREN initialisation and the choice of ω₀ [A.6] new, on `siren_W_limit`, `build_siren_specs`
- 02 MultiScaleSIREN: frequency-banded networks [B.2] new
- 03 Derivative supervision: fitting a field through ∇f and Δf [B.3] new, on `functax.diffops`

**Part 3 · Multiplicative filter networks**
- 00 FourierNet and GaborNet [B.4] new
- 01 Encoding against SIREN against MFN on one image [H.2] new (a comparison of the three families)

**Part 4 · Conditioning**
- 00 Conditional fields: FiLM and Hyper-RFF [D.1] port P `conditioning` (the Hyper-RFF half uses `pyrox_nn.HyperFourierFeatures`; the Bayesian-conditioning section goes to pyrox-nn)
- 01 Hypernetworks for implicit representations [D.2] new, on `HyperSIREN`, `GeneratedSiren`
- 02 Latent-modulated fields and auto-decoder training [D.6, D.7] new, on `ConditionedINR` (the auto-decoder loop, with one trainable code per signal, is not a named feature: unverified)

**Part 5 · Factorised fields**
- 00 Separable fields and tensor factorisations [E.6] new, on `SeparableINR`, `CPTensor`, `TuckerTensor`, `TTTensor` (the three tensor classes appear in the operator-layer docs as factorised weights, so their use for encodings is unverified)

**Part 6 · Space, time and vector fields**
- 00 Spatiotemporal fields in (x, y, t) [H.8] new, on `NeuralFieldMLP`, `SIREN`
- 01 Divergence-free and curl-free vector-field networks [G.5] new, on `functax.diffops` and a network that outputs a potential (no dedicated geonnax name: unverified)

**Links out (geonnax)**
- kernellib Part 2.00 Random Fourier and orthogonal random features, for why a Gaussian Fourier feature map is a stationary kernel.
- kernellib Part 3.00 Bochner's theorem and spectral densities, for the bandwidth–lengthscale link used in Part 1.01.
- kernellib Part 0.04 Lengthscale heuristics, for choosing the encoding bandwidth from data.
- kernellib Part 3.03 Kernels on the sphere (spherical harmonics, Slepian features), for the sphere encoders of Part 1.02.
- kernellib Part 9.01 Curl-free, divergence-free and Helmholtz kernels, for the Gaussian-process view of Part 6.01.
- pyrox Part 4.01 Random-feature GPs, for RFF as a model rather than an encoding.
- gauss_flows `07_conditional/00_three_ways_to_condition`, which teaches the conditioners (`AffineModulation`, `HyperLinear`) that `ConditionedINR` takes.
- pipekit-train (no numbered series yet), for the training loop every fitting notebook uses.
- vardax Part 17, for fitting a field to observations with a physics penalty instead of a plain loss.

(tutorials-nf-vardax)=
## vardax: physics-informed fields (3 notebooks)

The rest of vardax's series is on the variational page; these three form its Part 17.

**Part 17 · Physics penalties on a continuous field**
- 17.00 PDE residuals at collocation points [G.1] new, on `ResidualPenalty`, `SpaceTimeFieldVar`; builds on the existing chapter `22_neural_field_4dvar` (its residual is quasi-geostrophic; Burgers, heat and shallow water are not in the docs: unverified)
- 17.01 Conservation laws as soft penalties [G.6] new, as `ResidualPenalty` with a conservation residual
- 17.02 Boundary and initial conditions as penalties [G.9] new, as residuals at boundary and initial collocation points (unverified that `ResidualPenalty` samplers cover them)

**Links out (vardax)**
- geonnax Part 2.00 SIREN and Part 2.03 Derivative supervision, for the network and for the derivatives the residuals use.
- geonnax Part 0.01 Spectral bias, which the neural-field cost relies on in place of a background covariance.
- geonnax Part 6.00 Spatiotemporal fields in (x, y, t).

(tutorials-nf-integrix)=
## integrix: continuous-depth models (2 notebooks)

The rest of integrix's series (Part 0, scans and checkpoints) is on the variational page; these two form its Part 1.

**Part 1 · Neural differential equations**
- 1.00 Neural ODEs: the adjoint method and augmentation [F.1, F.2] new, on `to_diffrax_adjoint`, `DiffraxForwardModel` (no neural-ODE class exists in the stack; the vector field is a plain Equinox network. Related notebooks exist: gauss_flows `06_continuous_time/*`, `09_latent_ode_spirals`, and pyrox-xtreme `evt_nonstat_neural_ode`)
- 1.01 Neural CDEs on irregular series [F.3] new, on `SampledPath` (its docstring cites Morrill et al., neural controlled differential equations; no CDE model class: unverified)

**Links out (integrix)**
- geonnax Part 0.00 An MLP as a continuous function approximator, for the network that is the vector field.
- gauss_flows `06_continuous_time` (FFJORD, Hutchinson trace), for the continuous-depth flow built on the same adjoint.
- pipekit-train (no numbered series yet), for the training loop.

(tutorials-nf-elsewhere)=
## Owned elsewhere

- **RFF as a positional encoding** [A.4] 🔁: pyrox Part 4.01 Random-feature GPs [GP 7.7, 7.8, 7.17] (exists P `random_fourier_features`, P `rff_as_neural_networks`), kernellib Part 2.00 Random Fourier and orthogonal random features [GP 7.11], and the Bayesian-NN master list [BNN A.8], on [the Bayesian-NN page](#tutorials-bnn). The neural-field reading of the same map is a link from geonnax Part 1.00, not a second tutorial.
- **Slepian positional encodings** [E.1] 🔁: pyrox Part 4.04 Spherical-harmonic and Slepian inducing features [GP 7.18, 7.19] and kernellib Part 3.03 Kernels on the sphere [GP 7.19–7.21]. geonnax's `SlepianEncoder` and `HybridSphericalSlepianEncoder` are linked from geonnax Part 1.02.
- **Spherical-harmonic INRs on S²** [E.2] 🔁: kernellib Part 3.03 [GP 7.19–7.21] and pyrox Part 4.04 [GP 7.18]. The master list cites GP 7.21 here and GP 7.18 in its summary table; both are covered by those two parts.
- **Neural SDE** [F.4] 🔁: not placed on [the Gaussianization page](#tutorials-gauss) either, and listed as missing there (`gauss_flows` has continuous-time flows but no SDE class was found).
- **Research notebook** (case studies, Part H): H.1 SIREN on real images and signed-distance fields (the port of P `siren_inr` is geonnax Part 2.00; the extension stays), H.3 audio fitting, H.6 climate and SST reconstruction with INRs, H.7 spherical INRs for global atmospheric variables.
- **pyrox-nn** has no tutorial from this list. Bayesian SIREN, Bayesian conditioning and the Bayesian Neural Field are Part G of the Bayesian-NN master list, taught as pyrox Part 19 · Bayesian neural fields on [the Bayesian-NN page](#tutorials-bnn).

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
