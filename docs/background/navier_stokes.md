---
title: 'Navier–Stokes, Nine Ways'
subtitle: "GeoStack · background · mathematical modelling · governing equations"
short_title: "Navier–Stokes, nine ways"
description: "The nine tiles are one law, Newton's second law for a fluid parcel, written under different assumptions, in different variables, frames and coordinates. Each card says what physically changed relative to its parent, and the tree continues down to shallow water and QG, the models somax runs. One Gulf Stream eddy puts numbers on every term."
label: bg-navier-stokes
date: "2026-12-08"
keywords: [Navier–Stokes, vorticity, rotating frame, shallow water, quasi-geostrophic, Gulf Stream]
numbering:
  equation: false
math:
  '\cu': '\textcolor{0A7A73}{\mathbf{u}}'
  '\cus': '\textcolor{0A7A73}{\mathbf{u}^{*}}'
  '\cuc': '\textcolor{0A7A73}{u_{#1}}'
  '\cw': '\textcolor{0A7A73}{w}'
  '\cpsi': '\textcolor{0A7A73}{\psi}'
  '\cU': '\textcolor{0A7A73}{U}'
  '\crho': '\textcolor{A35D0B}{\rho}'
  '\crhoz': '\textcolor{A35D0B}{\rho_0}'
  '\ch': '\textcolor{A35D0B}{h}'
  '\ceta': '\textcolor{A35D0B}{\eta}'
  '\cH': '\textcolor{A35D0B}{H}'
  '\cp': '\textcolor{6A47BE}{p}'
  '\cps': '\textcolor{6A47BE}{p^{*}}'
  '\cmu': '\textcolor{B4233C}{\mu}'
  '\cnu': '\textcolor{B4233C}{\nu}'
  '\ctau': '\textcolor{B4233C}{\boldsymbol{\tau}}'
  '\cRe': '\textcolor{B4233C}{\mathrm{Re}}'
  '\com': '\textcolor{1D5FB0}{\boldsymbol{\omega}}'
  '\cq': '\textcolor{1D5FB0}{q}'
  '\cOm': '\textcolor{3B7A1A}{\boldsymbol{\Omega}}'
  '\cOms': '\textcolor{3B7A1A}{\Omega}'
  '\cf': '\textcolor{3B7A1A}{f}'
  '\cfz': '\textcolor{3B7A1A}{f_0}'
  '\cbeta': '\textcolor{3B7A1A}{\beta}'
  '\cg': '\textcolor{7A5432}{g}'
  '\cfb': '\textcolor{7A5432}{\mathbf{f}}'
  '\cE': '\textcolor{AE2F7E}{E}'
---

+++ {"part": "abstract"}

The nine tiles are one law, Newton's second law for a fluid parcel, written under different assumptions, in different variables, frames and coordinates. Each card says what physically changed relative to its parent, and the tree continues down to shallow water and QG, the models somax runs. One Gulf Stream eddy puts numbers on every term. It is a worked page of the [mathematical modelling lens](#lens-mathematical-modelling): the governing equations its models start from.

+++

**Colour key.** Every symbol is coloured by what it is:

- $\cu$, $\cpsi$ velocity
- $\crho$, $\ch$, $\ceta$ mass / thickness
- $\cp$ pressure
- $\cmu$, $\cnu$, $\ctau$ friction
- $\com$, $\cq$ spin
- $\cOms$, $\cf$, $\cbeta$ Earth's rotation
- $\cg$ gravity
- $\cE$ energy

:::{important} TL;DR

- **Compressible NS** is the parent: mass and momentum for a fluid whose density can change. It is not closed until you say what the stress is and add energy and an equation of state.
- **Newtonian form** closes the stress, and the **conservative form** packs mass, momentum and energy into one flux divergence, which is what a finite-volume code like finitevolX discretises.
- **Incompressible NS** drops sound waves: density is constant, continuity becomes the constraint ∇·u = 0, and pressure becomes whatever field enforces it. The constant-ρ,μ tile is the same equation multiplied by ρ.
- **Dimensionless**, **vorticity**, **rotating** and **cylindrical** forms change the bookkeeping, not the physics.
- **Shallow water** (card 10) is the rotating frame for a thin, hydrostatic layer: pressure becomes g×surface height. **QG** (card 11) is shallow water at small Rossby number, one potential vorticity field.
- **The CAPTCHA has no correct square.** None of these has a general closed-form solution for arbitrary 3D flow.
:::

## The family tree

Read top to bottom. Each link names the assumption or change of variables that produces the next box. Tap a box to jump to its card. Amber boxes are the models in your stack.

**[1 · Compressible NS](#bg-navier-stokes-f1)** · mass + momentum, stress left open

*↓ close the stress: Newtonian fluid, zero bulk viscosity*

**[2 · Newtonian form (Stokes' hypothesis)](#bg-navier-stokes-f2)** · $\ctau$ written in terms of $\nabla\cu$

*↓ add energy, stack into one state vector*

**[3 · Conservative form](#bg-navier-stokes-f3)** · $\partial_t \vect{U} + \nabla\cdot\text{flux} = 0$

*⑂ Branch from 1–2: assume Mach ≪ 1, density constant*

**[4 · Incompressible NS](#bg-navier-stokes-f4)** · $\nabla\cdot\cu=0$; pressure is a constraint

*↓ multiply by $\crho$; same equation*

**[5 · Vector form, constant $\crho,\cmu$](#bg-navier-stokes-f5)** · engineering notation of 4

*↓ scale by $\cU, L$: one number left*

**[6 · Dimensionless form](#bg-navier-stokes-f6)** · only $\cRe$ survives

*↓ take the curl: pressure disappears*

**[7 · Vorticity transport](#bg-navier-stokes-f7)** · spin is advected, stretched, diffused

*↓ observe from the rotating Earth*

**[8 · Rotating frame](#bg-navier-stokes-f8)** · Coriolis + centrifugal

*↓ change coordinates*

**[9 · Cylindrical coordinates](#bg-navier-stokes-f9)** · curvature terms from rotating unit vectors

*⑂ Branch from 8: thin layer, hydrostatic, Boussinesq*

**[10 · Shallow water (somax SWM)](#bg-navier-stokes-f10)** · $\ch, \cu$ on a 2D plane; $\cp\to\cg\ceta$

*↓ Rossby ≪ 1: slave velocity to geostrophic balance*

**[11 · Quasi-geostrophic (somax QG)](#bg-navier-stokes-f11)** · one field $\cq$, gravity waves filtered

## Symbols and the running example

Positions are $\vect{x}\in\mathbb{R}^3$ and time is $t$. Every field below is a function of $(\vect{x},t)$. Symbols left in black are bookkeeping (state vectors, fluxes, scales) rather than physical quantities.

| symbol | meaning | role | unit |
|---|---|---|---|
| $\cu=(\cuc{x},\cuc{y},\cuc{z})$ | velocity | velocity | m s⁻¹ |
| $\cpsi$ | streamfunction, $\cu=\hat{\vect{z}}\times\nabla\cpsi$ (2D) | velocity | m² s⁻¹ |
| $\crho$, $\crhoz$ | density; constant reference density | mass | kg m⁻³ |
| $\ch$, $\cH$, $\ceta$ | layer thickness, rest depth, surface height $\ceta=\ch-\cH$ | mass | m |
| $\cp$ | pressure | pressure | Pa |
| $\ctau$ | viscous stress tensor | friction | Pa |
| $\cmu$, $\cnu=\cmu/\crho$ | dynamic, kinematic viscosity | friction | Pa s, m² s⁻¹ |
| $\com=\nabla\times\cu$, $\cq$ | vorticity; potential vorticity | spin | s⁻¹ |
| $\cOm$, $\cf=2\cOms\sin\varphi$, $\cbeta=\partial_y\cf$ | Earth's rotation; Coriolis parameter; its northward gradient | rotation | s⁻¹, s⁻¹, m⁻¹ s⁻¹ |
| $\cg$, $\cfb$ | gravity; body force per unit mass | gravity | m s⁻² |
| $\cE$ | total energy per unit mass | energy | J kg⁻¹ |
| $\vect{r}$, $\cU$, $L$ | position from the axis; velocity and length scales | — | m, m s⁻¹, m |

:::{note} Running example · A Gulf Stream eddy near 40°N

The E4 box from the SSH state-estimation pages: a mesoscale eddy shed from the Gulf Stream, the kind of flow a somax QG or shallow-water model emulates.

|  |  |  |  |
|---|---|---|---|
| velocity scale | $\cU$ | 1 | m s⁻¹ |
| length scale | $L$ | 100 | km |
| Coriolis parameter | $\cfz$ | 9.4 × 10⁻⁵ | s⁻¹ |
| Earth rotation rate | $\cOms$ | 7.29 × 10⁻⁵ | s⁻¹ |
| molecular viscosity, seawater | $\cnu$ | 10⁻⁶ | m² s⁻¹ |
| speed of sound, seawater | $c$ | 1 500 | m s⁻¹ |
| reduced gravity, upper layer | $\cg'$ | 0.02 | m s⁻² |
| upper-layer depth | $\cH$ | 500 | m |
:::

## Every term is an acceleration

:::{prf:definition}

Divide any momentum equation by density and every term has units of acceleration, m s⁻². Read left to right, a momentum equation says: the parcel's velocity changes (local change + carried along by the flow) because pressure pushes it, friction drags it, gravity pulls it and, in a rotating frame, Earth's rotation deflects it. The forms below differ only in which of these terms appear and how they are written.
:::

:::{admonition} Scale check · Size of each term for the eddy
:class: note

| Expression | Check |
|---|---|
| advection $(\cu\cdot\nabla)\cu\sim\cU^2/L$ | 1² / 10⁵ → 1.0 × 10⁻⁵ m s⁻² |
| Coriolis $2\cOm\times\cu\sim\cfz\cU$ | 9.4 × 10⁻⁵ · 1 → 9.4 × 10⁻⁵ m s⁻² |
| pressure $\nabla\cp/\crhoz$ | balances Coriolis → ≈ 9.4 × 10⁻⁵ m s⁻² |
| viscosity $\cnu\nabla^2\cu\sim\cnu\cU/L^2$ | 10⁻⁶ / 10¹⁰ → 1.0 × 10⁻¹⁶ m s⁻² |
| centrifugal $\cOms^2 R_{\oplus}$ | (7.29 × 10⁻⁵)² · 6.37 × 10⁶ → 3.4 × 10⁻² m s⁻² |
| $\mathrm{Ro}=\cU/(\cfz L)$, $\cRe=\cU L/\cnu$, $\mathrm{Ma}=\cU/c$ | ✓ Ro ≈ 0.11, Re = 10¹¹, Ma ≈ 7 × 10⁻⁴ |
:::

Those three numbers already decide which tiles matter for the eddy: Mach tiny, so incompressible (4); Rossby small, so the rotating frame (8) and the geostrophic balance it contains, which leads to shallow water (10) and QG (11); Reynolds enormous, so molecular viscosity is irrelevant at the resolved scale (6). The centrifugal term is the largest of all, yet it never moves the eddy, as card 8 explains.

## The nine forms

(bg-navier-stokes-f1)=
### 1 · Compressible Navier–Stokes (parent)

$$
\frac{\partial\crho}{\partial t}+\nabla\cdot(\crho\cu)=0
$$

$$
\frac{\partial(\crho\cu)}{\partial t}+\nabla\cdot(\crho\cu\otimes\cu)=-\nabla\cp+\nabla\cdot\ctau
$$

Physically
: Mass is conserved, and momentum per volume changes only through what flows across a surface: momentum carried in ($\crho\cu\otimes\cu$), pressure pushing, and friction ($\ctau$). Density may change, so sound waves exist.

Assumes
: Only that the fluid is a continuum.

Missing
: An expression for $\ctau$, an energy equation, and an equation of state linking $\cp$ to $\crho$ and temperature. As written, it has more unknowns than equations.

(bg-navier-stokes-f2)=
### 2 · Newtonian form (Stokes' hypothesis) (closes τ)

$$
\frac{\partial(\crho\cu)}{\partial t}+\nabla\cdot(\crho\cu\otimes\cu)=-\nabla\cp+\nabla\cdot\ctau+\crho\cfb
$$

$$
\ctau=\cmu(\nabla\cu+\nabla\cu^{\top}-\frac{2}{3}(\nabla\cdot\cu)\mat{I})
$$

Physically
: Friction is proportional to how fast neighbouring parcels deform relative to each other (the symmetric strain rate). The $-\frac{2}{3}$ term removes the part that is pure volume change, so a uniformly expanding gas feels no viscous pressure. That is Stokes' hypothesis: zero bulk viscosity.

Assumes
: Linear stress–strain law (water, air: yes; mud, ice sheets, blood: no). Glen's flow law for ice replaces exactly the $\ctau$ line.

Adds
: $\crho\cfb$, the body force; for geophysical flows, gravity. Not the same $f$ as the green Coriolis $\cf$.

(bg-navier-stokes-f3)=
### 3 · Conservative form (one flux divergence)

$$
\frac{\partial\vect{U}}{\partial t}+\nabla\cdot\mat{F}_c(\vect{U})-\nabla\cdot\mat{F}_v(\vect{U},\nabla\vect{U})=0
$$

$$
\vect{U}=(\crho, \crho\cu, \crho\cE)^{\top}
$$

Physically
: Mass, momentum and energy are stacked into one state $\vect{U}$. Each changes only by an inviscid flux $\mat{F}_c$ (carried by the flow, plus pressure work) and a viscous flux $\mat{F}_v$ (friction and heat conduction) through cell faces.

Why it matters
: It is the only tile that is a closed compressible system (with an equation of state). Integrate over a cell and the divergence becomes face fluxes, so what leaves one cell enters its neighbour exactly. That is the finite-volume idea behind finitevolX, and it is why shocks land in the right place.

(bg-navier-stokes-f4)=
### 4 · Incompressible Navier–Stokes (ρ = const)

$$
\nabla\cdot\cu=0
$$

$$
\frac{\partial\cu}{\partial t}+(\cu\cdot\nabla)\cu=-\frac{1}{\crhoz}\nabla\cp+\cnu\nabla^2\cu
$$

Physically
: Volume is conserved: whatever flows into a box flows out. Sound waves are gone. Pressure stops being a thermodynamic variable and becomes a Lagrange multiplier, whatever field keeps $\nabla\cdot\cu=0$; it is found by solving a Poisson equation every step.

Assumes
: $\mathrm{Ma}\ll 1$ and small density changes. With $\nabla\cdot\cu=0$, the Newtonian stress of card 2 collapses to $\cnu\nabla^2\cu$.

(bg-navier-stokes-f5)=
### 5 · Vector form, constant ρ and μ (same as 4)

$$
\crho(\frac{\partial\cu}{\partial t}+(\cu\cdot\nabla)\cu)=-\nabla\cp+\cmu\nabla^2\cu
$$

Physically
: Card 4 multiplied by $\crho$: mass × acceleration of a parcel (left) equals pressure force plus viscous force per volume (right). The bracket is the material derivative $D\cu/Dt$, the acceleration you would feel riding the parcel.

(bg-navier-stokes-f6)=
### 6 · Dimensionless form (units scaled out)

Scales

$$
\vect{x}^{*}=\frac{\vect{x}}{L}
$$

$$
\cus=\frac{\cu}{\cU}
$$

$$
t^{*}=\frac{t\cU}{L}
$$

$$
\cps=\frac{\cp}{\crhoz\cU^2}
$$

Equation

$$
\frac{\partial\cus}{\partial t^{*}}+(\cus\cdot\nabla^{*})\cus=-\nabla^{*}\cps+\frac{1}{\cRe}\nabla^{*2}\cus
$$

Physically
: Measure lengths in eddy sizes and times in turnover times. Then every incompressible flow with the same $\cRe=\cU L/\cnu$ and geometry is the same flow. $\cRe$ is inertia over friction: small means syrup, large means turbulence.

Note
: Add rotation and stratification and two more numbers appear, Rossby and Froude. They are what make geophysical flows different from pipe flow.

(bg-navier-stokes-f7)=
### 7 · Vorticity transport (curl taken)

$$
\com=\nabla\times\cu
$$

$$
\frac{\partial\com}{\partial t}+(\cu\cdot\nabla)\com=(\com\cdot\nabla)\cu+\cnu\nabla^2\com
$$

Physically
: Track spin instead of velocity. Taking the curl kills the pressure gradient (curl of a gradient is zero), so pressure drops out entirely. Spin is carried with the flow, diffused by viscosity, and changed by one new term: vortex stretching $(\com\cdot\nabla)\cu$. A vortex tube that is stretched gets thinner and spins faster, like a skater pulling in their arms.

In 2D
: Vorticity points out of the plane and the flow has no gradient along it, so stretching vanishes. Vorticity is then just advected and diffused, which is why 2D turbulence conserves enstrophy and sends energy to large scales. spectraldiffx's barotropic vorticity model, $\partial_t\cq=-J(\cpsi,\cq)-\cnu(-\nabla^2)^2\cq$, is this card in 2D.

(bg-navier-stokes-f8)=
### 8 · Rotating frame (Earth's frame)

$$
\frac{\partial\cu}{\partial t}+(\cu\cdot\nabla)\cu+2\cOm\times\cu=-\frac{1}{\crhoz}\nabla\cp+\cnu\nabla^2\cu-\cOm\times(\cOm\times\vect{r})
$$

Physically
: Same physics, seen from a spinning platform. Two apparent forces appear, both green. Coriolis $2\cOm\times\cu$ deflects moving parcels sideways (right in the northern hemisphere) and does no work. Centrifugal $-\cOm\times(\cOm\times\vect{r})$ depends only on position, so it is a gradient and is absorbed into gravity as an effective geopotential.

(bg-navier-stokes-f9)=
### 9 · Cylindrical coordinates, radial momentum (new coordinates)

$$
\crho(\frac{\partial\cuc{r}}{\partial t}+\cuc{r}\frac{\partial\cuc{r}}{\partial r}+\frac{\cuc{\theta}}{r}\frac{\partial\cuc{r}}{\partial\theta}+\cuc{z}\frac{\partial\cuc{r}}{\partial z}-\frac{\cuc{\theta}^2}{r})=-\frac{\partial\cp}{\partial r}+\cmu(\nabla^2\cuc{r}-\frac{\cuc{r}}{r^2}-\frac{2}{r^2}\frac{\partial\cuc{\theta}}{\partial\theta})
$$

Physically
: Card 5, radial component only. The extra terms come from the unit vectors turning as you move around the axis. $-\cuc{\theta}^2/r$ is the centripetal acceleration of a parcel going round a circle: to stay on the circle it needs an inward pressure gradient. This is the cyclostrophic and gradient-wind balance of hurricanes and tight eddies.

## Down to your models

The CAPTCHA stops at card 9. somax does not solve any of those tiles directly; it solves two reductions of card 8 that keep rotation and drop everything the eddy does not need.

(bg-navier-stokes-f10)=
### 10 · Rotating shallow water (somax SWM) (thin hydrostatic layer)

Nonlinear

$$
\frac{\partial\ch}{\partial t}+\nabla\cdot(\ch\cu)=0
$$

$$
\frac{\partial\cu}{\partial t}+(\cu\cdot\nabla)\cu+\cf\hat{\vect{z}}\times\cu=-\cg\nabla\ceta+\cnu\nabla^2\cu
$$

Linear (LinearSWM2DTermModel)

$$
\frac{\partial\ceta}{\partial t}=-\cH\nabla\cdot\cu
$$

$$
\frac{\partial\cu}{\partial t}+\cfz\hat{\vect{z}}\times\cu=-\cg\nabla\ceta
$$

From card 8
: Three assumptions. The layer is much wider than it is deep, so vertical acceleration is negligible and pressure is hydrostatic: $\cp=\crhoz\cg(\ceta-z)$, hence $\nabla\cp/\crhoz=\cg\nabla\ceta$. The horizontal velocity is the same at every depth in the layer. And only the local vertical component of rotation survives, $\cf=2\cOms\sin\varphi$.

Physically
: Pressure has turned into gravity × surface height: water runs downhill off a bump. The first line is card 1's mass equation integrated over depth, with thickness $\ch$ playing the role of density, so it is in flux form and finitevolX can conserve it exactly on the C-grid. Two things move: gravity waves at $c=\sqrt{\cg\cH}$, and slow rotating eddies. The deformation radius $L_d=c/\cfz$ is where they meet.

(bg-navier-stokes-f11)=
### 11 · Quasi-geostrophic (somax QG) (Ro ≪ 1)

$$
\cpsi=\frac{\cg\ceta}{\cfz}
$$

$$
\cu=\hat{\vect{z}}\times\nabla\cpsi
$$

$$
\cq=\nabla^2\cpsi+\cbeta y-\frac{\cpsi}{L_d^2}
$$

$$
\frac{\partial\cq}{\partial t}+J(\cpsi,\cq)=\cnu\nabla^4\cpsi
$$

From card 10
: Expand in Rossby number. At leading order the flow is geostrophic, so velocity is just the rotated gradient of sea-surface height, written as the streamfunction $\cpsi$. The next order gives one conserved quantity, potential vorticity $\cq$.

Physically
: $\cq$ has three parts: the eddy's own spin $\nabla^2\cpsi$; the planetary spin $\cbeta y$, which grows northward; and vortex stretching $-\cpsi/L_d^2$, the thickness change of the layer (card 7's stretching term). The flow just carries $\cq$ around ($J$ is advection by $\cpsi$). Gravity waves are gone, so the time step is set by the eddies.

Limit
: Let $L_d\to\infty$ and $\cbeta\to 0$ and you are back at card 7 in 2D: the barotropic vorticity model in spectraldiffx.

## So which squares?

**None of them.**

No tile has a general closed-form solution for arbitrary 3D flow. Rewriting in conservative, dimensionless, vorticity, rotating or cylindrical form changes the bookkeeping, never the nonlinearity $(\cu\cdot\nabla)\cu$ that makes the problem hard. For 3D incompressible NS it is not even known whether smooth solutions exist for all time.

Exact solutions exist only for special flows where the nonlinear term vanishes or simplifies: Couette and Poiseuille flow, Stokes' first problem, the decaying Taylor–Green vortex, the Burgers vortex, and, in the rotating frame, the Ekman spiral. Linear shallow water (card 10, second block) is the first rung where general solutions exist, as sums of Poincaré and Kelvin waves. The CAPTCHA requires at least one box, so it cannot be passed by a correct answer.

## Where your stack sits

```{code-block} text
# card → reduction → where it lives
1 compressible NS
│   # Ma ≪ 1, Boussinesq: ρ = ρ₀ + ρ′, ρ′ only in gravity
▼
4 incompressible NS             u: [Nz, Ny, Nx, 3]  m s⁻¹
│   # + 2Ω × u  (card 8)
▼
8 rotating frame
│   # hydrostatic, thin layer: ∇p/ρ₀ → g∇η
▼
10 shallow water (somax SWM)    h, u, v: [Ny, Nx]  m, m s⁻¹
│   # Ro ≪ 1:  u = ẑ × ∇ψ,  q = ∇²ψ + βy − ψ/L_d²
▼
11 QG (somax QG)                q: [Ny, Nx]  s⁻¹
│   # L_d → ∞, β = 0  (card 7 in 2D)
▼
barotropic vorticity (spectraldiffx, somax)   q̂: [Ny, Nx/2+1]  s⁻¹

# card 3 (flux form) is how finitevolX discretises every rung above.
```

---

Numbers: E4 running example (f₀ = 9.4 × 10⁻⁵ s⁻¹, i.e. φ ≈ 40°N; β ≈ 1.75 × 10⁻¹¹ m⁻¹ s⁻¹; L_d ≈ 30 km), U = 1 m s⁻¹, L = 100 km, ν = 10⁻⁶ m² s⁻¹, c = 1 500 m s⁻¹, g′ = 0.02 m s⁻², H = 500 m. Exact-solution list after Drazin & Riley, *The Navier–Stokes Equations: A Classification of Flows and Exact Solutions* (2006); existence problem: Fefferman, Clay Mathematics Institute (2000); shallow water and QG after Vallis, *Atmospheric and Oceanic Fluid Dynamics* (2017), ch. 3 and 5.

:::{admonition} Sources and status
:class: dropdown

From the artifact "Navier–Stokes, Nine Ways", a GeoStack explainer of the governing equations, converted on 8 December 2026.

Every section of the page is here, in its order. Changed in conversion: the colour-coded symbols keep their colours through page macros; the family tree of boxes is a list of linked cards; each form's notes are a definition list; the maths, rendered in the browser by MathJax, is MyST maths.

Not linked, because their pages are not on this site: nothing.
:::
