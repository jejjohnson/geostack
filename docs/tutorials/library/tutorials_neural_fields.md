---
title: "Fields, bases and operators: the tutorial map"
subtitle: "GeoStack · library tutorials · 8 December 2026"
short_title: "Fields and operators"
description: "The neural-field master list rebuilt around one expansion of a field, from fixed bases to learned ones and to operators: 44 notebooks across functax, geonnax, vardax and integrix, with what is owned elsewhere and what is missing."
label: "tutorials-nf"
date: "2026-12-08"
keywords: ["tutorials", "fields", "basis functions", "functa", "neural fields", "neural operators", "functax", "geonnax", "vardax", "integrix"]
---

+++ {"part": "abstract"}

A geophysical field is a function of coordinates, and almost everything done with it reads one expansion, a sum of coefficients times basis functions.
This page follows that expansion from fixed bases to learned ones and on to operators, and places each step in the library that owns it.
functax owns 13 notebooks (a field as a function, fixed bases and parametrised bases), geonnax owns 26 in two tracks and their hybrids (coordinate networks, neural operators, and functa where they meet), vardax owns 3 (physics penalties on a continuous field) and integrix owns 2 (neural differential equations).
The neural-field master list covers the networks; the functax parts and the operator part are new, so their rows have no master-list ID.
Six items are owned elsewhere and fourteen groups of items are missing from the stack.

+++

The master list is `research_notebook/projects/neural_fields/TUTORIAL_MASTER_LIST.md`, with IDs in brackets.
Owners were checked against the capability indexes and each repo's `origin/main` on 8 December 2026.

Status marks (port, new, exists, missing) are defined on [the map](#library-tutorials).
The source codes are R for the research notebook, P for the pyrox docs, G for the gauss_flows docs, F for the functax guides and N for the geonnax docs.
IDs quoted from another list carry that list's prefix, such as `[GP 7.7]` and `[BNN A.8]`.

Ownership notes.

- functax owns the field as a function and its five operations (interpolate, differentiate, integrate, project, transform), the coordinates and grids, and every fixed and parametrised basis (`functax.basis`). Its README names it after functa and says it takes the first half of that idea.
- geonnax owns the other half, in two tracks: the coordinate networks and encoders (`SIREN`, `MultiScaleSIREN`, `FourierNet`, `GaborNet`, `GaussianFourierEncoder`, `CyclicEncoder`, `SphericalHarmonicEncoder`, `ConditionedINR`, `HyperSIREN`, `SeparableINR`) and the neural operators (`FNO`, `SFNO`, `WNO`, `CNO`, `LNO`, `GeoFNO`, `ManifoldNO`). Both families take their bases from functax.
- `pyrox_nn` re-exports several geonnax cores (`SIREN`, MFN, encoders), so the pyrox notebooks that import them are ports into geonnax.
- pyrox-nn owns the Bayesian variants (`BayesianSIREN`, `BayesianFourierNet`, `BayesianNeuralField`, `BayesianSlepianEncoder`). None of this list's IDs is a Bayesian tutorial: those are Part G of the Bayesian-NN master list, taught as pyrox Part 23 · Bayesian neural fields on [the Bayesian-NN page](#tutorials-bnn).
- kernellib and pyrox own the kernel and GP reading of a parametrised basis, so random features as a kernel are links out from functax Part 2, not tutorials here.
- Master-list Part H (case studies) stays in the research notebook, except H.2 and H.8, which teach geonnax names and are scoped below.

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
| A field is a function | the coordinates and what is sampled | grids, point sets, the sphere; scalar and vector fields | functax Part 0 |
| Fixed basis | φ fixed, fit z | Fourier, Legendre, spherical harmonics, Slepian, wavelets, EOFs | functax Part 1 |
| Parametrised basis | φ has parameters θ | random Fourier features, RBF and Gabor atoms | functax Part 2 |
| Composed basis | φ built by composing layers, evaluated at a point | MLP, encodings, SIREN, multiplicative filter networks, conditioning | geonnax Parts 0–6 (coordinate track) |
| Operators | a map from one field's coefficients to another's | spectral derivative, FNO, SFNO, wavelet and local operators | geonnax Parts 7–8 (operator track) |
| Functa and hybrids | one z per field, and the two tracks combined | codes per field, operators queried anywhere, GeoFNO | geonnax Part 9 (hybrids) |

After functax, geonnax splits into two tracks that answer different questions, and most methods in practice combine them.

| | Coordinate-based | Operator-based |
| --- | --- | --- |
| Input and output | one point s in, the value x(s) out | a whole field in, a whole field out |
| What is fitted | one field, or one code per field | a map learnt across many fields |
| Discretisation | none: query anywhere | the grid or basis the operator is written in |
| Derivatives | autodiff at a point | multipliers in a basis, or stencils |
| Typical geoscience job | reconstruction from sparse observations | emulation, downscaling, forecasting |

The coordinate track (geonnax Parts 0 to 6) builds the basis by composition and evaluates it at a point.
The operator track (geonnax Parts 7 and 8) acts on a whole field through its coefficients or its grid.
The hybrid part (geonnax Part 9) is where they meet, and the expansion shows why that is easy: a code per field can be the input of an operator, and an operator's output coefficients can be evaluated at any coordinate.

**The machinery, read off the expansion.** A network's last layer is linear in its weights, so its hidden layers are a basis built by composition, and that basis starts smooth: this is spectral bias. An encoding puts a fixed basis from functax in front of the network to give the high frequencies back. A SIREN composes sines, and a multiplicative filter network multiplies Fourier or Gabor atoms, so both are bases that make their own high frequencies.

**Operators.** An operator maps a field to a field, and in a basis it acts on coefficients. A convolution is diagonal in Fourier and a rotation-invariant operator on the sphere is diagonal by harmonic degree, so differentiation and smoothing are multipliers there. A Fourier neural operator learns that multiplier and puts a pointwise nonlinearity between layers; geonnax's `BasisSpectralConv` does the same in any functax basis, which is the same choice of form as the GP page's [spectral form](#tutorials-gp-four-forms).

**Functa, the seam between the tracks.** Dupont et al. (2022) store each datum as the parameters of a field and call the data functa. The coefficient vector of a fixed basis already does this: the spherical-harmonic coefficients of a field are a compact, comparable representation of it. A latent-modulated network learns that code instead of fixing it, and once every field is a code, an operator or a network can act on the codes.

(tutorials-nf-functax)=
## functax: a field is a function (13 notebooks)

(tutorials-nf-functax-0)=
### Part 0 · A field is a function (functax)

A field arrives as samples (pixels, grid nodes, stations), yet everything done with it treats it as a function, so the part separates the samples from the function, sets up coordinates for scalar and vector fields, and walks through the operations on a field.

**Key equations**
- Scalar and vector fields: $x: \Omega \to \mathbb{R}$ and $\vect{u}: \Omega \to \mathbb{R}^{D_u}$, with $\Omega$ a region of the plane, the sphere, or either times an interval of time
- Coordinates on the sphere: $\vect{s} = (\cos\varphi \cos\lambda, \cos\varphi \sin\lambda, \sin\varphi)$ for longitude $\lambda$ and latitude $\varphi$
- Read-out and its adjoint: $\vect{y} = \mat{H} \vect{x}$ from the samples $\vect{x}$ to the targets, and $\mat{H}^\top \vect{r}$ from residuals back
- Integral as quadrature: $\int_\Omega x(\vect{s}) \mathrm{d}\vect{s} \approx \sum_n w_n x(\vect{s}_n)$
- Derivatives: $\nabla x$, $\nabla \cdot \vect{u}$, $\nabla^2 x$, and $\nabla_S x$, $\Delta_S x$ on the sphere

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Samples and the function behind them | — | exists F `quickstart`, on `AffineGrid`, `Points`, `fibonacci_sphere`, `lonlat_to_unit` | gridded against scattered samples, the plane and the sphere |
| 01 | Scalar and vector fields: coordinates, local frames and the tangent plane | — | new, on `enu_basis`, `local_tangent_plane`, `tangent_to_cartesian` | x(s) against u(s), east-north-up frames, tangent vectors |
| 02 | Reading a field anywhere: interpolation plans and their adjoints | — | exists F `interpolation` | Plan, H and Hᵀ, schemes from nearest to kriging |
| 03 | Differentiating and integrating a field | — | exists F `quadrature`, on `functax.diffops` | gradient, divergence, Laplace–Beltrami, quadrature rules as data |
| 04 | Moving a field between grids | — | exists F `gridding`, `regridding` | gridding scattered data, conservative and interpolating transfer |

(tutorials-nf-functax-1)=
### Part 1 · Fixed bases: fit the coefficients (functax)

With the basis fixed, the field is linear in its coefficients, so fitting is least squares or a projection, and the coefficients are already a compact representation of the field.

**Key equations**
- Expansion on points: $\vect{x} = \gmat{\Phi} \vect{z}$ with $[\gmat{\Phi}]_{nd} = \phi_d(\vect{s}_n)$
- Ridge fit: $\hat{\vect{z}} = (\gmat{\Phi}^\top \gmat{\Phi} + \alpha \mat{I})^{-1} \gmat{\Phi}^\top \vect{y}$
- Galerkin projection with quadrature weights, for an orthonormal basis: $\hat{z}_d = \sum_n w_n \phi_d(\vect{s}_n) x(\vect{s}_n)$
- Spherical harmonics: $x(\lambda, \varphi) = \sum_{\ell=0}^{L} \sum_{m=-\ell}^{\ell} z_{\ell m} Y_\ell^m(\lambda, \varphi)$
- EOFs, a basis learnt from data: the leading left singular vectors $\mat{U}$ of the anomaly matrix $\mat{X} = \mat{U} \mat{S} \mat{V}^\top$
- A vector field from potentials: $\vect{u} = \nabla \chi + \nabla^\perp \psi$, curl-free plus divergence-free, with $\chi$ and $\psi$ in a scalar basis

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Fixed feature maps: polynomial, Fourier, wavelet and Gaussian-bump bases | BNN A.6 | new, on `functax.basis` | a fixed feature map makes regression linear; Legendre, Fourier, wavelet and bump families |
| 01 | Least squares, Galerkin projection and how many basis functions | — | new, on `least_squares`, `galerkin`, `Variational` | ridge, quadrature-weighted projection, ringing, the number of modes |
| 02 | Fields on the sphere: spherical harmonics, needlets and Slepian functions | — | new, on `real_spherical_harmonics`, `needlet_basis`, `SlepianCapBasis` | global against local bases, concentration in a region |
| 03 | Bases from data and from the domain: EOFs and Laplacian eigenpairs | — | new, on `eof_basis`, `graph_laplacian_eigpairs`, `cotangent_laplacian_eigpairs`, `fill_gaps` | a data-driven basis, eigenfunctions of a graph or a mesh, gap filling |
| 04 | Vector fields in a basis: divergence-free and curl-free atoms | — | new, on `divfree_basis`, `curlfree_basis`, `vector_spherical_harmonics` | the Helmholtz split, a constraint built into the basis |
| 05 | The coefficients as the field: transforms and truncation | — | new, on `SphericalHarmonicTransform`, `ChebyshevTransform1D`, `nonuniform_rfft` | analysis and synthesis, truncation as compression, the classical functa |

**Note on 00.** This is the Bayesian-NN list's A.6, moved here from that page; the bases are `rff_forward`, `fourier_features`, `gaussian_window_features`, Legendre, Gabor, wavelet and RBF bases, and a Vandermonde polynomial basis is unverified.

(tutorials-nf-functax-2)=
### Part 2 · Parametrised bases (functax)

Giving the basis functions parameters (frequencies, centres, widths) turns them into features, and when the parameters are drawn at random the inner product of the features is a kernel, which is where kernellib and pyrox take over.

**Key equations**
- Parametrised expansion: $x(\vect{s}) \approx \sum_d z_d \phi(\vect{s}; \gvect{\theta}_d)$
- Random Fourier features: $\phi_d(\vect{s}) = \sqrt{2/D_z} \cos(\gvect{\omega}_d^\top \vect{s} + b_d)$ with $\gvect{\omega}_d \sim S(\gvect{\omega})$, so $\gvect{\phi}(\vect{s})^\top \gvect{\phi}(\vect{s}') \approx k(\vect{s} - \vect{s}')$
- Seasonal features: $[\cos(2\pi k t / T), \sin(2\pi k t / T)]_{k=1}^{K}$ for a period $T$
- RBF and Gabor atoms: $\phi(\vect{s}; \gvect{\mu}, \ell) = \exp(-\Vert \vect{s} - \gvect{\mu} \Vert^2 / 2\ell^2)$, times $\cos(\gvect{\omega}^\top (\vect{s} - \gvect{\mu}))$ for a Gabor atom

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Random Fourier and seasonal features | — | new, on `rff_forward`, `fourier_features`, `seasonal_features` | frequencies drawn from a spectral density, harmonics of a period |
| 01 | Local atoms with parameters: RBF, Wendland and Gabor | — | new, on `rbf_basis`, `wendland_c2`, `gabor_frame` | centres and widths, compact support, atoms local in space and frequency |

**Links out (functax)**
- kernellib Part 1.00 Bochner's theorem and spectral densities, and Part 3.00 Random Fourier and orthogonal random features, for random features as a kernel.
- pyrox Part 9.00 Random-feature GPs, for random features as a model with a prior on the coefficients.
- gaussx Part 7.00 Bayesian linear regression as a linear-Gaussian update, for fitting the coefficients of Part 1 with uncertainty.
- geonnax Part 0, where the basis is built by composition instead.

(tutorials-nf-geonnax)=
## geonnax: coordinate networks, neural operators and hybrids (26 notebooks)

(tutorials-nf-geonnax-0)=
### Part 0 · Composed bases: a network as a basis (geonnax, coordinate track)

A network's last layer is linear in its weights, so its hidden layers are a basis built by composition; that basis starts smooth, which is spectral bias, and Parts 1 to 4 give it back its high frequencies. This part opens the coordinate track: one point in, one value out.

**Key equations**
- Network as a basis: $f_\theta(\vect{s}) = \sum_d z_d \phi_d(\vect{s}; \theta)$, with $\gvect{\phi}(\vect{s}; \theta) = \sigma(\mat{W}_{L-1} \sigma(\ldots \sigma(\mat{W}_1 \vect{s} + \vect{b}_1) \ldots) + \vect{b}_{L-1})$ and $\vect{z}$ the last layer
- Spectral bias: a ReLU MLP fits the low-frequency components of the target before the high-frequency ones (Rahaman et al. 2019)
- Approximation against learnability: universal approximation does not mean a high-frequency target can be learned without an encoding

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | An MLP as a basis that learns its functions | A.1 | new, on `NeuralFieldMLP` | last layer linear, hidden layers as basis functions; a fixed basis from functax Part 1 against a learned one |
| 01 | Spectral bias: why a ReLU MLP cannot fit high frequencies | A.2 | new | low frequencies first, high-frequency targets fail |

**Note on 00.** A plain Equinox MLP is not a geonnax name; the notebook compares it with functax's fixed basis on the same field, then uses geonnax fields. The bridge from a wide network to a kernel (the neural tangent kernel, A.7) is missing and named as a gap.

(tutorials-nf-geonnax-1)=
### Part 1 · Encodings: a fixed basis in front (geonnax, coordinate track)

An encoding puts a fixed or random basis from functax Parts 1 and 2 in front of the network, so the composed basis starts with the high frequencies it lacks, and the bandwidth of the lift plays the role of a kernel lengthscale.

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
### Part 2 · The SIREN family (geonnax, coordinate track)

A SIREN composes sines, so the basis it builds has high frequencies from the start; with an initialisation that preserves the activation distribution it fits detail, and its derivatives are networks of the same kind.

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
### Part 3 · Multiplicative filter networks (geonnax, coordinate track)

A multiplicative filter network multiplies a Fourier or Gabor atom of the input into every layer, so its basis is a product of functax-style atoms and reaches high frequencies without a deep stack of nonlinearities.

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
### Part 4 · Factorised fields (geonnax, coordinate track)

A field on a grid of coordinates can be written as a sum of products of one-dimensional functions, one basis per axis, which cuts the cost from the product of the axis sizes to their sum.

**Key equations**
- Separable field: $f(x, y, t) = \sum_{r=1}^{R} a_r(x) b_r(y) c_r(t)$, the CP form
- Tucker form: $f(x, y, t) = \sum_{p, q, s} G_{pqs} a_p(x) b_q(y) c_s(t)$ with a core tensor $G$
- Tensor-train form: a chain of small core tensors, one per axis

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Separable fields and tensor factorisations | E.6 | new, on `SeparableINR`, `CPTensor`, `TuckerTensor`, `TTTensor` | CP, Tucker and tensor-train forms; unverified for encodings |

**Note on 00.** The three tensor classes appear in the operator-layer docs as factorised weights, so their use for encodings is unverified.

(tutorials-nf-geonnax-5)=
### Part 5 · Many fields with one network: conditioning (geonnax, coordinate track)

One network represents many fields when a condition or a latent code sets its modulation or its weights, and the code can itself be trained; what is then done with the codes is the hybrid part (Part 9).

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

(tutorials-nf-geonnax-6)=
### Part 6 · Space, time and vector fields (geonnax, coordinate track)

Time is one more input coordinate, and a vector field with a built-in constraint is the derivative of a potential, as with the divergence-free and curl-free atoms of functax Part 1.04, now with the potential a network.

**Key equations**
- Spatiotemporal field: $u = f_\theta(x, y, t)$ with time as a coordinate
- Divergence-free field in 2-D from a stream function: $\vect{u} = (\frac{\partial \psi}{\partial y}, -\frac{\partial \psi}{\partial x})$, so $\nabla \cdot \vect{u} = 0$
- Curl-free field from a potential: $\vect{u} = \nabla \phi$, so $\nabla \times \vect{u} = 0$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Spatiotemporal fields in (x, y, t) | H.8 | new, on `NeuralFieldMLP`, `SIREN` | time as a coordinate, space-time frequencies |
| 01 | Divergence-free and curl-free vector-field networks | G.5 | new, on `functax.diffops` | network outputs a potential, derivative gives the field; unverified |

**Note on 01.** There is no dedicated geonnax name for a network that outputs a potential: unverified.

(tutorials-nf-geonnax-7)=
### Part 7 · Spectral operators (geonnax, operator track)

An operator maps a field to a field, and written in the basis where it is diagonal (Fourier for a convolution, spherical harmonics on the sphere) it is a multiplier on coefficients; a spectral neural operator learns that multiplier and puts a pointwise nonlinearity between layers. This part opens the operator track: a whole field in, a whole field out.

**Key equations**
- An operator in a basis: $\vect{z}_{\mathrm{out}} = \mat{A} \vect{z}_{\mathrm{in}}$, diagonal for a stationary operator in Fourier, $\widehat{(\mathcal{K} x)}(\vect{k}) = \hat{\kappa}(\vect{k}) \hat{x}(\vect{k})$
- Spectral derivative as a multiplier: $\widehat{\partial_{s} x}(k) = i k \hat{x}(k)$
- Fourier layer: $v_{l+1}(\vect{s}) = \sigma(\mat{W} v_l(\vect{s}) + \mathcal{F}^{-1}(\mat{R}_\theta \cdot \mathcal{F} v_l)(\vect{s}))$, with $\mat{R}_\theta$ acting on the lowest modes only
- Layer in any basis: $\vect{y} = \gmat{\Phi}_{\mathrm{out}} (\mat{W}_m (\mat{A} \vect{u})_m)_{m=1}^{M} + \vect{b}$ with analysis $\mat{A} = \gmat{\Phi}^\top \mathrm{diag}(\vect{w})$, one channel-mixing matrix $\mat{W}_m$ per mode
- Spherical layer: the same with the spherical-harmonic transform, and $\mat{W}_m$ tied by degree $\ell$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Operators in a basis: derivatives and filters as multipliers | — | new, on `functax.transform`, `fft_filter` and geonnax `BasisTransform` | diagonal in the right basis, spectral derivative, a filter as a multiplier |
| 01 | Fourier neural operators | — | new, on `FNO`, `SpectralConv` | a learned multiplier on the lowest modes, evaluation at another resolution, factorised weights (CP, Tucker, TT) |
| 02 | Operators in any functax basis, and on the sphere | — | new, on `BasisSpectralConv`, `SFNO`, `SphericalSpectralConv` | one weight per mode in a chosen basis; tying by degree gives the spherical layer |

**Note on 02.** `BasisSpectralConv` is the neural operator on manifolds of Chen et al. (2024) in any precomputed basis, and tying its weights by spherical-harmonic degree recovers `SphericalSpectralConv` exactly (its docstring).
Operator learning has no section in the neural-field master list, so none of the operator-track rows has an ID.

(tutorials-nf-geonnax-8)=
### Part 8 · Local and multiscale operators, and operators in time (geonnax, operator track)

Not every operator is diagonal in a global basis: wavelets keep it local in space and scale, convolutions and local kernels keep it local on the grid, and an operator stepped forward in time becomes a model of the dynamics.

**Key equations**
- Wavelet layer: the multiplier acts on wavelet coefficients, $\vect{z}^{(j)}_{\mathrm{out}} = \mat{W}_j \vect{z}^{(j)}_{\mathrm{in}}$ at each scale $j$
- Local operator: $(\mathcal{K} v)(\vect{s}) = \int_{B(\vect{s})} \kappa_\theta(\vect{s}, \vect{s}') v(\vect{s}') \mathrm{d}\vect{s}'$ over a neighbourhood $B(\vect{s})$
- Rollout: $\vect{x}_{t+1} = \mathcal{G}_\theta(\vect{x}_t)$, or with a hidden state $\vect{h}_t = \mathrm{cell}(\vect{x}_t, \vect{h}_{t-1})$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Local and multiscale operators | — | new, on `WNO`, `CNO`, `LNO`, `UNet` | wavelet multipliers, band-limited convolutions, local kernels, the U-Net as a grid baseline |
| 01 | Rolling an operator forward in time: autoregressive steps and recurrent cells | — | new, on `ConvLSTMCell`, `ConvGRUCell`, `scan_cell` | one step learnt, many steps rolled out, error growth, a hidden state carried in time |

(tutorials-nf-geonnax-9)=
### Part 9 · Hybrids: functa and operators that meet coordinates (geonnax)

Most methods in practice combine the two tracks, and the expansion says how: a field stored as a code can be the input of an operator, and an operator's output, being coefficients, can be evaluated at any coordinate.

**Key equations**
- Functa (Dupont et al. 2022): each field $i$ is stored as the code $\vect{z}_i$ of $f(\vect{s}; \vect{z}_i)$, and learning is done on the $\vect{z}_i$
- An operator on codes: $\vect{z}_{\mathrm{out}} = \mathcal{G}_\theta(\vect{z}_{\mathrm{in}})$, then $x_{\mathrm{out}}(\vect{s}) = f(\vect{s}; \vect{z}_{\mathrm{out}})$ anywhere
- Querying a spectral operator's output: $x_{\mathrm{out}}(\vect{s}) = \sum_{\vect{k}} \hat{x}_{\mathrm{out}}(\vect{k}) e^{i \vect{k}^\top \vect{s}}$ at any $\vect{s}$, by a nonuniform inverse transform
- Geo-FNO: points $\vect{s}_n$ mapped to a latent grid by a learned chart $\gvect{\xi} = \varphi(\vect{s})$, FNO blocks on the grid, then evaluation at query points $\varphi(\vect{s}')$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Functa: from harmonic coefficients to learned codes | — | new, on `ConditionedINR` and functax `SphericalHarmonicTransform` | a dataset of fields as codes, a fixed-basis code against a learned one, learning on the codes |
| 01 | Querying an operator's output anywhere | — | new, on `FNO` and functax `nonuniform_irfft`, `SphericalHarmonicTransform` | an operator's output as coefficients, evaluated off its grid |
| 02 | Operators on irregular geometry | — | exists N `irregular_geometry`, on `GeoFNO`, `ManifoldNO` | a learned deformation to a latent grid, operators on a mesh |
| 03 | An operator encoder with a coordinate decoder | — | new, on `ConditionedINR` with an `FNO` or `UNet` encoder | a field in, a code out, a coordinate network decodes it anywhere |

**Note on 02.** `GeoFNO` reads a field at scattered points, maps them to a latent grid with a learned deformation, runs FNO blocks there and evaluates the result at query points (its docstring), so it is a hybrid in the code itself.

**Note on 03.** No geonnax class pairs an operator encoder with a coordinate decoder; the notebook composes the two, which is unverified. Spatial functa (Bauer et al. 2023), with the codes arranged on a grid, has no named feature either: unverified.

**Links out (geonnax)**
- kernellib Part 3.00 Random Fourier and orthogonal random features, for why a Gaussian Fourier feature map is a stationary kernel.
- kernellib Part 1.00 Bochner's theorem and spectral densities, for the bandwidth–lengthscale link used in Part 1.01.
- functax Parts 1 and 2 (above), for the fixed and parametrised bases that the encoders, the functa codes and the operators are built from.
- kernellib Part 0.04 Lengthscale heuristics, for choosing the encoding bandwidth from data.
- kernellib Part 1.03 Kernels on the sphere (spherical harmonics, Slepian features), for the sphere encoders of Part 1.02.
- kernellib Part 9.01 Curl-free, divergence-free and Helmholtz kernels, for the Gaussian-process view of Part 6.01.
- pyrox Part 9.00 Random-feature GPs, for RFF as a model rather than an encoding.
- gauss_flows `07_conditional/00_three_ways_to_condition`, which teaches the conditioners (`AffineModulation`, `HyperLinear`) that `ConditionedINR` takes.
- pipekit-train (no numbered series yet), for the training loop every fitting notebook uses.
- gridax and spectraldiffx (no numbered series yet), for derivatives on grids, which functax leaves to them.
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
- functax Part 0.03 Differentiating and integrating a field, for the derivatives and integrals inside the penalties.

(tutorials-nf-integrix)=
## integrix: continuous-depth models (2 notebooks)

These two form Part 15 of [integrix's series](#tutorials-integrix); its Part 14, scans and checkpoints, is on the variational page.

(tutorials-nf-integrix-15)=
### Part 15 · Neural differential equations (integrix)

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
- geonnax Part 0.00 An MLP as a basis that learns its functions, for the network that is the vector field.
- gauss_flows `06_continuous_time` (FFJORD, Hutchinson trace), for the continuous-depth flow built on the same adjoint.
- pipekit-train (no numbered series yet), for the training loop.

(tutorials-nf-elsewhere)=
## Owned elsewhere

- **RFF as a positional encoding** [A.4] 🔁: pyrox Part 9.00 Random-feature GPs [GP 7.7, 7.8, 7.17] (exists P `random_fourier_features`, P `rff_as_neural_networks`), kernellib Part 3.00 Random Fourier and orthogonal random features [GP 7.11], and the Bayesian-NN master list [BNN A.8], on [the Bayesian-NN page](#tutorials-bnn). The neural-field reading of the same map is a link from geonnax Part 1.00, not a second tutorial.
- **Slepian positional encodings** [E.1] 🔁: pyrox Part 9.03 Spherical-harmonic and Slepian inducing features [GP 7.18, 7.19] and kernellib Part 1.03 Kernels on the sphere [GP 7.19–7.21]. geonnax's `SlepianEncoder` and `HybridSphericalSlepianEncoder` are linked from geonnax Part 1.02.
- **Spherical-harmonic INRs on S²** [E.2] 🔁: kernellib Part 1.03 [GP 7.19–7.21] and pyrox Part 9.03 [GP 7.18]. The master list cites GP 7.21 here and GP 7.18 in its summary table; both are covered by those two parts.
- **Neural SDE** [F.4] 🔁: not placed on [the Gaussianization page](#tutorials-gauss) either, and listed as missing there (`gauss_flows` has continuous-time flows but no SDE class was found).
- **Research notebook** (case studies, Part H): H.1 SIREN on real images and signed-distance fields (the port of P `siren_inr` is geonnax Part 2.00; the extension stays), H.3 audio fitting, H.6 climate and SST reconstruction with INRs, H.7 spherical INRs for global atmospheric variables.
- **pyrox-nn** has no tutorial from this list. Bayesian SIREN, Bayesian conditioning and the Bayesian Neural Field are Part G of the Bayesian-NN master list, taught as pyrox Part 23 · Bayesian neural fields on [the Bayesian-NN page](#tutorials-bnn).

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
