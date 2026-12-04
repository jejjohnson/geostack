---
title: "Numerical methods"
subtitle: "GeoStack · lens 2 of 5 · 1 December 2026"
short_title: "2 · Numerical methods"
description: "A curriculum in three parts and thirty chapters, read as primitives, then the forward model, then the forward model run backwards."
label: "lens-numerical-methods"
date: "2026-12-01"
---

+++ {"part": "abstract"}

A curriculum in three parts and thirty chapters, read as primitives, then the forward model, then the forward model run backwards. Its starting point is Xin-She Yang's *Mathematical Modelling for Earth Sciences*, resplit for this stack: inverse problems become a part of their own, random fields join the foundations, and discretisation splits into the equation, geometry, space, other coordinates, time, stepping, and solve-and-verify. The applications have [their own page](#app-application-stack).

+++

<div class="gs-legend" aria-label="Shelves">
<div><span class="gs-chip gs-describe"></span><span class="gs-k gs-describe">describe</span><span class="gs-who">mathax</span></div>
<div><span class="gs-chip gs-fit"></span><span class="gs-k gs-fit">fit</span><span class="gs-who">inferax, pyrox</span></div>
<div><span class="gs-chip gs-physics"></span><span class="gs-k gs-physics">physics</span><span class="gs-who">GeoNumerics</span></div>
<div><span class="gs-chip gs-data"></span><span class="gs-k gs-data">data</span><span class="gs-who">GeoStack (geotoolz)</span></div>
<div><span class="gs-chip gs-assemble"></span><span class="gs-k gs-assemble">assemble</span><span class="gs-who">GeoModels</span></div>
<div><span class="gs-chip gs-orch"></span><span class="gs-k gs-orch">orchestrate</span><span class="gs-who">pipekit</span></div>
<div><span class="gs-chip gs-chip-dash"></span><span class="gs-who">dashed, numbered: off the shelf the lens expects, or no library yet</span></div>
<div><span class="gs-badge gs-badge-d">D</span><span class="gs-who">handed to the data-engineering lens</span></div>
<div><span class="gs-badge gs-badge-p">P</span><span class="gs-who">has a probabilistic-numerics counterpart</span></div>
</div>

(fig-lens-numerical-methods-2)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-flow gs-nm-flow

:::{div}
:class: gs-flow-title
I · Foundations
:::

::::{div}
:class: gs-nm-grid

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Calculus, autodiff</span><span class="gs-tags"><span class="gs-lvl">1</span></span><span class="gs-q">changes of variables</span><span class="gs-libs">jax · functax</span><span class="gs-libs">diffops · geometry</span>
:::

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Linear algebra</span><span class="gs-tags"><span class="gs-badge gs-badge-p">P</span><span class="gs-lvl">2</span></span><span class="gs-libs">gaussx</span><span class="gs-libs">lineax (inh.)</span>
:::

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Approximation</span><span class="gs-tags"><span class="gs-badge gs-badge-p">P</span><span class="gs-lvl">3</span></span><span class="gs-libs">functax</span><span class="gs-libs">kernellib</span>
:::

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Quadrature</span><span class="gs-tags"><span class="gs-badge gs-badge-p">P</span><span class="gs-lvl">4</span></span><span class="gs-libs">functax</span><span class="gs-libs">integrix</span>
:::

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Transforms</span><span class="gs-tags"><span class="gs-lvl">5</span></span><span class="gs-libs">functax</span><span class="gs-libs">Chebyshev, SHT</span>
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Probability</span><span class="gs-tags"><span class="gs-lvl">6</span></span><span class="gs-libs">pyrox-gauss</span><span class="gs-libs">gaussx</span>
:::

:::{div}
:class: gs-step gs-step-fit gs-wide
<span class="gs-name">Random fields</span><span class="gs-tags"><span class="gs-lvl">7</span></span><span class="gs-q">over space, time, parameters, features</span><span class="gs-libs">kernellib · pyrox-gp · pyrox-lgm</span>
:::
::::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-flow-title
II · Discretisation
:::

:::{div}
:class: gs-flow-title gs-nm-sub
A · The equation
:::

::::{div}
:class: gs-nm-grid

:::{div}
:class: gs-step gs-step-physics gs-wide
<span class="gs-name">Equations and terms</span><span class="gs-tags"><span class="gs-lvl">8</span></span><span class="gs-q">advection, diffusion, waves, sources</span><span class="gs-libs">gridax operators · geophysix</span>
:::

:::{div}
:class: gs-step gs-step-physics gs-wide
<span class="gs-name">Variables, scales, constraints</span><span class="gs-tags"><span class="gs-lvl">9</span></span><span class="gs-q">units, positivity, balance, change of variables</span><span class="gs-libs">geophysix EOS · gauss_flows warping</span>
:::
::::

:::{div}
:class: gs-flow-title gs-nm-sub
B · Geometry
:::

::::{div}
:class: gs-nm-grid

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">Points, structure</span><span class="gs-tags"><span class="gs-lvl">10</span></span><span class="gs-q">levels and groups</span><span class="gs-libs">GeoPoints · GeoSwath</span><span class="gs-libs">graphs · gridax</span>
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">Fields</span><span class="gs-tags"><span class="gs-lvl">11</span></span><span class="gs-q">where values live</span><span class="gs-libs">gridax C, A grids</span><span class="gs-libs">tangent bases</span>
:::
::::

:::{div}
:class: gs-flow-title gs-nm-sub
C · Space
:::

::::{div}
:class: gs-nm-grid

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">Finite diff.</span><span class="gs-tags"><span class="gs-badge gs-badge-p">P</span><span class="gs-lvl">12</span></span><span class="gs-q">point values</span><span class="gs-libs">gridax Difference</span>
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">Finite volumes</span><span class="gs-tags"><span class="gs-lvl">13</span></span><span class="gs-q">cell averages, fluxes</span><span class="gs-libs">gridax.schemes</span>
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">Spectral</span><span class="gs-tags"><span class="gs-lvl">14</span></span><span class="gs-q">modes</span><span class="gs-libs">spectraldiffx</span>
:::

:::{div}
:class: gs-step gs-step-plain gs-step-dashed
<span class="gs-name">FE</span><span class="gs-tags"><span class="gs-lvl">15</span><span class="gs-badge gs-nm-flag">1</span></span><span class="gs-q">weak form</span><span class="gs-libs">no home</span>
:::

:::{div}
:class: gs-step gs-step-physics gs-wide
<span class="gs-name">Particles</span><span class="gs-tags"><span class="gs-lvl">16</span></span><span class="gs-q">moving points, Lagrangian</span><span class="gs-libs">tracerax</span>
:::
::::

:::{div}
:class: gs-flow-title gs-nm-sub
D · Other coordinates
:::

::::{div}
:class: gs-nm-grid

:::{div}
:class: gs-step gs-step-physics gs-wide
<span class="gs-name">Spectral, angular, size</span><span class="gs-tags"><span class="gs-lvl">17</span></span>{span .gs-q}`wavelength $\lambda$, direction $\gvect{\Omega}$, particle size`<span class="gs-libs">radtrax tables · radiomax response</span><span class="gs-libs">angle and size: no home</span>
:::
::::

:::{div}
:class: gs-flow-title gs-nm-sub
E · Time
:::

::::{div}
:class: gs-nm-grid

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Sampling</span><span class="gs-tags"><span class="gs-lvl">18</span></span><span class="gs-q">events, calendars</span><span class="gs-libs">pyrox_xtreme</span><span class="gs-libs">TemporalPatcher</span>
:::

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Frequency</span><span class="gs-tags"><span class="gs-lvl">19</span></span><span class="gs-q">cycles, spectra, aliasing</span><span class="gs-libs">CyclicEncoder</span><span class="gs-libs">spectra: no home</span>
:::
::::

:::{div}
:class: gs-flow-title gs-nm-sub
F · Stepping
:::

::::{div}
:class: gs-nm-grid

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Steppers</span><span class="gs-tags"><span class="gs-badge gs-badge-p">P</span><span class="gs-lvl">20</span></span><span class="gs-q">stability, CFL</span><span class="gs-libs">integrix.march</span><span class="gs-libs">diffrax (inh.)</span>
:::

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Splitting</span><span class="gs-tags"><span class="gs-lvl">21</span></span><span class="gs-q">IMEX, split-explicit</span><span class="gs-libs">integrix.march</span>
:::

:::{div}
:class: gs-step gs-step-describe gs-wide
<span class="gs-name">Stochastic stepping</span><span class="gs-tags"><span class="gs-lvl">22</span></span><span class="gs-libs">diffrax SDEs (inh.) · gaussx linear SDEs</span>
:::
::::

:::{div}
:class: gs-flow-title gs-nm-sub
G · Solve and verify
:::

::::{div}
:class: gs-nm-grid

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">Elliptic solves</span><span class="gs-tags"><span class="gs-lvl">23</span></span><span class="gs-libs">gaussx: algorithm</span><span class="gs-libs">gridax: operator</span><span class="gs-libs">spectraldiffx: FFT</span>
:::

:::{div}
:class: gs-step gs-step-plain
<span class="gs-name">Verification</span><span class="gs-tags"><span class="gs-lvl">24</span></span><span class="gs-libs">sympy</span><span class="gs-libs">sympy2jax · test</span>
:::
::::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-flow-title
III · Inverse problems
:::

:::{div}
:class: gs-flow-title gs-nm-sub
A · Tools
:::

::::{div}
:class: gs-nm-grid

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Optimisation</span><span class="gs-tags"><span class="gs-badge gs-badge-p">P</span><span class="gs-lvl">25</span></span><span class="gs-libs">argminax</span><span class="gs-libs">optimistix (inh.)</span>
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Adjoints</span><span class="gs-tags"><span class="gs-lvl">26</span></span><span class="gs-libs">integrix.adjoint</span><span class="gs-libs">diffrax · vardax</span>
:::
::::

:::{div}
:class: gs-flow-title gs-nm-sub
B · The state
:::

::::{div}
:class: gs-nm-grid

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Variational DA</span><span class="gs-tags"><span class="gs-lvl">27</span></span><span class="gs-libs">vardax</span>
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Sequential DA</span><span class="gs-tags"><span class="gs-lvl">28</span></span><span class="gs-libs">filterax</span><span class="gs-libs">pyrox-ssm</span>
:::
::::

:::{div}
:class: gs-flow-title gs-nm-sub
C · The parameters
:::

::::{div}
:class: gs-nm-grid

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Forward UQ</span><span class="gs-tags"><span class="gs-lvl">29</span></span><span class="gs-q">propagate, sensitivity</span><span class="gs-libs">integrix.expect</span><span class="gs-libs">kernellib hsic</span>
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Calibration</span><span class="gs-tags"><span class="gs-lvl">30</span></span>{span .gs-q}`invert for $\gvect{\theta}$`<span class="gs-libs">argminax · pyrox</span><span class="gs-libs">gauss_flows</span>
:::
::::
:::::

:::{div}
:class: gs-figcap
P marks a chapter with a probabilistic-numerics counterpart, after Hennig, Osborne and Kersting. Read top to bottom, the parts are the layers: foundations in mathax and the fit shelf, discretisation in GeoNumerics with integrix for time, inverse problems in inferax and pyrox. Letters mark the sub-parts.
:::
::::::

Each chapter below gets a sentence, its key equation and where it lives in the stack. The full equations, the code and the proposal for every gap are in the doc *GeoStack numerical methods*.

(lens-numerical-methods-part-foundations)=
### I · Foundations

The operations every later chapter calls: differentiate and change variables, solve, approximate, integrate, transform, and describe uncertainty, each with one library that does it. After Part I no later chapter needs a new primitive.

(lens-numerical-methods-ch-01)=
#### 1 · Calculus, autodiff, changes of variables

The Jacobian of a change of variables, used for derivatives, integrals, densities and vectors, and applied by JVP and VJP without forming it.

$$
\int_{\Omega} f(\vect{s}) \mathrm{d}\vect{s} = \int_{\hat{\Omega}} f(g(\hat{\vect{s}})) \vert \det \mat{J}_g(\hat{\vect{s}}) \vert \mathrm{d}\hat{\vect{s}}
$$

where $g$ maps the reference domain $\hat{\Omega}$ onto $\Omega$ and $\mat{J}_g \in \mathbb{R}^{D_s \times D_s}$ is its Jacobian. The same factor turns up in a density, a flux and a vector's components.

In the stack: `jax`, `functax`. Shelf: <span class="gs-k gs-describe">describe</span>.

(lens-numerical-methods-ch-02)=
#### 2 · Linear algebra

Solves and log-determinants from matrix–vector products and operator tags, never a grid.

$$
\vect{x}_k \in \mathrm{span}\{\vect{b}, \mat{A}\vect{b}, \ldots, \mat{A}^{k-1}\vect{b}\}
$$

where the $k$-th Krylov iterate for $\mat{A}\vect{x} = \vect{b}$, with $\mat{A} \in \mathbb{R}^{D_x \times D_x}$, needs only the products $\vect{v} \mapsto \mat{A}\vect{v}$; a tag such as symmetric or banded picks the method.

In the stack: `gaussx`, `lineax`. <span class="gs-badge gs-badge-p">P</span> Probabilistic counterpart: BayesCG, proposed. Shelf: <span class="gs-k gs-describe">describe</span>.

(lens-numerical-methods-ch-03)=
#### 3 · Approximation, interpolation

A function from finite data: a basis, an interpolant or a kernel.

$$
\hat{f}(\vect{s}) = \sum_{d=1}^{D_z} z_d \phi_d(\vect{s}) \text{ with } \hat{f}(\vect{s}_n) = y_n \text{ for } n = 1, \ldots, N
$$

where the $D_z$ basis functions $\phi_d$ are fixed and the coefficients $\vect{z} \in \mathbb{R}^{D_z}$ are chosen to match the $N$ data $y_n$ at the points $\vect{s}_n$.

In the stack: `functax`, `kernellib`. <span class="gs-badge gs-badge-p">P</span> Probabilistic counterpart: GP interpolation, today. Shelf: <span class="gs-k gs-describe">describe</span>.

(lens-numerical-methods-ch-04)=
#### 4 · Quadrature

An integral as a weighted sum; on a mapped domain each weight takes the Jacobian factor of chapter 1.

$$
\int_{\Omega} f(\vect{s}) \mathrm{d}\vect{s} \approx \sum_{q=1}^{N_q} w_q \vert \det \mat{J}_g(\hat{\vect{s}}_q) \vert f(g(\hat{\vect{s}}_q))
$$

where the $N_q$ nodes $\hat{\vect{s}}_q$ and weights $w_q$ belong to a rule on the reference domain.

In the stack: `functax`, `integrix`. <span class="gs-badge gs-badge-p">P</span> Probabilistic counterpart: Bayesian quadrature, proposed. Shelf: <span class="gs-k gs-describe">describe</span>.

(lens-numerical-methods-ch-05)=
#### 5 · Transforms

Coefficients in a global basis: Chebyshev, spherical harmonics, wavelets, the non-uniform FFT.

$$
z_d = \langle f, \phi_d \rangle \text{ and } f = \sum_{d} z_d \phi_d
$$

where the $\phi_d$ are orthonormal over the whole domain, so each coefficient is one projection, and a fast transform computes all of them at once.

In the stack: `functax`. Shelf: <span class="gs-k gs-describe">describe</span>.

(lens-numerical-methods-ch-06)=
#### 6 · Probability

Densities on linear operators, and how a density changes with its variables.

$$
p_x(\vect{x}) = p_z(g^{-1}(\vect{x})) \vert \det \mat{J}_{g^{-1}}(\vect{x}) \vert
$$

where $g$ is invertible and maps $\vect{z} \in \mathbb{R}^{D_x}$ to $\vect{x} \in \mathbb{R}^{D_x}$: chapter 1's factor, now on a density.

In the stack: `pyrox-gauss`, `gauss_flows`. Shelf: <span class="gs-k gs-fit">fit</span>.

(lens-numerical-methods-ch-07)=
#### 7 · Random fields, covariance modelling

A random function over any index set: space, time, the sphere, graphs, parameters, features.

$$
x(\vect{s}) \sim \mathcal{GP}(m(\vect{s}), k(\vect{s}, \vect{s}'))
$$

where $m$ is the mean function and the kernel $k$ the covariance between any two indices $\vect{s}$ and $\vect{s}'$.

In the stack: `kernellib`, `pyrox-gp`, `pyrox-lgm`. Shelf: <span class="gs-k gs-fit">fit</span>.

(lens-numerical-methods-part-discretisation)=
### II · Discretisation

Build the forward model: turn continuous physics into a finite computation that is stable, converges, and conserves what the physics conserves. The equation and its variables decide the method; space, the other coordinates (spectral, angle, size) and time are discretised separately (the method of lines); a solve and a check close the part.

(lens-numerical-methods-group-equation)=
#### A · The equation

What is being solved, before any grid: the terms of the equation and the variables they are written in.

(lens-numerical-methods-ch-08)=
##### 8 · Equations and terms

Advection, diffusion, waves and sources, and the boundary conditions each needs.

$$
\partial_t c + \vect{v} \cdot \nabla c = \nabla \cdot (K_\text{eddy} \nabla c) + q
$$

where a concentration $c(\vect{s}, t)$ is carried by the velocity $\vect{v} \in \mathbb{R}^{D_s}$ (m s⁻¹), spread by the diffusivity $K_\text{eddy}$ (m² s⁻¹) and fed by the source $q$; each term asks for its own boundary condition.

In the stack: `gridax`, `geophysix`. Shelf: <span class="gs-k gs-physics">physics</span>.

(lens-numerical-methods-ch-09)=
##### 9 · Variables, scales, constraints

Scales that say which terms matter, the choice of variables, and the constraints a scheme keeps.

$$
\mathrm{Pe} = \frac{U L}{K_\text{eddy}}
$$

where $U$ and $L$ are a typical speed and length: a Péclet number far above one says advection dominates chapter 8's equation and diffusion can be dropped or parameterised.

In the stack: `geophysix`. Gap: units and dimensional analysis. Shelf: <span class="gs-k gs-physics">physics</span>.

(lens-numerical-methods-group-geometry)=
#### B · Geometry

Where the unknowns live: points, cells or a grid, and what sits on each.

(lens-numerical-methods-ch-10)=
##### 10 · Points, structure, groups

Points, meshes and structured grids, how much each says about neighbours, and how places are grouped.

$$
\Omega = \bigcup_{r=1}^{N_\text{tile}} \Omega^{(r)} \text{ with } \Omega^{(r)} \cap \Omega^{(r')} = \varnothing \text{ for } r \neq r'
$$

where the tiles $\Omega^{(r)}$ partition the domain; points know no neighbours, a mesh lists them, and a structured grid computes them from an index.

In the stack: `geoarray`, `kernellib`, `gridax`. Gap: the mesh level, curvilinear metrics, vertical coordinates. Shelf: <span class="gs-k gs-physics">physics</span>.

(lens-numerical-methods-ch-11)=
##### 11 · Fields on a geometry

What lives on nodes, edges, faces and cells, and why grids are staggered.

$$
(\nabla \cdot \vect{v})_{i,j} \approx \frac{u_{i+1/2,j} - u_{i-1/2,j}}{\Delta s_1} + \frac{v_{i,j+1/2} - v_{i,j-1/2}}{\Delta s_2}
$$

where the velocity components $u$ and $v$ sit on the cell faces and the divergence at the centre: on a staggered (C) grid each difference spans one cell, not two.

In the stack: `gridax`, `functax`. Gap: field locations on a mesh. Shelf: <span class="gs-k gs-physics">physics</span>.

(lens-numerical-methods-group-space)=
#### C · Space

Four ways to turn a spatial derivative into arithmetic, and one with moving points, ordered by what the unknown is.

(lens-numerical-methods-ch-12)=
##### 12 · Finite differences

Point values and stencils from Taylor series; needs a structured grid, or points for meshfree stencils.

$$
\partial_s x(s_i) = \frac{x_{i+1} - x_{i-1}}{2 \Delta s} + \mathcal{O}(\Delta s^2)
$$

where $x_i = x(s_i)$ on points spaced $\Delta s$ apart.

In the stack: `gridax`. <span class="gs-badge gs-badge-p">P</span> Probabilistic counterpart: probabilistic stencils, proposed. Shelf: <span class="gs-k gs-physics">physics</span>.

(lens-numerical-methods-ch-13)=
##### 13 · Finite volumes

Cell averages and face fluxes, conservative by construction; needs cells.

$$
\frac{\mathrm{d} \bar{c}_i}{\mathrm{d}t} = -\frac{1}{\vert V_i \vert} \sum_{e \in \partial V_i} F_e A_e
$$

where $\bar{c}_i$ is the average over cell $V_i$, and $F_e$ the flux through face $e$ of area $A_e$; what leaves one cell enters its neighbour, so the total is conserved exactly.

In the stack: `gridax`. Shelf: <span class="gs-k gs-physics">physics</span>.

(lens-numerical-methods-ch-14)=
##### 14 · Spectral methods

Mode coefficients, so a derivative is a multiplication; needs a uniform or a special grid.

$$
\mathfrak{F}[\partial_s x](\kappa) = \mathrm{i} \kappa \mathfrak{F}[x](\kappa)
$$

where $\mathfrak{F}$ is the Fourier transform and $\kappa$ the wavenumber; on a uniform periodic grid the FFT gives every mode at once.

In the stack: `spectraldiffx`. Shelf: <span class="gs-k gs-physics">physics</span>.

(lens-numerical-methods-ch-15)=
##### 15 · Finite elements

The weak form on a mesh.

$$
\int_{\Omega} \nabla x \cdot \nabla w \mathrm{d}\vect{s} = \int_{\Omega} q w \mathrm{d}\vect{s} \text{ for every test function } w
$$

where $x$ and $w$ are written in the same local basis on the mesh, so the integral becomes a sparse system for the coefficients.

In the stack: no library yet, which is why the figure marks it ① and dashes its box.

(lens-numerical-methods-ch-16)=
##### 16 · Particles

Moving points, with a random walk for diffusion; needs points only.

$$
\mathrm{d}\vect{s}_n = \vect{v}(\vect{s}_n, t) \mathrm{d}t + \sqrt{2 K_\text{eddy}} \mathrm{d}\vect{b}_n
$$

where particle $n$ is moved by the velocity of chapter 8 and a Brownian increment $\mathrm{d}\vect{b}_n \in \mathbb{R}^{D_s}$ that stands in for the diffusion.

In the stack: `tracerax`. Shelf: <span class="gs-k gs-physics">physics</span>.

(lens-numerical-methods-group-other-coordinates)=
#### D · Other coordinates

A field is also indexed by wavelength, angle and particle size, and those axes are discretised by quadrature.

(lens-numerical-methods-ch-17)=
##### 17 · Spectral, angular, size

Quadrature and changes of variable along wavelength, angle and particle size.

$$
L_b = \int \mathrm{SRF}_b(\lambda) L(\lambda) \mathrm{d}\lambda \approx \sum_{g} w_{bg} L(\lambda_g)
$$

where a band $b$ of an instrument sees the radiance $L(\lambda)$ through its spectral response $\mathrm{SRF}_b$, and the integral is a quadrature on a fine wavelength grid $\lambda_g$.

In the stack: `radtrax`, `radiomax`. Gap: correlated-k, scattering, size. Shelf: <span class="gs-k gs-physics">physics</span>.

(lens-numerical-methods-group-time)=
#### E · Time

Time as an index set: how it is sampled and grouped, and what cycles it carries.

(lens-numerical-methods-ch-18)=
##### 18 · Sampling, calendars, windows

Events, regular steps and calendars, blocks and windows, and time's arrow.

$$
y_{\text{max},b} = \max_{t \in \mathcal{T}^{(b)}} y(t)
$$

where the blocks $\mathcal{T}^{(b)}$ cut the record without overlap, as a calendar year does for a block maximum; windows $\mathcal{T}^{(w)}$ may overlap.

In the stack: `pyrox-xtreme`, `pyrox-ssm`, `geopatcher`. Shelf: <span class="gs-k gs-describe">describe</span>.

(lens-numerical-methods-ch-19)=
##### 19 · Frequency

Cycles, spectra and aliasing on the time axis.

$$
\omega_\text{N} = \frac{\pi}{\Delta t}
$$

where a series sampled every $\Delta t$ cannot tell an angular frequency above $\omega_\text{N}$ from one below it: a daily cycle sampled once a day aliases to zero.

In the stack: `geonnax`, `pyrox-ssm`. Gap: spectral and tidal analysis, climatology. Shelf: <span class="gs-k gs-describe">describe</span>.

(lens-numerical-methods-group-stepping)=
#### F · Stepping

Advancing the discretised system through time without leaving the stability limit.

(lens-numerical-methods-ch-20)=
##### 20 · Steppers and stability

Advancing in time within a stability limit.

$$
\vert R(\gamma \Delta t) \vert \le 1 \text{ for every eigenvalue } \gamma \text{ of the linearised model}
$$

where $R$ is the scheme's amplification factor, so the time step $\Delta t$ is limited by the fastest mode.

In the stack: `integrix.march`. <span class="gs-badge gs-badge-p">P</span> Probabilistic counterpart: ODE filter, proposed (its pieces exist). Shelf: <span class="gs-k gs-describe">describe</span>.

(lens-numerical-methods-ch-21)=
##### 21 · Splitting, multirate, semi-Lagrangian

Different speeds, different steps: IMEX, split-explicit, semi-Lagrangian.

$$
\vect{x}_{t+1} = \vect{x}_t + \Delta t (f_\text{E}(\vect{x}_t) + f_\text{I}(\vect{x}_{t+1}))
$$

where the slow part $f_\text{E}$ is stepped explicitly and the fast, stiff part $f_\text{I}$ implicitly, so the fast part no longer sets the step.

In the stack: `integrix.march`. Shelf: <span class="gs-k gs-describe">describe</span>.

(lens-numerical-methods-ch-22)=
##### 22 · Stochastic stepping

Steps with a random increment; the bridge to Part III's filters.

$$
\vect{x}_{t+1} = \vect{x}_t + f(\vect{x}_t) \Delta t + \mat{L} \Delta \vect{b}_t \text{ with } \Delta \vect{b}_t \sim \mathcal{N}(\vect{0}, \Delta t \mat{I})
$$

where $\mat{L} \in \mathbb{R}^{D_x \times D_b}$ scales the Brownian increment $\Delta \vect{b}_t \in \mathbb{R}^{D_b}$ (Euler–Maruyama).

In the stack: `gaussx`, `diffrax`. Shelf: <span class="gs-k gs-describe">describe</span>.

(lens-numerical-methods-group-solve-verify)=
#### G · Solve and verify

The linear systems the discretisation produces, and the checks that it converges to the right answer.

(lens-numerical-methods-ch-23)=
##### 23 · Elliptic and implicit solves

The operator the discretisation produces, and the structure a solver uses.

$$
\nabla^2 \psi = \zeta
$$

where the streamfunction $\psi$ is recovered from the vorticity $\zeta$ at every step of a quasi-geostrophic model: once discretised, a large sparse system whose structure (banded, periodic, separable) picks the solver.

In the stack: `gaussx`, `gridax`, `spectraldiffx`. Shelf: <span class="gs-k gs-physics">physics</span>.

(lens-numerical-methods-ch-24)=
##### 24 · Verification

Observed order, conservation and manufactured solutions.

$$
\mathrm{order} = \log_2 \frac{e(\Delta s)}{e(\Delta s / 2)}
$$

where $e(\Delta s)$ is the error against an exact or manufactured solution on a grid of spacing $\Delta s$; a second-order scheme should give 2.

In the stack: `sympy`, `sympy2jax`. A test dependency, not a shelf.

(lens-numerical-methods-part-inverse)=
### III · Inverse problems

Run the forward model backwards: from observations to the state and the parameters, with their uncertainty. The tools come first, then what is unknown; the parameters are propagated forward before they are inverted for. This part stops at classical estimation; learning is the [scientific-ML lens](#lens-scientific-ml).

(lens-numerical-methods-group-tools)=
#### A · Tools

The two tools every inversion uses: a minimiser, and the gradient that feeds it.

(lens-numerical-methods-ch-25)=
##### 25 · Optimisation

Minimisers, Gauss–Newton, and the Laplace posterior at a minimum.

$$
p(\gvect{\theta} \mid \vect{y}) \approx \mathcal{N}(\gvect{\theta}^\star, (\nabla^2_{\gvect{\theta}} \mathcal{L}(\gvect{\theta}^\star))^{-1}) \text{ with } \gvect{\theta}^\star = \mathrm{argmin}_{\gvect{\theta}} \ \mathcal{L}(\gvect{\theta})
$$

where $\mathcal{L}$ is the negative log posterior and $\gvect{\theta} \in \mathbb{R}^{D_\theta}$.

In the stack: `argminax`, `optimistix`. <span class="gs-badge gs-badge-p">P</span> Probabilistic counterpart: the Laplace posterior, today; Bayesian optimisation, proposed. Shelf: <span class="gs-k gs-fit">fit</span>.

(lens-numerical-methods-ch-26)=
##### 26 · Adjoints, calculus of variations

Gradients by running the model backwards, with checkpointing and implicit differentiation.

$$
\nabla_{\vect{x}_0} \mathcal{J} = \mat{F}_0^\top \mat{F}_1^\top \ldots \mat{F}_{T-1}^\top \nabla_{\vect{x}_T} \mathcal{J}
$$

where $\mat{F}_t \in \mathbb{R}^{D_x \times D_x}$ is the model linearised at step $t$: the gradient costs one backward run, whatever $D_x$ is.

In the stack: `integrix.adjoint`, `pipekit-cycle`. Shelf: <span class="gs-k gs-fit">fit</span>.

(lens-numerical-methods-group-state)=
#### B · The state

Estimating the state, all at once over a window or step by step.

(lens-numerical-methods-ch-27)=
##### 27 · Variational DA

The state as the minimiser of a cost: OI, 3D-Var, 4D-Var.

$$
\mathcal{J}(\vect{x}_0) = \frac{1}{2} \Vert \vect{x}_0 - \gvect{\mu}_x \Vert^2_{\gmat{\Sigma}_x^{-1}} + \frac{1}{2} \sum_{t} \Vert \vect{y}_t - h(\vect{x}_t) \Vert^2_{\gmat{\Sigma}_\varepsilon^{-1}} \text{ with } \vect{x}_t = f(\vect{x}_{t-1})
$$

where the sum runs over the $T$ observation times in the window, $\gvect{\mu}_x$ and $\gmat{\Sigma}_x$ are the background mean and covariance; 3D-Var is the case of a single observation time, with no model run.

In the stack: `vardax`. Shelf: <span class="gs-k gs-fit">fit</span>.

(lens-numerical-methods-ch-28)=
##### 28 · Sequential DA

The state step by step: Kalman and ensemble filters.

$$
\gvect{\mu}_{x,t \mid t} = \gvect{\mu}_{x,t \mid t-1} + \mat{G}_t (\vect{y}_t - \mat{H} \gvect{\mu}_{x,t \mid t-1}) \text{ with } \mat{G}_t = \gmat{\Sigma}_{xy,t} \gmat{\Sigma}_{y,t}^{-1}
$$

where the gain $\mat{G}_t \in \mathbb{R}^{D_x \times D_y}$ weighs the forecast against the observation $\vect{y}_t$; an ensemble filter estimates the two covariances from members.

In the stack: `filterax`, `pyrox-ssm`. Shelf: <span class="gs-k gs-fit">fit</span>.

(lens-numerical-methods-group-parameters)=
#### C · The parameters

Propagating the parameters forward, then inverting for them.

(lens-numerical-methods-ch-29)=
##### 29 · Forward UQ, sensitivity

Propagate the uncertainty of the parameters through the model and rank which parameters matter.

$$
S_d = \frac{\mathbb{V}[\mathbb{E}[y \mid \theta_d]]}{\mathbb{V}[y]}
$$

where $y = f(\gvect{\theta})$ is a model output and $S_d$ the share of its variance that parameter $\theta_d$ explains on its own (the first-order Sobol index).

In the stack: `integrix.expect`, `kernellib`. Gap: Sobol indices, polynomial chaos. Shelf: <span class="gs-k gs-fit">fit</span>.

(lens-numerical-methods-ch-30)=
##### 30 · Calibration

Invert for the parameters: point estimates and posteriors.

$$
p(\gvect{\theta} \mid \vect{y}) \propto p(\vect{y} \mid \gvect{\theta}) p(\gvect{\theta})
$$

where $\gvect{\theta} \in \mathbb{R}^{D_\theta}$ are the model's parameters and $\vect{y} \in \mathbb{R}^{D_y}$ the observations; chapter 25 finds its mode, a sampler or a flow its shape.

In the stack: `argminax`, `pyrox`, `gauss_flows`. Shelf: <span class="gs-k gs-fit">fit</span>.

(lens-numerical-methods-numerical)=
### What the structure settles

- **Optimisation belongs in inferax.** With an inverse-problems part, argminax and optimistix sit beside data assimilation and calibration, where a reader of this lens looks for them.
- **Random fields, not spatial statistics.** Geostatistics is the spatial case (variograms, kriging), but the same object, a random function with a covariance, indexes time (state-space GPs), the sphere and graphs, parameters (emulators) and learned features. Naming the chapter by the object keeps one chapter for all of them, and is why the fit shelf appears in this lens as well as in scientific ML.
- **Time gets as much room as space.** Steppers, splitting and stochastic stepping are three chapters, and integrix already has a name for each: SSP and multistep schemes, IMEX and split-explicit, semi-Lagrangian. Only nonlinear SDE stepping is inherited from diffrax.
- **The quantity gets its own chapters.** Space and time are only two of a field's index sets, and its values have structure of their own: chapter 9 is the values (scales, variables, constraints), chapter 17 the other coordinates (spectral, angle, size), chapter 29 the parameters as a coordinate. Spectral and the quantity matter today, since the remote-sensing app runs on the spectral axis; angle and size arrive with scattering.
- **Solvers split at the grid.** A solver that needs only matrix–vector products and operator tags is linear algebra (chapter 2, gaussx); one that needs the grid or the boundary conditions belongs to the discretisation (chapter 23, gridax and spectraldiffx), which hands its operators to gaussx. The duplicate multigrid and capacitance solvers break this rule: the algorithm belongs in gaussx, and gridax should keep only the hierarchy it builds.
- **Space is ordered by the unknown.** Point values (finite differences), cell averages (finite volumes, which are discontinuous Galerkin of order zero), mode or basis coefficients (spectral, finite elements), moving points (particles). FD and FV share stencils on a uniform grid at second order, which is why they are often taught as one, but FV is the conservative, integral form. gridax is mostly FV that looks like FD, as C-grid ocean models are.
- **Analytic solutions are verification.** sympy's exact and manufactured solutions exist to check a discretisation, so they close Part II instead of sitting in the foundations.
- **Structure decides the method.** Each method in space needs a minimum structure: kernels, meshfree stencils and particles need only points; finite volumes and finite elements need cells; fixed stencils need a structured grid, and the FFT a uniform periodic one. Forgetting structure is free; adding it is regridding, and costs error. Time has the same levels, plus an arrow (chapter 18).
- **Probabilistic numerics is a column, not a chapter.** Each method marked P is its chapter's classical method with a prior: the same evaluations, conditioned rather than combined with fixed weights, so the answer carries its own error. Solving (2), integrating (4), differentiating (12), stepping (20) and optimising (25) each get one beside the classical method, and integration and differentiation are one conditioning with a different operator, an integral or a derivative.
- **The parts are the layers.** Foundations are Core, discretisation GeoNumerics, inverse problems inferax and pyrox. The applications that compose them are on [their own page](#app-application-stack).

(lens-numerical-methods-where-it-doesnt-fit)=
### Where it doesn't fit

- **[1]** **Finite elements have no home.** meshax as drawn is an unstructured finite-volume cell (ICON, MPAS), not FE. Yang needs FE for elasticity and porous flow; none of your five applications does. Ice-sheet models (ISSM, Elmer/Ice) would. **Proposed:** Say on the layer map that FE is out of scope, and revisit if a solid-earth or ice model joins GeoModels.
- **[2]** **Probabilistic numerics is mostly missing.** Of the six chapters with a probabilistic counterpart, two have one today: GP interpolation (pyrox-gp) and the Laplace posterior at a minimum (argminax). ODE filters have every piece in gaussx but nothing that joins them into a solver. Probabilistic linear solvers, Bayesian quadrature, probabilistic finite differences and Bayesian optimisation have no home. **Proposed:** [geostack#353](https://github.com/jejjohnson/geostack/pull/353) puts each beside its classical method, with no tier change: BayesCG in gaussx, Bayesian quadrature in integrix.expect, the ODE filter in integrix.march, Bayesian optimisation in argminax, probabilistic stencils in gridax.stencils. Quadrature and finite differences share one conditioning, through gaussx's `conditional`. Probabilistic PDE solvers and the method of lines (probabilistic stencils in space under the ODE filter in time) wait for a model that needs them.

(lens-numerical-methods-quadrivium)=
## Quadrivium: what a quantity is indexed by

The quadrivium, the medieval arts of number, as a mental model for the chapters rather than new names: a quantity alone, then with space, with time, and with both. The trivium half of the same picture, which groups the lenses, is on the [hub](#lens-five-lenses).

(fig-lens-numerical-methods-3)=
::::{div}
:class: gs-figure

<div class="gs-flow gs-nm-flow" aria-label="The quadrivium as a map of the chapters">
<div class="gs-flow-title">Quadrivium · the arts of number</div>
<div class="gs-step gs-step-describe"><span class="gs-name">Arithmetic</span><span class="gs-q">quantity alone</span><span class="gs-libs">ch. 1, 2, 4, 6, 9</span></div>
<div class="gs-split"><span class="gs-split-l"></span><span class="gs-split-r"></span></div>
<div class="gs-pair">
<div class="gs-step gs-step-physics"><span class="gs-name">Geometry</span><span class="gs-q">× space</span><span class="gs-libs">ch. 7, 10–16, 23</span></div>
<div class="gs-step gs-step-physics"><span class="gs-name">Music</span><span class="gs-q">× time</span><span class="gs-libs">ch. 5, 7, 17–22</span></div>
</div>
<div class="gs-join"><span class="gs-nm-head"></span></div>
<div class="gs-step gs-step-fit"><span class="gs-name">Astronomy</span><span class="gs-q">× space × time</span><span class="gs-libs">Part II joined · Part III, 25–30</span></div>
</div>

:::{div}
:class: gs-figcap
The fork and merge are the dimensional reading: geometry and music each add one axis to arithmetic, and astronomy needs both. Boethius cut it another way, discrete or continuous by at rest or in motion; the two readings agree on geometry and astronomy, and he placed music as number in ratio rather than in time. Frequency (chapter 19) is both readings at once: the tidal constituents are ratios of astronomical periods, which is where music hands over to astronomy.
:::
::::

| Index | Classical | Carrier | Chapters | Example |
|---|---|---|---|---|
| **Quantity alone** | **Arithmetic**: number in itself | a plain array, or a `DimArray` with no georeference | 1 Calculus · 2 Linear algebra · 4 Quadrature · 6 Probability · 9 Variables, scales, constraints | a constant (`geophysix`), a parameter $\gvect{\theta}$, an emission rate, a column total |
| **× space** | **Geometry**: number at rest in space | `GeoArray`, `GeoSwath`; a `CField` at one time | 7 Random fields over space · 10 Grids · 11–15 space discretisation · 20 Elliptic solves | bathymetry, a methane enhancement map, a steady streamfunction |
| **× time** | **Music**: number in time | a time series: `GeoPoints`, a `DimArray` with a time dim | 5 Transforms · 7 Random fields over time · 16 the spectral axis, frequency in the literal sense · 17–19 time stepping | tidal constituents (harmonic analysis, music in the literal sense), a flux-tower record, an ENSO index |
| **× space × time** | **Astronomy**: number in motion | a `CField` state that evolves; an xarray cube at L3 and L4 | Part II joined by the method of lines · Part III, 22–27 | an ocean state through an assimilation window; Gauss recovering the orbit of Ceres in 1801, the problem least squares was invented for |

(lens-numerical-methods-reading-it)=
### Reading it

- **The examples are datasets, not disciplines.** A discipline spans axes: seismology is waves in space and time, stratigraphy reads depth as time. A dataset has one index set, so it sits in one row.
- **Random fields sit in two rows.** Chapter 7 is one object over any index set, so it is geometry over space and music over time; over space and time together it is the prior of data assimilation.
- **Astronomy is where Part III began.** Least squares was invented to fit an orbit to a few observations, the first inverse problem; data assimilation is its descendant.

:::{admonition} Sources and status
:class: dropdown
Shelves as on the [Layer Map](../design/stack_layer_map.md) (geostack PR #331). "Inherited" marks libraries the stack uses but does not contribute to. meshax is a placeholder with no code yet. The curriculum takes X.-S. Yang, *Mathematical Modelling for Earth Sciences* (Dunedin Academic Press, 2008), as its starting point, with P. Hennig, M. A. Osborne and H. P. Kersting, *Probabilistic Numerics* (Cambridge University Press, 2022) for its probabilistic counterparts.
:::
