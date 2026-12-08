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
- None of this list's IDs is a Bayesian tutorial: those are Part G of the Bayesian-NN master list, taught as pyrox Part 22 · Bayesian neural fields on [the Bayesian-NN page](#tutorials-bnn).
- The Bayesian sections of two existing pyrox notebooks go there when those are split.
- kernellib owns RFF as a feature map, so the RFF-as-encoding item is cross-listed (🔁) and goes under "Owned elsewhere".
- Master-list Part H (case studies) stays in the research notebook, except H.2 and H.8, which teach geonnax names and are scoped below.

(tutorials-nf-geonnax)=
## geonnax: neural fields (17 notebooks)

(tutorials-nf-geonnax-0)=
### Part 0 · Fields as functions (geonnax)

A network that maps coordinates to values is a continuous field, and a plain ReLU network fits its low frequencies first, which is the problem every later part solves.

**Key equations**
- MLP field: $f_\theta(\vect{x}) = \mat{W}_L \sigma(\mat{W}_{L-1} \sigma(\ldots \sigma(\mat{W}_1 \vect{x} + \vect{b}_1) \ldots) + \vect{b}_{L-1}) + \vect{b}_L$
- Spectral bias: a ReLU MLP fits the low-frequency components of the target before the high-frequency ones (Rahaman et al. 2019)
- Approximation against learnability: universal approximation does not mean a high-frequency target can be learned without an encoding

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | An MLP as a continuous function approximator, in 1-D and 2-D | A.1 | new | field as a function of coordinates; plain Equinox MLP, then geonnax fields |
| 01 | Spectral bias: why a ReLU MLP cannot fit high frequencies | A.2 | new | low frequencies first, high-frequency targets fail |

**Note on 00.** A plain Equinox MLP is not a geonnax name; the notebook uses geonnax fields for the second half.

(tutorials-nf-geonnax-1)=
### Part 1 · Encodings (geonnax)

Lifting coordinates into sines and cosines lets the same network fit high frequencies, and the bandwidth of the lift plays the role of a kernel lengthscale.

**Key equations**
- Dyadic encoding (NeRF): $\gamma(\vect{x}) = [\sin(2^k \pi \vect{x}), \cos(2^k \pi \vect{x})]_{k=0}^{L-1}$
- Gaussian Fourier features (Tancik 2020): $\gamma(\vect{x}) = [\cos(2\pi \mat{B} \vect{x}), \sin(2\pi \mat{B} \vect{x})]$, $\mat{B}_{ij} \sim \mathcal{N}(0, \sigma^2)$
- Random-feature equivalence: the inner product $\gamma(\vect{x})^\top \gamma(\vect{x}')$ approximates a stationary kernel (Rahimi and Recht)
- Circle encoding: $\gamma(\phi) = [\cos(k\phi), \sin(k\phi)]_{k=1}^{K}$ for a periodic coordinate
- Sphere encoding: a field on $S^2$ is expanded in spherical harmonics $Y_{\ell}^{m}(\theta, \phi)$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Positional and Fourier-feature encodings | A.3 | new, on `GaussianFourierEncoder` | sin and cos lift, B ~ N(0, σ²); dyadic form is `functax.fourier_features` |
| 01 | Choosing the encoding bandwidth | A.5 | new | σ against kernel lengthscale ℓ, under- and over-fitting |
| 02 | Encoding periodic and spherical inputs: the torus and the sphere | B.6 | new, on `CyclicEncoder`, `Cartesian3DEncoder`, `SphericalHarmonicEncoder` | periodic wrap-around, 3-D Cartesian points, spherical harmonics |

(tutorials-nf-geonnax-2)=
### Part 2 · The SIREN family (geonnax)

Replacing the activation by a scaled sine, with an initialisation that preserves the activation distribution, makes the network fit detail and makes its derivatives networks of the same kind.

**Key equations**
- SIREN (Sitzmann 2020): $f(\vect{x}) = \mat{W}_L \sin(\omega_0 (\mat{W}_{L-1} \sin(\ldots \omega_0 (\mat{W}_1 \vect{x} + \vect{b}_1) \ldots) + \vect{b}_{L-1})) + \vect{b}_L$
- Frequency scale: $\omega_0 \approx 30$ controls the frequency content
- Initialisation: weights drawn uniformly from $[-\sqrt{6 / n_{\mathrm{in}}} / \omega_0, \sqrt{6 / n_{\mathrm{in}}} / \omega_0]$ in hidden layers
- Derivatives of a SIREN are SIRENs, so $\nabla f$ and $\Delta f$ can be supervised directly
- Derivative loss: $\mathcal{L} = \Vert \nabla f_\theta - \vect{g} \Vert^2$ over samples of a target gradient $\vect{g}$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | SIREN: sinusoidal representation networks | B.1 | port P `siren_inr` | sine activation, ω₀; Bayesian section goes to pyrox-nn |
| 01 | SIREN initialisation and the choice of ω₀ | A.6 | new, on `siren_W_limit`, `build_siren_specs` | √(6/fan_in) bound, activation distribution preserved |
| 02 | MultiScaleSIREN: frequency-banded networks | B.2 | new | one ω₀ per band, coarse to fine |
| 03 | Derivative supervision: fitting a field through ∇f and Δf | B.3 | new, on `functax.diffops` | gradient and Laplacian targets, fit from derivatives alone |

(tutorials-nf-geonnax-3)=
### Part 3 · Multiplicative filter networks (geonnax)

A multiplicative filter network applies a Fourier or Gabor filter of the input at every layer, so it reaches high frequencies without a deep stack of nonlinearities.

**Key equations**
- Multiplicative filter network (Fathony 2021): $\vect{z}_l = (\mat{W}_l \vect{z}_{l-1} + \vect{b}_l) \odot g_l(\vect{x})$
- FourierNet filter: $g_l(\vect{x}) = \sin(\omega_l \vect{x} + \phi_l)$
- GaborNet filter: $g_l(\vect{x}) = e^{-\gamma \Vert \vect{x} - \gvect{\mu}_l \Vert^2} \sin(\omega_l (\vect{x} - \gvect{\mu}_l))$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | FourierNet and GaborNet | B.4 | new | filter on x at each layer, Fourier against Gabor |
| 01 | Encoding against SIREN against MFN on one image | H.2 | new | image fit, three families compared |

**Note on 01.** This is a comparison of the three families.

(tutorials-nf-geonnax-4)=
### Part 4 · Conditioning (geonnax)

One network can represent many signals when a condition or a latent code sets its modulation or its weights, and the code can itself be trained.

**Key equations**
- FiLM (Perez 2018): $\vect{y} = \gamma(\vect{c}) \odot \vect{h} + \beta(\vect{c})$ injects the condition $\vect{c}$ by a per-channel affine map
- Hyper-RFF: the frequencies are $\omega = h(\vect{c})$, so the condition predicts the random-feature frequencies
- Hypernetwork: weights $\theta = h_\psi(\vect{c})$ generated by a second network, then $f_\theta(\vect{x})$
- Latent-modulated field: $f_\theta(\vect{x}; \vect{z})$ with one code $\vect{z}$ shared by all points of a signal
- Auto-decoder: $\min_{\theta, \{\vect{z}_i\}} \sum_i \sum_j \Vert f_\theta(\vect{x}_{ij}; \vect{z}_i) - y_{ij} \Vert^2 + \lambda \Vert \vect{z}_i \Vert^2$, one trainable code per signal

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Conditional fields: FiLM and Hyper-RFF | D.1 | port P `conditioning` | per-channel scale and shift, condition predicts frequencies; Bayesian conditioning goes to pyrox-nn |
| 01 | Hypernetworks for implicit representations | D.2 | new, on `HyperSIREN`, `GeneratedSiren` | a network that outputs the weights of a SIREN |
| 02 | Latent-modulated fields and auto-decoder training | D.6, D.7 | new, on `ConditionedINR` | one code per signal, trained with the weights; unverified |

**Note on 02.** The `pyrox_nn.HyperFourierFeatures` class serves the Hyper-RFF half of 00.
The auto-decoder loop, with one trainable code per signal, is not a named feature: unverified.

(tutorials-nf-geonnax-5)=
### Part 5 · Factorised fields (geonnax)

A field on a grid of coordinates can be written as a sum of products of one-dimensional functions, which cuts the cost from the product of the axis sizes to their sum.

**Key equations**
- Separable field: $f(x, y, t) = \sum_{r=1}^{R} a_r(x) b_r(y) c_r(t)$, the CP form
- Tucker form: $f(x, y, t) = \sum_{p, q, s} G_{pqs} a_p(x) b_q(y) c_s(t)$ with a core tensor $G$
- Tensor-train form: a chain of small core tensors, one per axis

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Separable fields and tensor factorisations | E.6 | new, on `SeparableINR`, `CPTensor`, `TuckerTensor`, `TTTensor` | CP, Tucker and tensor-train forms; unverified for encodings |

**Note on 00.** The three tensor classes appear in the operator-layer docs as factorised weights, so their use for encodings is unverified.

(tutorials-nf-geonnax-6)=
### Part 6 · Space, time and vector fields (geonnax)

Time is one more input coordinate, and a vector field with a built-in constraint is the derivative of a scalar or vector potential.

**Key equations**
- Spatiotemporal field: $u = f_\theta(x, y, t)$ with time as a coordinate
- Divergence-free field in 2-D from a stream function: $\vect{u} = (\frac{\partial \psi}{\partial y}, -\frac{\partial \psi}{\partial x})$, so $\nabla \cdot \vect{u} = 0$
- Curl-free field from a potential: $\vect{u} = \nabla \phi$, so $\nabla \times \vect{u} = 0$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Spatiotemporal fields in (x, y, t) | H.8 | new, on `NeuralFieldMLP`, `SIREN` | time as a coordinate, space-time frequencies |
| 01 | Divergence-free and curl-free vector-field networks | G.5 | new, on `functax.diffops` | network outputs a potential, derivative gives the field; unverified |

**Note on 01.** There is no dedicated geonnax name for a network that outputs a potential: unverified.

**Links out (geonnax)**
- kernellib Part 3.00 Random Fourier and orthogonal random features, for why a Gaussian Fourier feature map is a stationary kernel.
- kernellib Part 1.00 Bochner's theorem and spectral densities, for the bandwidth–lengthscale link used in Part 1.01.
- kernellib Part 0.04 Lengthscale heuristics, for choosing the encoding bandwidth from data.
- kernellib Part 1.03 Kernels on the sphere (spherical harmonics, Slepian features), for the sphere encoders of Part 1.02.
- kernellib Part 9.01 Curl-free, divergence-free and Helmholtz kernels, for the Gaussian-process view of Part 6.01.
- pyrox Part 8.00 Random-feature GPs, for RFF as a model rather than an encoding.
- gauss_flows `07_conditional/00_three_ways_to_condition`, which teaches the conditioners (`AffineModulation`, `HyperLinear`) that `ConditionedINR` takes.
- pipekit-train (no numbered series yet), for the training loop every fitting notebook uses.
- vardax Part 17, for fitting a field to observations with a physics penalty instead of a plain loss.

(tutorials-nf-vardax)=
## vardax: physics-informed fields (3 notebooks)

The rest of vardax's series is on the variational page; these three form its Part 17.

(tutorials-nf-vardax-17)=
### Part 17 · Physics penalties on a continuous field (vardax)

A continuous field can be fitted to a physical law by penalising the law's residual at collocation points, so the equations, the conservation laws and the boundary data all enter as soft terms of one loss.

**Key equations**
- PDE residual: $r_\theta(\vect{x}, t) = \mathcal{N}[u_\theta](\vect{x}, t)$ for a differential operator $\mathcal{N}$
- Collocation loss: $\mathcal{L}_{\mathrm{PDE}} = \frac{1}{N} \sum_{i=1}^{N} r_\theta(\vect{x}_i, t_i)^2$ over sampled points
- Conservation penalty: $\mathcal{L}_{\mathrm{cons}} = (\frac{\mathrm{d}}{\mathrm{d}t} \int_\Omega \rho_\theta \mathrm{d}V)^2$ for a conserved density $\rho$
- Boundary and initial penalties: $\mathcal{L}_{\mathrm{BC}} = \frac{1}{N_b} \sum_i (\mathcal{B}[u_\theta](\vect{x}_i) - g_i)^2$ and $\mathcal{L}_{\mathrm{IC}} = \frac{1}{N_0} \sum_i (u_\theta(\vect{x}_i, 0) - u_{0,i})^2$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 17.00 | PDE residuals at collocation points | G.1 | new, on `ResidualPenalty`, `SpaceTimeFieldVar` | residual loss; builds on `22_neural_field_4dvar`; unverified for Burgers, heat, shallow water |
| 17.01 | Conservation laws as soft penalties | G.6 | new, as `ResidualPenalty` with a conservation residual | mass, momentum, energy as residuals |
| 17.02 | Boundary and initial conditions as penalties | G.9 | new, as residuals at boundary and initial collocation points | boundary and initial samplers; unverified |

**Note on 17.00.** Its existing residual is quasi-geostrophic; Burgers, heat and shallow water are not in the docs: unverified.

**Note on 17.02.** It is unverified that `ResidualPenalty` samplers cover boundary and initial points.

**Links out (vardax)**
- geonnax Part 2.00 SIREN and Part 2.03 Derivative supervision, for the network and for the derivatives the residuals use.
- geonnax Part 0.01 Spectral bias, which the neural-field cost relies on in place of a background covariance.
- geonnax Part 6.00 Spatiotemporal fields in (x, y, t).

(tutorials-nf-integrix)=
## integrix: continuous-depth models (2 notebooks)

The rest of integrix's series (Part 0, scans and checkpoints) is on the variational page; these two form its Part 1.

(tutorials-nf-integrix-1)=
### Part 1 · Neural differential equations (integrix)

A network can be the vector field of a differential equation, trained through the solver by the adjoint method, and a control path in place of the state turns it into a model of irregular series.

**Key equations**
- Neural ODE (Chen 2018): $\frac{\mathrm{d}\vect{h}}{\mathrm{d}t} = f_\theta(\vect{h}, t)$
- Adjoint method: the backward solve gives gradients with $O(1)$ memory in the number of solver steps
- Augmented neural ODE: the state is extended to $[\vect{h}, \vect{a}]$ with $\vect{a}(0) = \vect{0}$, so the flow need not be a homeomorphism of the data space
- Neural CDE: $d\vect{z}_t = f_\theta(\vect{z}_t)  dX_t$, driven by an interpolated path $X$ through the observations

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 1.00 | Neural ODEs: the adjoint method and augmentation | F.1, F.2 | new, on `to_diffrax_adjoint`, `DiffraxForwardModel` | vector field is a network, adjoint backprop, augmented state |
| 1.01 | Neural CDEs on irregular series | F.3 | new, on `SampledPath` | controlled path through irregular samples; no CDE class, unverified |

**Note on 1.00.** No neural-ODE class exists in the stack; the vector field is a plain Equinox network.
Related notebooks exist: gauss_flows `06_continuous_time/*`, `09_latent_ode_spirals`, and pyrox-xtreme `evt_nonstat_neural_ode`.

**Note on 1.01.** The docstring of `SampledPath` cites Morrill et al., neural controlled differential equations; no CDE model class exists: unverified.

**Links out (integrix)**
- geonnax Part 0.00 An MLP as a continuous function approximator, for the network that is the vector field.
- gauss_flows `06_continuous_time` (FFJORD, Hutchinson trace), for the continuous-depth flow built on the same adjoint.
- pipekit-train (no numbered series yet), for the training loop.

(tutorials-nf-elsewhere)=
## Owned elsewhere

- **RFF as a positional encoding** [A.4] 🔁: pyrox Part 8.00 Random-feature GPs [GP 7.7, 7.8, 7.17] (exists P `random_fourier_features`, P `rff_as_neural_networks`), kernellib Part 3.00 Random Fourier and orthogonal random features [GP 7.11], and the Bayesian-NN master list [BNN A.8], on [the Bayesian-NN page](#tutorials-bnn). The neural-field reading of the same map is a link from geonnax Part 1.00, not a second tutorial.
- **Slepian positional encodings** [E.1] 🔁: pyrox Part 8.03 Spherical-harmonic and Slepian inducing features [GP 7.18, 7.19] and kernellib Part 1.03 Kernels on the sphere [GP 7.19–7.21]. geonnax's `SlepianEncoder` and `HybridSphericalSlepianEncoder` are linked from geonnax Part 1.02.
- **Spherical-harmonic INRs on S²** [E.2] 🔁: kernellib Part 1.03 [GP 7.19–7.21] and pyrox Part 8.03 [GP 7.18]. The master list cites GP 7.21 here and GP 7.18 in its summary table; both are covered by those two parts.
- **Neural SDE** [F.4] 🔁: not placed on [the Gaussianization page](#tutorials-gauss) either, and listed as missing there (`gauss_flows` has continuous-time flows but no SDE class was found).
- **Research notebook** (case studies, Part H): H.1 SIREN on real images and signed-distance fields (the port of P `siren_inr` is geonnax Part 2.00; the extension stays), H.3 audio fitting, H.6 climate and SST reconstruction with INRs, H.7 spherical INRs for global atmospheric variables.
- **pyrox-nn** has no tutorial from this list. Bayesian SIREN, Bayesian conditioning and the Bayesian Neural Field are Part G of the Bayesian-NN master list, taught as pyrox Part 22 · Bayesian neural fields on [the Bayesian-NN page](#tutorials-bnn).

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
