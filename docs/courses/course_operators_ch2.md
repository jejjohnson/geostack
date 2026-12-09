---
title: "Local operators: a plume from five neighbours"
subtitle: "GeoStack · Operators · chapter 2, built · 9 December 2026"
short_title: "2 · Differential operators, built"
description: "The third built chapter of the Operators course. It takes the chapter card for differential operators and builds plume transport from them: the advection–diffusion equation, the stencils that stand for its derivatives on a grid, what those stencils keep and what they add, the largest step and the boundary, with a notebook that runs on gridax and checks the stencils against autodiff."
label: "course-operators-ch2-built"
date: "2026-12-09"
keywords: ["operators", "advection", "diffusion", "stencil", "finite volume", "plume", "methane"]
numbering:
  figure: true
  table: true
  equation: true
  code: true
---

+++ {"part": "abstract"}

The third built chapter of the [Operators](#course-operators) course.
It takes the chapter card for [differential operators](#course-operators-ch2) and builds plume transport from them: the advection–diffusion equation, the stencils that stand for its derivatives on a grid, what those stencils keep and what they add, the largest step and the boundary, with a notebook that runs on gridax and checks the stencils against autodiff.

+++

:::{important} TL;DR
- **A differential operator is a rule about neighbours.** On a grid, plume transport reads five cells to update one.
- **Local forward, non-local backward.** The matrix of the rule is 0.2 % full. Its inverse, which is the plume operator of chapter 0, is 28 % full.
- **A stencil has an order, and you can measure it.** Against autodiff, the four schemes here came out at 1.00, 1.99, 2.99 and 2.00.
- **A stencil also adds physics nobody asked for.** With the wind at 45° to the grid, first-order upwind made the plume 259 m wide where the equation says 150 m.
- **The step and the boundary are part of the operator.** One second past the limit the run grew by 10 % a step. With a wrap-around boundary the grid held six times the methane it should.
- **Everything here was run**, on a two-dimensional model, with gridax 0.3.4 and functax 0.0.18.
:::

(course-operators-ch2-built-where)=
## Where the chapter sits

[Chapter 0](#course-operators-ch0-built) took the plume operator as a formula: a source goes in, a Gaussian plume comes out.
This chapter builds the same operator from the rule underneath it, which only ever looks next door.

```text
source rate
   │  transport by the air      ← this chapter
   ▼
column mass
   │  seen by the satellite
   ▼
hyperspectral scene
```

It serves stage 3 (air) of the course's running example.
In the [knowledge base](#design-knowledge-base) the verb is *forecast*, a kind of simulation, and the entry is `model_trajectory`: the states a model passes through.
That entry says nothing of what one step is made of, and this chapter is about exactly that.

The chapter card lists more than this page builds.
The curl, the Laplace–Beltrami operator on the sphere, curvilinear metrics, spectral and finite-element methods are on the card and are not built here.

(course-operators-ch2-built-problem)=
## The problem: what the air does to methane

Methane leaves a source and the air does two things to it: the wind carries it, and turbulence spreads it.
We want the column mass everywhere, at every time, from those two rules and the source.

The symbols of this chapter, each with its shape and units:

$c(\vect{s}, t)$ and $\vect{c} \in \mathbb{R}^{N_c}$
: The column mass at position $\vect{s}$ and time $t$, in kg/m², and its values in the $N_c = 2{,}500$ cells of a grid.

$\vect{u} = (u, v) \in \mathbb{R}^2$ and $U$
: The wind, in m/s, and its speed.

$K$, a scalar
: The diffusivity that stands for turbulence, in m²/s.

$q(\vect{s})$ and $Q$
: The source, in kg/m² per second, and its rate in kg/s: $q$ is $Q$ over the area of the cell that holds the source.

$h$ and $\Delta t$
: The side of a cell, in m, and the time step, in s.

$\mat{L} \in \mathbb{R}^{N_c \times N_c}$
: The matrix of the discrete transport operator, in 1/s.

$\mat{B} \in \mathbb{R}^{N_e \times N_c}$
: The incidence matrix of the grid: one row for each of the $N_e$ pairs of neighbouring cells, with $-1$ and $+1$.

$w$ and $d$
: The width of the plume across the wind and the distance downwind, in m.

(course-operators-ch2-built-equation)=
## The equation

Take any patch of ground.
The methane above it changes for three reasons only: what the wind carries through its edge, what turbulence spreads through its edge, and what a source inside it adds.
Written for a patch shrunk to a point, that budget is the advection–diffusion equation:

$$
\frac{\partial c}{\partial t} + \nabla \cdot (\vect{u} c) = \nabla \cdot (K \nabla c) + q
$$ (eq-course-operators-ch2-built-pde)

Three differential operators are in it.
The **gradient** $\nabla c$ points up the slope of $c$.
The **divergence** $\nabla \cdot$ of a flux says how much more leaves a point than arrives.
Together they give the **Laplacian**, $\nabla \cdot \nabla c = \nabla^2 c$, which compares a point with the average of its surroundings.

Each is *local*: its value at a point depends on $c$ in as small a neighbourhood of the point as we like.
That is the property this chapter adds to the label of [chapter 0](#course-operators-ch0-built).

:::{prf:assumption} Two dimensions
:label: asm-course-operators-ch2-built-column
The equation is written for the column mass, with one wind and one diffusivity standing for the whole depth of the plume.
:::

:::{prf:assumption} Uniform wind and diffusivity
:label: asm-course-operators-ch2-built-uniform
$\vect{u}$ and $K$ are the same everywhere and do not change in time.
:::

With [](#asm-course-operators-ch2-built-uniform) the wind has no divergence, and $\nabla \cdot (\vect{u} c) = \vect{u} \cdot \nabla c$.
The left side of [](#eq-course-operators-ch2-built-pde) is then the rate of change seen by someone moving with the air, the material derivative.

For a steady source, with no spreading along the wind, [](#eq-course-operators-ch2-built-pde) has the Gaussian plume as its steady solution:

$$
c = \frac{Q}{U \sqrt{2\pi} w} \exp\left(-\frac{y_c^2}{2 w^2}\right)
$$ (eq-course-operators-ch2-built-plume)

$$
w^2 = \frac{2 K d}{U}
$$ (eq-course-operators-ch2-built-width)

with $y_c$ the distance across the wind, in m.
The air takes $d / U$ seconds to reach the distance $d$, and diffusion spreads a variance of $2K$ per second.
This is the formula the stencils will be held against.

(course-operators-ch2-built-stencil)=
## From derivative to stencil

A grid holds one number per cell, so a derivative has to become a combination of neighbours: a stencil.

### Differences

For the wind along the first axis, the simplest stencil for $\partial c / \partial x$ looks upwind, to where the air comes from:

$$
\frac{c_i - c_{i-1}}{h} = \frac{\partial c}{\partial x} - \frac{h}{2} \frac{\partial^2 c}{\partial x^2} + \mathcal{O}(h^2)
$$ (eq-course-operators-ch2-built-upwind)

The right side is a Taylor expansion of $c_{i-1}$ about cell $i$.
The error is proportional to $h$, so the stencil is of first order: halve the cells and the error halves.

The centred difference reads both neighbours, and its first error term cancels:

$$
\frac{c_{i+1} - c_{i-1}}{2h} = \frac{\partial c}{\partial x} + \mathcal{O}(h^2)
$$ (eq-course-operators-ch2-built-centred)

For the Laplacian, the standard stencil reads the four neighbours of a cell:

$$
\frac{c_{i+1,j} + c_{i-1,j} + c_{i,j+1} + c_{i,j-1} - 4 c_{i,j}}{h^2} = \nabla^2 c + \mathcal{O}(h^2)
$$ (eq-course-operators-ch2-built-laplacian)

### What the error term is

:::{prf:theorem} Upwind advection diffuses
:label: thm-course-operators-ch2-built-modified
To first order in $h$, advection by the upwind stencil [](#eq-course-operators-ch2-built-upwind) solves the equation with an extra diffusivity along each axis,

$$
K_\text{num} = \frac{\vert u \vert h}{2}
$$ (eq-course-operators-ch2-built-knum)

with $u$ the component of the wind along that axis.
:::

:::{prf:proof}
Multiply [](#eq-course-operators-ch2-built-upwind) by $-u$, for $u > 0$.
The stencil's advection is $-u \partial c / \partial x + (u h / 2) \partial^2 c / \partial x^2$, and the second term has the form of a diffusion with diffusivity $u h / 2$.
For $u < 0$ the upwind neighbour is on the other side and the sign of both $u$ and the error term change, which gives $\vert u \vert$.
:::

The error of a stencil is a term of an equation, and the scheme solves that equation faithfully.
Here $U h / 2$ is 120 m²/s, more than the 45 m²/s of the turbulence the model was meant to have.

### Fluxes through faces

There is a second way to arrive at a stencil, and it is the one gridax takes.
Keep the budget of the patch, and let the patch be a cell: its methane changes by what crosses its four faces.

:::{prf:theorem} What leaves one cell enters the next
:label: thm-course-operators-ch2-built-conservation
If the tendency of every cell is the sum of the fluxes through its faces, and two cells that share a face use the same flux for it, then the total over the grid changes only by the fluxes through the boundary and by the source.
:::

:::{prf:proof}
Add the tendencies of all cells.
Each inner face appears twice, once leaving a cell and once entering its neighbour, with opposite signs.
Only the faces on the boundary and the source remain.
:::

A scheme built this way is called a finite-volume scheme, and it keeps the mass budget to rounding whatever its order.
The order then lies in how the value at a face is found from the cells around it: the upwind cell (order 1), the mean of the two (order 2), or a wider upwind-biased combination (order 3).

### The matrix, and its inverse

The tendency is linear in $\vect{c}$, so on the grid it is a matrix:

$$
\frac{\mathrm{d}\vect{c}}{\mathrm{d}t} = \mat{L} \vect{c} + \vect{q}
$$ (eq-course-operators-ch2-built-ode)

Each row of $\mat{L}$ has five entries that are not zero.
A steady plume has no tendency, so it solves

$$
\mat{L} \vect{c} = -\vect{q}
$$ (eq-course-operators-ch2-built-steady)

and the plume operator of [chapter 0](#course-operators-ch0-built) is $-\mat{L}^{-1}$, with the cell area to turn a rate into a source.
The rule is local, and its inverse is not: one source reaches every cell downwind.

### The step

Stepping [](#eq-course-operators-ch2-built-ode) forward by the simplest rule, $\vect{c}^{n+1} = \vect{c}^n + \Delta t (\mat{L} \vect{c}^n + \vect{q})$, multiplies every pattern in $\vect{c}$ by a factor at each step.
The pattern that fares worst is the checkerboard, which changes sign from each cell to the next.
On it the upwind difference is $2c / h$ and the Laplacian is $-8c / h^2$, so its factor is

$$
g = 1 - \Delta t \left(\frac{2U}{h} + \frac{8K}{h^2}\right)
$$ (eq-course-operators-ch2-built-factor)

and the run stays bounded only while $\vert g \vert \le 1$:

$$
\Delta t \le \frac{1}{U / h + 4K / h^2}
$$ (eq-course-operators-ch2-built-limit)

Halving the cells more than halves the step: the diffusion term asks for a quarter.

(course-operators-ch2-built-identities)=
## Identities a scheme should keep

The continuous operators obey identities, and a discrete scheme keeps some and breaks others.
Three are checked in the run.

**The divergence of the gradient is the Laplacian.**
On a staggered grid the gradient lives on the faces and the divergence brings it back to the cells, and the two compose to exactly [](#eq-course-operators-ch2-built-laplacian).

**A Laplacian should see every pattern but the constant.**
Applying the centred difference [](#eq-course-operators-ch2-built-centred) twice also gives a second-order Laplacian, one that reads cells two away.
It cannot see a checkerboard: it returns zero on it, so nothing damps that pattern.

**The grid is a graph.**
Let the cells be nodes and each pair of neighbours an edge.
The incidence matrix $\mat{B}$ takes differences along edges, which is the gradient, and $\mat{B}^\top$ adds up what arrives at a node, which is minus the divergence.
The Laplacian with closed walls is then

$$
\nabla^2 \approx -\frac{1}{h^2} \mat{B}^\top \mat{B}
$$ (eq-course-operators-ch2-built-graph)

and nothing in this formula needs the nodes to sit on a grid.

(course-operators-ch2-built-names)=
## The names, and what they hide

The knowledge base has one entry for stepping a model, and its name says nothing of stencils, steps or boundaries.
The block below is generated from the entry, so it cannot drift from it.

```{include} shared/kb/model_trajectory.md
```

(course-operators-ch2-built-build)=
## Build

::::{exercise} Build
:label: course-operators-ch2-built-build-step
:nonumber:
Write the tendency of advection–diffusion with gridax, check its stencils against autodiff, and find the steady plume both by a solve and by stepping.
::::

::::{solution} course-operators-ch2-built-build-step
:class: dropdown
The symbols are those of [the problem](#course-operators-ch2-built-problem).
The notebook runs these lines, with array conversions added, at the pins in the Sources box.

```{code-block} python
:caption: Advection–diffusion from local operators, its matrix and its steady state.
:label: code-course-operators-ch2-built-build

# Shapes: N × N = 50 × 50 cells of h = 60 m; N_c = 2,500; arrays carry one ghost ring

# today (gridax)
grid = gridax.CartesianCGrid2D.from_interior(cells, cells, side, side)

# today (gridax)
# c = 0 on the upwind face, zero gradient on the other three
inflow = (gridax.Dirichlet(0.0), gridax.Outflow())
boundary = gridax.BC(x=inflow, y=gridax.Outflow())


def tendency(column):
    # today (gridax)
    # the ghost ring holds the boundary condition
    # (N+2, N+2) → (N+2, N+2)
    column = gridax.fill_ghosts(column, grid, boundary)
    # today (gridax)
    # −∇·(u c), face values from the upwind cell   [kg m⁻² s⁻¹]
    # (N+2, N+2) → (N+2, N+2)
    advection = gridax.advect(column, u, v, grid, scheme=Upwind(1), bc=boundary)
    # today (gridax)
    # ∇·(K ∇c)   [kg m⁻² s⁻¹]
    # (N+2, N+2) → (N+2, N+2)
    diffusion = gridax.diffuse(column, grid, kappa=diffusivity, wall="open")
    return advection + diffusion


# today (functax)
# K ∇²c at one point by autodiff, to hold the stencil against   [kg m⁻² s⁻¹]
# (2,) → ()
exact = diffusivity * laplacian(test_field)(point)

# user
# L = ∂(tendency) / ∂c on the interior cells   [s⁻¹]
# (N_c,) → (N_c, N_c)
matrix = jax.jacfwd(flat_tendency)(jnp.zeros(num_cells))

# today (lineax)
# L c = −q   [kg m⁻²]
# (N_c, N_c), (N_c,) → (N_c,)
steady = lx.linear_solve(lx.MatrixLinearOperator(matrix), -source).value


# cⁿ⁺¹ = cⁿ + Δt (L cⁿ + q)   [kg m⁻²]
# (N+2, N+2) → (N+2, N+2)
def step(column, _):
    return column + time_step * (tendency(column) + source_field), None


stepped, _ = jax.lax.scan(step, jnp.zeros(grid.shape), None, length=600)
```
::::

(course-operators-ch2-built-results)=
## What the run shows

The grid is 50 by 50 cells of 60 m, the wind 4 m/s, the diffusivity 45 m²/s (the value that gives chapter 0's width of 150 m at 1 km), and the source 0.3 kg/s (1,080 kg/h).

### The stencil, the matrix and the inverse

One unit of column in a cell changes that cell at a rate of $-7 / h$, the cell downwind of it at $+4.75 / h$, and the other three neighbours at $+0.75 / h$ each, with the 7 made of $U + 4K / h$.
The five add to zero: the stencil moves methane and makes none.

The matrix $\mat{L}$ has 2,500 rows, at most five entries in each, and is 0.2 % full.
Its inverse is 28 % full, counting the entries above a millionth of the largest.

Solving [](#eq-course-operators-ch2-built-steady) once and stepping for 4,800 s gave the same plume, to $7 \times 10^{-16}$ of its peak.
One kilometre downwind it holds $Q / U$ of methane per metre, to rounding, as chapter 0 said a steady plume must.

### Order, and what it costs

:::{figure} ../images/operators_ch02_differential_operators/stencils.svg
:label: fig-course-operators-ch2-built-stencils
:alt: Three panels. The first plots error against cell size on logarithmic axes for four stencils; all fall as the cells shrink, the first-order one slowest and the third-order one fastest. The second is a map of a steady plume running diagonally from a source in the lower left, widening as it goes. The third plots column mass against distance across the wind one kilometre downwind; two sets of points follow a narrow Gaussian curve, and one set is much lower and wider.

The error of four stencils against autodiff, a steady plume with the wind at 45° to the grid, and its profile across the wind 1 km downwind.
First-order upwind follows the formula with the wind along the grid and is far too wide at 45°.
:::

:::{list-table} Four stencils against autodiff on a smooth field. "Lowest" is the most negative value of the steady plume over its peak, with the wind along the grid.
:label: tbl-course-operators-ch2-built-order
:header-rows: 1

* - Stencil
  - Order
  - Error
  - Lowest
* - upwind 1
  - 1.00
  - 16 %
  - 0
* - centred 2
  - 1.99
  - 1.5 %
  - −34 %
* - upwind 3
  - 2.99
  - 0.3 %
  - −11 %
* - diffusion
  - 2.00
  - 1.0 %
  - n/a
:::

The order is the slope between the two finest grids, and the error is the largest over the field at 60 m, relative to the largest tendency.
Every stencil has the order its Taylor expansion promises.

The last column is the price.
A column mass cannot be negative, and only the first-order scheme never made it so.
The centred scheme undershot by a third of the peak next to the source.
No linear scheme of higher than first order can avoid making new highs and lows, a result known as Godunov's theorem; the schemes that avoid them are not linear.

### What a stencil adds

:::{list-table} Width of the steady plume across the wind, 900 to 1,100 m downwind, in metres. [](#eq-course-operators-ch2-built-width) gives 150.
:label: tbl-course-operators-ch2-built-width
:header-rows: 1

* - Stencil
  - Along
  - At 45°
* - upwind 1
  - 158
  - 259
* - centred 2
  - 153
  - 145
* - upwind 3
  - 153
  - 152
:::

With the wind along the grid no scheme is more than 5 % from the formula.
The diffusion that upwind adds, 120 m²/s by [](#thm-course-operators-ch2-built-modified), lies along the wind, where a steady plume hardly varies, and does no visible harm.

Turn the wind by 45° and the same scheme is wrong by 73 %.
Each axis now carries a component of the wind, each adds 85 m²/s, and that acts across the plume: [](#eq-course-operators-ch2-built-width) with $K + K_\text{num}$ gives 255 m, and the run gave 259.
Nothing in the model changed but the angle between the wind and the grid.

### Identities

The divergence of gridax's gradient differs from its Laplacian by $2 \times 10^{-16}$ of its size.

The wide Laplacian returns exactly zero on a checkerboard.
The compact one returns $8 / h^2$ times it, which is what the step limit [](#eq-course-operators-ch2-built-limit) is made of.

The grid graph has 4,900 edges, and $-\mat{B}^\top \mat{B} / h^2$ equals gridax's diffusion with closed walls to $4 \times 10^{-16}$.

With the source in the middle of the grid, the methane on the grid after 200 s was the rate times the time exactly.
With the source four cells from the upwind face, 0.03 % was missing after 400 s: the upwind face holds the column at zero, and a little diffuses out through it.

### The step and the boundary

:::{figure} ../images/operators_ch02_differential_operators/stepping.svg
:label: fig-course-operators-ch2-built-stepping
:alt: Two panels. The first plots the largest value on the grid against the step number on a logarithmic axis; with a step of 8 seconds it stays at one, and with 9 seconds it climbs in a straight line to ten to the eleventh. The second plots the methane on the grid against time; with a wrap-around boundary it follows the line of rate times time up to 1,200 kilograms, and with an outflow boundary it levels off at about 200.

Left, the same run with a step under and over the limit.
Right, the methane on the grid with the boundary the chapter card's solution had before this chapter, and with an outflow boundary.
:::

**The step.** [](#eq-course-operators-ch2-built-limit) gives 8.6 s.
At 8 s the run settled on the steady plume.
At 9 s it reached $3 \times 10^{11}$ times the steady peak in 400 steps, growing by a factor of 1.098 per step, where [](#eq-course-operators-ch2-built-factor) gives 1.1.

**The boundary.** The chapter card's solution took its neighbours with `jnp.roll`, which joins each edge of the grid to the opposite one.
Run as the card had it, for 4,000 s on a 3 km square, the air crosses the grid 5.3 times and no methane ever leaves: the grid holds 1,200 kg, the rate times the time.
With an outflow boundary it levels off at 203 kg.
The card asks to "step it to steady state", and with that boundary there is none.
The card's code now pads its edges instead, with clean air coming in upwind, and settles at the same 203 kg.

**The upwind face.** An outflow condition on every face, the upwind one included, is a quieter version of the same mistake.
The air then blows the edge cell's own value back in, a uniform field has no tendency at all, and $\mat{L}$ has no inverse.
The upwind face needs to be told what the incoming air holds; here, nothing.

(course-operators-ch2-built-exercises)=
## Exercises

::::{exercise} The equation a scheme solves
:label: ex-course-operators-ch2-built-modified
Carry the Taylor expansion of the centred difference [](#eq-course-operators-ch2-built-centred) one term further.
What kind of term is its leading error, and why does that fit the negative values in [](#tbl-course-operators-ch2-built-order)?
::::

::::{solution} ex-course-operators-ch2-built-modified
:class: dropdown
Expand both neighbours about cell $i$ and subtract:

$$
\frac{c_{i+1} - c_{i-1}}{2h} = \frac{\partial c}{\partial x} + \frac{h^2}{6} \frac{\partial^3 c}{\partial x^3} + \mathcal{O}(h^4)
$$

The even derivatives cancel, so the leading error is a third derivative.
A second derivative damps every wave, which is what diffusion does.
A third derivative damps nothing: it moves waves of different lengths at different speeds.
The short waves that make up the sharp edge at the source fall behind the rest, and where they are out of step with it the sum dips below zero.
An error of even order smears, and an error of odd order ripples.
::::

::::{exercise} No diffusion at all
:label: ex-course-operators-ch2-built-unstable
Set $K = 0$ and step the centred scheme forward with the notebook's `run`.
Find the factor $g$ of a wave of four cells, and show that its size is above one for every $\Delta t$.
Repeat for the other two schemes: which are stable with $K = 0$, and up to which step?
::::

::::{exercise} Positive and better than first order
:label: ex-course-operators-ch2-built-limiter
gridax has schemes that are not linear, `TVD` and `WENO`.
Add one to the notebook's `SCHEMES`, and fill a fourth row of [](#tbl-course-operators-ch2-built-order) and of [](#tbl-course-operators-ch2-built-width).
The matrix of the tendency now depends on the field: what does that do to the solve [](#eq-course-operators-ch2-built-steady)?
::::

::::{exercise} No step limit
:label: ex-course-operators-ch2-built-implicit
Replace the step by $(\mat{I} - \Delta t \mat{L}) \vect{c}^{n+1} = \vect{c}^n + \Delta t \vect{q}$, with one lineax solve per step.
Run it at 9 s, 90 s and 900 s.
What happens to the stability limit, and what happens to the way the plume arrives?
::::

::::{exercise} The formula as a residual
:label: ex-course-operators-ch2-built-residual
Use `functax.diffops` to put the Gaussian plume [](#eq-course-operators-ch2-built-plume) into the steady form of [](#eq-course-operators-ch2-built-pde), and map what is left over.
Where is the residual largest, and which term that the formula leaves out accounts for it?
::::

::::{exercise} A graph that is not a grid
:label: ex-course-operators-ch2-built-graph
Take 500 points scattered over the square, join each to its six nearest neighbours, and build $\mat{B}$.
Weight each edge by one over its squared length and diffuse a bump with $-\mat{B}^\top \mat{W} \mat{B}$, with $\mat{W}$ the diagonal matrix of the weights.
Does the total stay constant, and why?
::::

(course-operators-ch2-built-gave-back)=
## What the chapter gave back

Building the chapter changed the knowledge base it was built from.

**`model_trajectory`: what it hides, added.** The entry had a summary and nothing under it. It now says that the step has a limit set by the stencil, that a scheme adds errors that act like physics, and that the boundary decides the budget.

**`model_trajectory`: a TeX notation.** A course page shows equations, and the entry had its own only in Unicode.

It also found a fault in the chapter card, now corrected.

**The card's solution wrapped around.** It took neighbours with `jnp.roll` and so had no steady state to step to. The card now pads its edges: clean air in upwind, zero gradient on the others.

Three things the chapter needed and the knowledge base does not have.

**The schemes.** Upwind, centred and flux-form advection, and the five-point Laplacian, are the methods of this chapter, and none is an entry. A model cannot say which stencil its step is made of.

**Conservation as a guarantee.** An entry can promise reproducibility and differentiability. It cannot promise that it keeps a budget, or that it keeps a field positive.

**Locality.** Chapter 0 asked for the properties of an operator as entries. Local is one more, and it is the one that decides whether a method can be split across a domain.

:::{admonition} Sources and status
:class: dropdown
Built on 9 December 2026 from the chapter card [2 · Local: differential operators](#course-operators-ch2) and from the knowledge base's entry `model_trajectory`.
The block under "The names, and what they hide" is generated by `python -m geokb fragment model_trajectory`; a test in `knowledge/tests` fails if it is out of date.

Every number, table and figure comes from `notebooks/courses/operators_ch02_differential_operators.py`, which writes `docs/images/operators_ch02_differential_operators/results.json`.
It was run with gridax 0.3.4, functax 0.0.18 (commit `ea7f2bf`), lineax 0.1.1 and JAX 0.11.0 in 64-bit floats.
Nothing in it is random but one test field with a fixed seed.

The model is two-dimensional, with a uniform wind and a uniform diffusivity, and has no turbulence beyond that diffusivity.
The numbers say what these stencils do; they do not say how well the model describes a real plume.
The 73 % at 45° depends on the cell size, the wind and the diffusivity: it is $K_\text{num}$ against $K$, and it shrinks with the cells.
The widths are second moments over a band of cells, and the source is one cell wide, which adds a few metres to each.

Not built from the card: the curl, the Laplace–Beltrami operator on the sphere, curvilinear metrics, spectral and finite-element methods, and the machine-learning reading of the chapter.
Godunov's theorem is stated and not proved.
Of the exercises, only the answer to the first is given, and none was run.
:::
