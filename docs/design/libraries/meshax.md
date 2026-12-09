---
title: 'meshax: the mesh as a discretisation'
subtitle: "GeoStack · design · GeoNumerics · unstructured meshes"
short_title: "meshax"
description: "gridax describes structured grids and the operations that slice them. meshax would do the same for unstructured meshes: the tables that say which cell touches which, the masks and tags that say where the sea ends, the lengths and areas that turn those tables into calculus, and the conservative schemes and solvers built on them. This page follows one problem to the end, mapping sea surface height in the western Mediterranean from nadir and SWOT altimetry with a quasi-geostrophic prior, and uses it to draw the line against functax, gaussx, kernellib, vardax and the models."
label: design-meshax
date: "2026-12-08"
keywords: [meshax, unstructured mesh, finite volume, incidence matrices, quasi-geostrophic, 4D-Var, Mediterranean]
numbering:
  equation: false
---

+++ {"part": "abstract"}

gridax describes structured grids and the operations that slice them. meshax would do the same for unstructured meshes: the tables that say which cell touches which, the masks and tags that say where the sea ends, the lengths and areas that turn those tables into calculus, and the conservative schemes and solvers built on them. This page follows one problem to the end, mapping sea surface height in the western Mediterranean from nadir and SWOT altimetry with a quasi-geostrophic prior, and uses it to draw the line against functax, gaussx, kernellib, vardax and the models. meshax has no repository yet: every `meshax` name below is a proposal, and the [layer map](../stack_layer_map.md) holds its place in GeoNumerics.

+++

(design-meshax-start)=
## Start here

This page is long because it does three jobs. It explains what a mesh is and how calculus works on one. It works through a real oceanography problem on a mesh, with numbers. And it uses that problem to decide what a new library, meshax, should contain. You can read it for any one of the three.

:::{tip} The whole page in six sentences

1. A grid chops the sea into squares; a mesh chops it into triangles, which can follow a coastline and can be small where detail matters and large where it does not.
2. Triangles do not line up in rows and columns, so a mesh has to store which triangle touches which. That bookkeeping, plus the sizes of the triangles, is all a computer needs to do calculus on a mesh.
3. The calculus is done by counting what flows across each edge. What leaves one triangle enters its neighbour, so nothing is lost.
4. The test problem is to draw a full map of sea surface height from satellite tracks that only cover part of the sea, using a simple ocean model to fill the gaps.
5. Several libraries in the stack already do parts of this. The page says which part each one does, and which parts nobody does yet.
6. The parts nobody does yet are what meshax would be.
:::

### What you need to know already

Arrays and indexing in NumPy. What a derivative is. Roughly what a matrix times a vector does. Everything else is introduced where it is first used: the [Background](#design-meshax-background) section covers the ideas the later sections lean on, and the [Glossary](#design-meshax-glossary) at the end defines every term of art in one line.

### How the page is laid out

| If you want… | Read |
|---|---|
| the idea, without the maths | this section, Background, and the green "In plain words" boxes |
| how calculus works on a mesh | sections 3 and 4, with their worked examples |
| the ocean problem and its results | sections 2, 5 and 6 |
| what meshax would contain | the summary below, then sections 8 to 12 |

Three kinds of box recur. A green box restates what comes next in everyday language. A dashed box is a worked example small enough to check by hand. A blue box gives the numbers of the real problem at that step.

The summary that follows is written for someone who already knows the field. If it reads as dense, skip to Background and come back to it at the end.

:::{important} TL;DR · Topology, masks, metric, fluxes

- **A mesh is two incidence matrices, a set of tags and a few metric arrays.** $\mat{B}_{ev}$ and $\mat{B}_{ce}$ hold the connectivity, edge tags and a vertex mask hold the coast, and areas and cotangent weights hold the geometry. Every operator in meshax is a product of these.
- **On a mesh the land is not stored.** The land mask is used once, to choose cells. After that the coast is a set of tagged boundary edges, an island is a boundary loop, and a kernel or a flux cannot cross land because there is nothing there to cross.
- **meshax is the mesh as a discretisation.** In the example it owns the mesh, the masks, the potential-vorticity inversion operator and the transport. functax owns the basis and the point reads, gaussx the sparse algebra, integrix the time stepper, vardax the cost and its minimisation, and the model library the equations.
- **The Core libraries cannot import it.** functax, gaussx, kernellib and pyrox sit below GeoNumerics, so the contract with them is plain arrays, `(vertices, triangles)`, which they already take.
- **The example runs.** A prototype maps a 5.8 cm rms eddy field on an 18 991-vertex coast-fitted mesh, graded from 4 km at the coast to 8 km offshore, from 24 nadir passes and 6 SWOT passes over 6 days. A static fit of the same basis leaves 1.15 cm of error over the window, the fit constrained by the quasi-geostrophic model 1.13 cm, and adding a daily forcing in the same basis 1.07 cm. Three days after the last pass the static map is off by 1.74 cm and the model by 1.17 cm.
- **The limit.** The shallow-water model is not run here. It needs heights at cells and normal velocities at edges with a Coriolis reconstruction, which is the placement the first release leaves out. And the twin experiment uses the same model for truth and prior, apart from an unknown forcing, so its scores are optimistic.
:::

## At a glance

|  |  |
|---|---|
| Layer, tier | GeoNumerics, tier 1, beside gridax and spectraldiffx (the layer map already holds a placeholder) |
| Shape | one package, as gridax settled on 26 Nov 2026: NumPy base install, operators on the array API, solvers behind a `jax` extra, host-side meshing behind a `scipy` extra, pipekit operators behind a `pipekit` extra |
| Imports | functax (point location, icosphere, spherical areas), geophysix (the sphere or ellipsoid), pipekit-array (array namespace, `add_at`); with the extra: JAX, Equinox, lineax, gaussx (`SparseOperator`) |
| Imported by | sesmax and plumax, diagnostix, tracerax (behind an extra), geoarray and the operator packages of geotoolz |
| Owns | mesh topology and its derived tables; cell selection, boundary tags and vertex masks; cell, edge and dual geometry on the plane and the sphere; divergence, gradient, curl and Laplacian at cells and vertices; reconstruction, limiters and flux-form transport; sparse operators and solves for elliptic problems; nested mesh levels; host-side mesh building and quality |
| Does not own | interpolation, point location, bases and quadrature (functax); GMRF precisions and sparse linear algebra (gaussx); kernels and features on a mesh (kernellib); priors (pyrox); costs, control transforms and minimisation (vardax, argminax); structured grids (gridax); time stepping (integrix); the equations (sesmax, plumax); the CRS, land masks as data and file formats (geoarray, geotoolz) |
| Status | proposed. Every `meshax` name on this page is a proposal; every other name was checked in its repository at the commits listed in the footer. |

(design-meshax-background)=
## Background: seven ideas the page leans on

Each idea takes a minute. If you know it, skip it.

### 1. A grid and a mesh

To compute anything about the sea, a computer needs it cut into pieces, with one number per piece: one height, one temperature. A **grid** cuts it into squares in rows and columns. That is simple, and it has two costs. A coastline is not made of squares, so the coast becomes a staircase, and the squares on land are stored and then ignored. And every square is the same size, so resolving a narrow current near the coast means paying for the same fine squares in the middle of the basin.

A **mesh** cuts the sea into triangles. Triangles can be laid along a coast, can be any size, and only the sea needs any. The price is that the neat rows and columns are gone.

:::{figure} ../../images/design-meshax/fig-1.svg
:label: design-meshax-fig-1
:alt: The same curved coast on a grid and on a mesh. The grid marks whole squares as land, so its coast is a staircase. The mesh puts triangle edges along the coast and uses smaller triangles near it.

The same coast twice. On the grid, land is a set of whole squares and the coast is a staircase. On the mesh, triangle edges lie along the coast, there are no triangles on land, and the triangles are smaller near the coast than offshore.
:::

### 2. Cells, edges, vertices, and the dual cell

A mesh has three kinds of thing. A **vertex** is a corner point. An **edge** is the line between two vertices. A **cell** is one triangle. A number can live in any of them: a height at each vertex, a flow across each edge, an average over each cell.

When numbers live at vertices, each vertex needs its own patch of sea to stand for. That patch is its **dual cell**: take every triangle that touches the vertex and give the vertex a third of it. The pieces join into a small polygon around the vertex. The dual cells of all the vertices tile the sea exactly, with no gaps and no overlap, just as the triangles do.

:::{figure} ../../images/design-meshax/fig-2.svg
:label: design-meshax-fig-2
:alt: Six triangles around one vertex. The dual cell of the vertex is the shaded region made by joining the midpoint of each edge to the centre of each triangle. Fluxes cross the faces of that region.

Six triangles around one vertex, and that vertex's dual cell (shaded). Its boundary runs from the midpoint of each edge to the centre of each triangle. Each piece of that boundary between two vertices is a dual face.
:::

### 3. Flux, and why nothing gets lost

A **flux** is how much of something crosses a boundary per second. The method this page uses, the finite-volume method, keeps a ledger: the amount in a piece of sea changes only by what crosses its boundary.

:::{prf:example} Three boxes in a row

Three boxes hold 5, 3 and 2 units of dye. In one step, 1 unit crosses from the first box to the second, and 2 units cross from the second to the third.

|  | Box 1 | Box 2 | Box 3 | Total |
|---|---|---|---|---|
| Before | 5 | 3 | 2 | 10 |
| Change | −1 | +1 − 2 | +2 | 0 |
| After | 4 | 2 | 4 | 10 |

The total cannot change, because each crossing is written twice: once as a loss and once as a gain. This is what **conservative** means. However badly the crossings are estimated, the total stays exact. On a mesh the boxes are triangles or dual cells, and the walls between them are edges or dual faces.
:::

### 4. Sea surface height, currents, and the streamfunction

The sea surface is not flat. It has hills and dips a few centimetres to a few tens of centimetres high and tens of kilometres across: these are eddies and currents. On a rotating planet, water does not run down these hills. It runs *around* them, along lines of equal height, the way wind follows the isobars on a weather map. This is **geostrophic balance**, and it means a map of height is also a map of currents.

Because of that, oceanographers rescale the height into a **streamfunction** $\psi$: the same map in different units, chosen so that the current is exactly the slope of $\psi$ turned by a quarter turn. Two facts follow and are used throughout. The current runs along the contours of $\psi$. And the amount of water crossing the line between two points is the difference in $\psi$ between them.

:::{prf:example} How fast is a 10 cm bump?

Take a bump 10 cm high whose height falls away over 50 km, at 40°N. The geostrophic speed is gravity times the slope, divided by the Coriolis parameter $f_0$, which measures how strongly the planet's rotation is felt at that latitude:

$$
\frac{9.81 \times 0.10}{9.47 \times 10^{-5} \times 5 \times 10^{4}} = 0.21 \ \mathrm{m\ s^{-1}}
$$

About 0.2 m s⁻¹, or 18 km a day. That is the typical current in the example. The same 10 cm is a streamfunction of $9.81 \times 0.10 / (9.47 \times 10^{-5})$, about 10 400 m² s⁻¹.
:::

### 5. Potential vorticity, in one paragraph

A model needs a quantity that the flow carries along, the way wind carries smoke. For slow ocean currents that quantity is **potential vorticity**, written $q$. It measures how much a patch of water spins, corrected for how much the layer has been stretched or squashed. Two things make it useful. It is carried by the current, so its future is found by moving it. And it can be converted to the streamfunction and back: knowing $q$ everywhere gives $\psi$ everywhere, by solving one equation. A model built on it is called **quasi-geostrophic** (QG). Each time step it moves $q$ with the current, then recovers $\psi$ from the new $q$, and repeats.

### 6. What the satellites see

An altimeter measures the height of the sea surface below it by radar. A **nadir** altimeter looks straight down and returns a single line of points along its ground track, one about every 7 km. **SWOT** looks to both sides and returns two strips, each 50 km wide, with a pixel every 2 km. Either way, a satellite passes over a given spot only once every several days. So on any day the data are a few lines and strips, and most of the sea is unobserved. Turning those into a full map at every time is called **mapping**, and in the product levels of satellite data it is the step from L3 (along-track data) to L4 (gap-free maps).

### 7. Filling gaps: a prior, a cost, and knobs

To fill the gaps something must say what the sea is probably doing where nobody looked. That something is a **prior**. The simplest prior is "the sea is smooth". A better one is "the sea obeys the model of idea 5", because then an eddy seen on Monday is expected a little further along on Wednesday.

The fitting works like tuning a radio with many knobs:

1. Choose a set of knobs that control the model. Here they are the weights of a few hundred smooth bumps, called **basis functions**, that add up to the starting map and to a daily push on the model.
2. Run the model with the current knob settings, and read off what each satellite would have seen.
3. Score the difference from what the satellites did see. The score is the **cost**: small when the model matches the data and the knobs are not at extreme settings.
4. Work out which way to turn every knob to lower the cost, turn them a little, and go back to step 2.

This is **data assimilation**, and this variant is called 4D-Var. Step 4 needs the slope of the cost with respect to every knob at once, which is why every operation on the mesh must be differentiable.

To know whether the answer is right, the page uses a **twin experiment**: invent a "true" ocean by running a model, sample it along fake satellite tracks, add noise, hide the truth, map from the samples, and then compare with the truth. It tests the machinery, not the ocean.

(design-meshax-problem)=
## 1. The problem: meshes are already in the stack, without a home

:::{tip} In plain words

Several of the libraries already work with triangles, each for its own purpose, and each recomputes the same basic facts about them. None of them is the place where a mesh is made, where its coast is recorded, or where flows across it are computed. This section lists who does what today and what is missing.
:::

Four libraries handle triangle meshes today. Each takes the same two arrays, the vertex coordinates and the triangles, and each rebuilds what it needs from them.

| Library | What it does with a mesh today | What it rebuilds for itself |
|---|---|---|
| functax 0.0.15 | `geometry.icosphere`, `geometry.mesh_vertex_areas`; `interp.Delaunay(simplices=…)` for barycentric reads; `basis.eigen.cotangent_laplacian_eigpairs` | corner cotangents and areas (`_corner_geometry`); a dense cotangent Laplacian; brute-force point location |
| gaussx 0.8.4 | `fem_matrices` (lumped mass and stiffness), `fem_projector`, `spde_precision` | edge Gram matrices and areas (`_local_geometry`); the sparse pattern; its own point location |
| kernellib 0.0.22 | `mesh_graph`, `MeshMatern`, `MeshHeat`, `MeshLaplaceFeatures` | the edge list and cotangent weights in `mesh_graph`; the kernels themselves call gaussx |
| pyrox-lgm | `SPDE(mesh=(vertices, triangles))` | nothing: it calls gaussx |

Four things are missing, and none of them fits any of the four.

1. **Nothing builds a mesh.** gaussx's FEM module says so in its docstring: mesh generation is out of scope, bring one from fmesher, pygmsh or meshio. A prior on a coastal domain starts outside the stack.
2. **Nothing knows a coast.** The four libraries know vertices and triangles. Which edges are coast, which are open sea, and which vertices sit on them is recomputed by whoever needs a boundary condition.
3. **Nothing knows an edge.** A flux needs the edge between two cells, or the dual face between two vertices, and which side is which. No library holds those tables.
4. **Nothing conserves.** gridax's schemes slice rectangular arrays. Potential vorticity on a coast-fitted mesh has no transport operator and no elliptic inversion to call.

:::{caution} Checked, and a correction

The Laplacians really are one matrix: on the example mesh, the stiffness built on this page and `gaussx.fem_matrices`'s agree to 2 × 10⁻¹⁶; on an icosphere kernellib's cotangent graph and functax's eigenvalues agree with gaussx to 10⁻¹⁵ and 10⁻¹³. Two messages ago I said ICON appears on the geoarray design page. It does not; the match was the word "icon". No design page in geostack names a consumer of unstructured model output yet, which matters for decision D9.
:::

(design-meshax-example)=
## 2. The running example

:::{tip} In plain words

One problem is carried through the whole page: draw a map of sea surface height for the western Mediterranean, every half hour for six days, from satellite passes that each cover a thin slice of it. The box below is the fact sheet. The terms in it are explained in Background (ideas 4 to 7) and in the sections that use them; on a first read it is enough to notice the sizes: about 19 000 points, 30 satellite passes, 111 000 measurements, and 6 307 knobs to turn.
:::

:::{note} Running example · Mapping sea surface height in the western Mediterranean, L3 → L4

Altimeters measure sea surface height along lines (nadir instruments) and along two 50 km swaths (SWOT). A map needs something to fill the gaps in space and time. Here that is a 1.5-layer quasi-geostrophic model on a mesh that follows the coast, with the model's initial state and a daily forcing written in a multiscale basis and fitted to the data. The box runs from 0.5°W to 9.5°E and 36.5°N to 44.5°N, with the Balearic Islands, Corsica and Sardinia in it. This is a twin experiment: the "truth" is a run of the same model with a forcing the assimilation does not know. The land mask is real (the 1 km GLOBE mask); the tracks, noise levels and eddy field are synthetic. Every number was computed by the prototype.

| Quantity | Symbol | Role | Value | Unit |
|---|---|---|---|---|
| Vertices, edges, cells | $N_v, N_e, N_c$ | size | 18 991, 55 515, 36 516 | — |
| Sea area | $\sum_c w_c$ | const | 507 733 | km² |
| Edge length at the coast, offshore | $\ell_e$ | const | 4, 8 | km |
| Boundary edges: coast, open |  | mask | 1 387, 95 | — |
| Islands (boundary loops beyond the first) |  | mask | 9 | — |
| Coriolis parameter, its gradient | $f_0, \beta$ | const | 9.472 × 10⁻⁵, 1.741 × 10⁻¹¹ | s⁻¹, m⁻¹ s⁻¹ |
| Deformation radius | $L_d$ | θ | 15 | km |
| Diffusivity of potential vorticity | $A_h$ | θ | 50 | m² s⁻¹ |
| Time step; window | $\Delta t$ | θ | 1 800; 6 days = 288 steps | s |
| True SSH: rms, largest | $\eta$ | truth | 5.8, 21.1 | cm |
| True current speed: rms, largest | $\Vert \vect{v} \Vert$ | truth | 0.20, 1.37 | m s⁻¹ |
| Nadir passes; points; noise | $\vect{y}_p$ | obs | 24; 2 040; 3 | —; —; cm |
| SWOT passes; pixels (2 km); noise | $\vect{y}_p$ | obs | 6; 109 315; 2 | —; —; cm |
| Basis functions at 80, 40, 20 km | $D_z$ | size | 45 + 174 + 682 = 901 | — |
| Control: initial state plus 6 daily forcings | $\vect{z}$ | est | 7 × 901 = 6 307 | — |
:::

### Symbols

:::{tip} How to read the symbols

The table is a reference to come back to, not something to learn first. Four conventions make it readable:

- **The subscript says where a number lives.** $q_v$ is a value at vertex $v$, $\ell_e$ a value on edge $e$, $w_c$ a value in cell $c$.
- **Bold means the whole array.** $\vect{q}$ is all the $q_v$ stacked into one vector; a bold capital such as $\mat{G}$ is a matrix.
- **A hat means an estimate** ($\hat{Q}_e$, $\hat{\vect{y}}$); a bar means an average ($\bar{\psi}_c$).
- **The role column** says whether a quantity is fixed geometry (const), something the model evolves (state), data (obs), or something fitted (latent, est, θ).
:::

$v$ indexes vertices in $\Omega_v$, $e$ edges in $\Omega_e$ and $c$ cells in $\Omega_c$, with sizes $N_v$, $N_e$ and $N_c$. $t = 0, \ldots, T$ indexes time steps, $p$ satellite passes, $b$ the daily blocks of the forcing, $l$ the levels of the basis and $d$ its functions. $\nabla$ is the horizontal gradient and the Laplacian is written $\nabla^2$, because $\Delta$ is kept for differences. $\mat{B}$ is always an incidence matrix on this page; the background covariance of a data-assimilation paper is $\gmat{\Sigma}$ here.

| Symbol | Role | Shape | Unit |
|---|---|---|---|
| $\vect{S}$, $\vect{s}_v$ | const · vertex coordinates on the map plane | $\mathbb{R}^{N_v \times 2}$ `(vertex, dim)` | m |
| $\mat{B}_{ev}$ | const · edge–vertex incidence | $\{-1, 0, 1\}^{N_e \times N_v}$ | — |
| $\mat{B}_{ce}$, $\sigma_{ce}$ | const · cell–edge incidence and one entry of it | $\{-1, 0, 1\}^{N_c \times N_e}$ | — |
| $\Omega_v^\circ$, $\partial \Omega_v$ | mask · interior vertices; vertices on the boundary | subsets of $\Omega_v$ | bool |
| $w_c$, $w_v$ | const · cell area; area of a vertex's dual cell | $\mathbb{R}^{N_c}_{>0}$, $\mathbb{R}^{N_v}_{>0}$ | m² |
| $\ell_e$, $d_e$ | const · edge length; length of its dual edge | $\mathbb{R}^{N_e}$ each | m |
| $\mat{G}$, $\mat{W}$ | const · stiffness matrix; $\op{diag}(w_v)$, the lumped mass | $\mathbb{R}^{N_v \times N_v}$ each | — m² |
| $q_v$ | state · potential-vorticity anomaly at a vertex | $\mathbb{R}^{N_v}$ `(vertex,)` | s⁻¹ |
| $\psi_v$, $\bar{\psi}_c$ | state · streamfunction at a vertex; its mean over a cell's corners | $\mathbb{R}^{N_v}$, $\mathbb{R}^{N_c}$ | m² s⁻¹ |
| $\eta_v = f_0 \psi_v / g$ | state · sea surface height; $g$ is gravity | $\mathbb{R}^{N_v}$ | m |
| $f_v$, $Q_v = q_v + f_v$ | const, state · Coriolis parameter at a vertex; the transported vorticity | $\mathbb{R}^{N_v}$ each | s⁻¹ |
| $\vect{v}$ | state · geostrophic current, $\hat{\vect{k}} \times \nabla \psi$ with $\hat{\vect{k}}$ the vertical | $\mathbb{R}^{2}$ per point | m s⁻¹ |
| $U_e$, $V_e$ | estimate · area flux through an edge; through the dual face of an edge | $\mathbb{R}^{N_e}$ each | m² s⁻¹ |
| $\gmat{\Phi}$, $\phi_d$ | const · basis matrix and one basis function | $\mathbb{R}^{N_v \times D_z}$ | — |
| $\vect{z}_0$, $\vect{z}_b$ | latent · coefficients of the initial state; of the forcing on day $b$ | $\mathbb{R}^{D_z}$ each | — |
| $\vect{F}_b = s_F \gmat{\Phi} \vect{z}_b$ | estimate · forcing of potential vorticity; $s_F$ its scale | $\mathbb{R}^{N_v}$ | s⁻² |
| $\vect{y}_p$, $\mat{H}_p$, $\gmat{\Sigma}_{\varepsilon,p}$ | obs · heights of pass $p$; the matrix that reads a vertex field at its points; its noise covariance | $\mathbb{R}^{N_p}$, $\mathbb{R}^{N_p \times N_v}$, $\mathbb{R}^{N_p \times N_p}$ | m — m² |

(design-meshax-objects)=
## 3. The objects: topology, masks and a metric

A structured grid needs no connectivity, because the neighbour of cell $(j, i)$ is cell $(j, i + 1)$, and it stores land as a mask over a rectangle. A mesh stores the connectivity and stores no land. What it keeps splits cleanly in three: integers that say what touches what, tags that say where the domain ends, and reals that say how big things are. The integers and tags never change under `jit` or `grad`; the reals can.

:::{figure} ../../images/design-meshax/fig-3.svg
:label: design-meshax-fig-3
:alt: Two triangles sharing an edge. A flux U crosses the shared edge between the two cells; a flux V crosses the dual face, which runs from one cell's centroid through the edge midpoint to the other's, between the two end vertices.

One edge, its two cells and its two end vertices. $U_e$ crosses the edge, from the cell whose sign is +1 to the other. $V_e$ crosses the dual face (dashed, from one centroid through the edge midpoint to the other), from the tail vertex's dual cell to the head's. The example keeps potential vorticity and the streamfunction at vertices, so it uses $V_e$.
:::

:::{tip} In plain words

Topology is the "what touches what" of a mesh, with all sizes forgotten. It is recorded with two tables of +1, −1 and 0. The first says, for each edge, which vertex it starts from and which it ends at. The second says, for each triangle, which three edges it has, and whether walking around the triangle goes along each edge or against it.

The signs are the useful part. A difference "end minus start" along an edge, and a sum "out minus in" around a triangle, are both read straight off these tables. Every derivative on the mesh is built from those two moves.
:::

:::{prf:definition} Topology: two incidence matrices

Give every edge a direction, from a tail vertex to a head vertex. The edge–vertex incidence records it:

$$
[\mat{B}_{ev}]_{e,v} = \begin{cases} +1 & v \text{ is the head of } e \\ -1 & v \text{ is the tail of } e \\ 0 & \text{otherwise} \end{cases}
$$

Walk each cell counter-clockwise. The cell–edge incidence records whether the walk agrees with the edge's direction:

$$
\sigma_{ce} = [\mat{B}_{ce}]_{c,e} = \begin{cases} +1 & c \text{ walks } e \text{ from tail to head} \\ -1 & c \text{ walks } e \text{ from head to tail} \\ 0 & e \text{ is not an edge of } c \end{cases}
$$

Walking around a cell returns to the start, so the boundary of a boundary is empty:

$$
\mat{B}_{ce} \mat{B}_{ev} = \mat{0}
$$

This one identity is why a gradient has no curl and a geostrophic current has no divergence on the mesh, exactly and not to truncation error.

**Where**

| Symbol | Meaning | Space | Unit |
|---|---|---|---|
| $\mat{B}_{ev}$ | edge–vertex incidence, two non-zeros per row | $\{-1, 0, 1\}^{N_e \times N_v}$ | — |
| $\mat{B}_{ce}$ | cell–edge incidence, three non-zeros per row on triangles | $\{-1, 0, 1\}^{N_c \times N_e}$ | — |
:::

:::{prf:example} The smallest mesh: a square cut in two

Four vertices at the corners of a square, numbered 0 to 3 going round. Two triangles: cell 0 has vertices (0, 1, 2) and cell 1 has (0, 2, 3). There are five edges. Each runs from its lower-numbered vertex to its higher one: $e_0 = 0 \to 1$, $e_1 = 0 \to 2$ (the diagonal), $e_2 = 0 \to 3$, $e_3 = 1 \to 2$, $e_4 = 2 \to 3$.

The edge–vertex table has a row per edge and a column per vertex, with −1 at the start and +1 at the end:

$$
\mat{B}_{ev} = \begin{bmatrix} -1 & 1 & 0 & 0 \\ -1 & 0 & 1 & 0 \\ -1 & 0 & 0 & 1 \\ 0 & -1 & 1 & 0 \\ 0 & 0 & -1 & 1 \end{bmatrix}
$$

Cell 0 walks $0 \to 1 \to 2 \to 0$: along $e_0$, along $e_3$, and back down the diagonal against $e_1$. Cell 1 walks $0 \to 2 \to 3 \to 0$: along $e_1$, along $e_4$, against $e_2$. So the cell–edge table, a row per cell and a column per edge, is:

$$
\mat{B}_{ce} = \begin{bmatrix} 1 & -1 & 0 & 1 & 0 \\ 0 & 1 & -1 & 0 & 1 \end{bmatrix}
$$

The diagonal $e_1$ is the only edge with a cell on both sides, and its column holds −1 and +1: what one cell counts as leaving, the other counts as arriving. Multiply the two tables and every entry is zero:

$$
\mat{B}_{ce} \mat{B}_{ev} = \begin{bmatrix} 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{bmatrix}
$$

To see why, put any numbers on the vertices, say 0, 10, 30, 20. $\mat{B}_{ev}$ turns them into differences along the edges: 10, 30, 20, 20, −10. $\mat{B}_{ce}$ then adds them around cell 0: $10 + 20 - 30 = 0$. Going round a loop and adding up the steps always returns to the starting value. That is all the identity says.
:::

In code the matrices are never built. They are stored as four integer tables, which is the same information in gather form: `edge_vertices (edge, 2)`, `edge_cells (edge, 2)`, `cell_edges (cell, 3)` and `cell_edge_sign (cell, 3)`. A polygon mesh pads `cell_edges` to the largest cell and sets the sign of a padded slot to 0, so the same sums work without a mask.

:::{tip} In plain words

On a grid, land is handled with a **mask**: an array of true and false the same shape as the data, saying which squares are sea. Every operation then has to check it. On a mesh there are simply no triangles on land. The land mask is used once, to throw the land triangles away.

What remains to record is where the sea stops. An edge with a triangle on only one side must be on the boundary. Each such edge gets a label, a **tag**, saying what kind of boundary it is: real coast, or just the edge of the map with more sea beyond. Rules such as "no water crosses here" are then attached to a tag.
:::

:::{prf:definition} Masks: the land is a choice of cells, the coast is a tag

A land mask enters once. It is a boolean per cell of a triangulation that covers sea and land alike, and it selects the cells to keep:

$$
\Omega_c = \{ c : \text{the centroid of } c \text{ is in the sea} \}
$$

Everything else follows from the tables. An edge with a cell on one side only is a boundary edge, and its vertices are boundary vertices:

$$
\partial \Omega_e = \{ e : e \text{ has exactly one cell} \}
$$

$$
\partial \Omega_v = \{ v : v \in e \text{ for some } e \in \partial \Omega_e \}
$$

$$
\Omega_v^\circ = \Omega_v \setminus \partial \Omega_v
$$

Each boundary edge carries a tag, here `coast` or `open`, and a boundary condition is attached to a tag. The number of islands is not stored either: it is read off the Euler characteristic, which for a connected region of the plane with $N_\text{island}$ holes is

$$
N_v - N_e + N_c = 1 - N_\text{island}
$$

**Where**

| Symbol | Meaning | Space | Unit |
|---|---|---|---|
| $\partial \Omega_e$ | boundary edges; in `edge_cells` the missing side is −1 | subset of $\Omega_e$ | bool |
| $\Omega_v^\circ$ | interior vertices, the unknowns of an elliptic solve with a fixed boundary value | subset of $\Omega_v$ | bool |
| $N_\text{island}$ | boundary loops beyond the outer one | $\mathbb{N}$ | — |
:::

:::{note} Running example

35 961 lattice points give 71 263 Delaunay triangles, of which 36 554 have their centroid in the sea. Cleaning removes 38 more (cells cut off from the main basin, and fans that touch it at a single vertex), leaving 36 516. The mesh has 1 482 boundary edges in 10 loops, so 9 islands, and $18991 - 55515 + 36516 = -8 = 1 - 9$. 1 387 boundary edges are coast and 95 are open sea at the edge of the box. 17 509 vertices are interior and 1 482 are on the boundary.
:::

Four masks appear in the example, and only the first is an array of the data's shape:

| Mask | Where it lives | What it does |
|---|---|---|
| land | a boolean per candidate cell, from geotoolz | selects cells, once, on the host |
| coast and open sea | `edge_tag (edge,)` on the mesh | picks the boundary condition of a flux or a solve |
| interior | `interior (vertex,)`, derived | restricts the potential-vorticity inversion to its unknowns |
| observed | the point location in functax or gaussx | drops altimeter points that fall on land or outside the mesh |

:::{tip} In plain words

The metric is the sizes: how big each triangle is, how big each vertex's dual cell is, how long each edge is. Sizes are what turn a difference into a derivative (divide by a length) and a sum into an integral (multiply by an area).

One of them needs a word of explanation. To spread or smooth a quantity between two neighbouring vertices, the mesh needs to know how strongly they are coupled. That is a single number per edge, the **cotangent weight**. It is larger when the edge is short and the dual face it crosses is wide, and it depends only on the angles of the two triangles beside the edge.
:::

:::{prf:definition} Metric: areas, lengths and one weight per edge

The geometry enters through positive arrays. Each cell gives a third of its area to each corner, which defines the dual cell of a vertex (the median dual) and its area:

$$
w_v = \sum_{c \ni v} \frac{w_c}{3}
$$

The dual face of an edge runs from the centroid of one adjacent cell, through the edge midpoint, to the centroid of the other. Its length is never needed. What an elliptic operator needs is one weight per edge, half the sum of the cotangents of the two angles $\gamma_e^-$ and $\gamma_e^+$ opposite the edge:

$$
\frac{d_e}{\ell_e} = \frac{1}{2} (\cot \gamma_e^- + \cot \gamma_e^+)
$$

$d_e$ is the distance between the circumcentres of the two cells, counted negative when they are in the wrong order. The cell areas are the quadrature weights of the mesh for cell fields, and the dual areas for vertex fields: $\int_{\Omega_x} q \mathrm{d}\vect{s} \approx \sum_v w_v q_v$.

**Where**

| Symbol | Meaning | Space | Unit |
|---|---|---|---|
| $w_v$ | median-dual area; the diagonal of $\mat{W}$ and of gaussx's lumped mass | $\mathbb{R}^{N_v}_{>0}$ | m² |
| $\gamma_e^\pm$ | the angle opposite edge $e$ in each of its cells | $\mathbb{R}$ | rad |
| $d_e / \ell_e$ | cotangent weight; on a boundary edge only one angle contributes | $\mathbb{R}^{N_e}$ | — |
:::

:::{note} Running example

$\sum_v w_v = \sum_c w_c = 507733$ km². Cell areas run from 6.9 km² (4 km triangles) to 27.7 km² (8 km), edges from 4.0 to 13.9 km. The mesh is a Delaunay triangulation, so every interior edge has a cotangent weight of zero or more (the smallest is −1 × 10⁻¹⁴, round-off). 75 boundary edges have a negative weight, which section 7 shows is harmless here.
:::

:::{prf:example} The weight on a mesh of equilateral triangles

Most of the example mesh is equilateral triangles of side $h$. Every angle is 60°, and $\cot 60° = 0.577$, so every edge has the same weight:

$$
\frac{d_e}{\ell_e} = \frac{1}{2} (0.577 + 0.577) = 0.577
$$

Each vertex has six triangles around it, each of area $0.433 h^2$, and takes a third of each, so its dual cell has area $w_v = 0.866 h^2$. With $h$ = 4 km that is 13.9 km². These two numbers reappear in section 4, where they turn the mesh Laplacian into something familiar.
:::

(design-meshax-operators)=
## 4. The operators

The example needs eight operations between a land mask and a map of sea surface height. The first two run once on the host. The next three are the model's right-hand side and are meshax's compiled kernels. The last three belong to other libraries. Each box names its owner and lists what goes in, what is fixed, and what comes out, with its shape and unit.

:::{tip} How to read a box

Each box below is one step, written as a function. Its rows are always in the same order:

- **in**: the data the step receives.
- **u**: inputs supplied from outside and not fitted, such as the land mask or the forcing.
- **θ**: parameters, the settings a person or an optimiser chooses. "none" means there is nothing to choose.
- **const**: fixed facts, such as the mesh tables and physical constants.
- **est**: intermediate results computed inside the step.
- **out**: what the step hands to the next one.

The numbered lines at the top of a box are its equations in the order they are computed, and each "eq." in a row points back to the line that produces it. The grey text under the name says which library would own the step. The three highlighted boxes are the heart of meshax. On a first read, look at the names and the arrows between boxes; the equations are explained one at a time after the chart.
:::

:::{card} ① Mask and topology

*`mx.build` · `mx.select_cells` · meshax, host, once*

$$
\Omega_c = \{ c : \text{the centroid of } c \text{ is in the sea} \} \tag{1}
$$

$$
\sigma_{ce} = \pm 1 \tag{2}
$$

$$
\partial \Omega_e = \{ e : e \text{ has exactly one cell} \} \tag{3}
$$

$$
\Omega_v^\circ = \Omega_v \setminus \{ v \in e : e \in \partial \Omega_e \} \tag{4}
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | triangles | `(cell₀, 3)` | int | sea and land |
| <span class="gs-role gs-role-ext">External input</span> | sea | `(cell₀,)` | bool | land mask at centroids, from geotoolz |
| <span class="gs-role gs-role-par">Parameter</span> | none |  |  | nothing to fit |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\Omega_c}$ | `cell_vertices (cell, 3)` | int | eq. 1 |
|  | $\rOut{\sigma_{ce}}$ | `cell_edges, cell_edge_sign (cell, 3)` | int | eq. 2 |
|  | $\rOut{\partial \Omega_e}$ | `edge_tag (edge,)` | int | eq. 3 |
|  | $\rOut{\Omega_v^\circ}$ | `interior (vertex,)` | bool | eq. 4 |
:::

*↓ measure every cell, dual cell and edge*

:::{card} ② Geometry

*`mx.plane_geometry` · meshax, host, once, float64*

$$
w_c = \frac{1}{2} \vert (\vect{s}_{v'} - \vect{s}_v) \times (\vect{s}_{v''} - \vect{s}_v) \vert \tag{1}
$$

$$
w_v = \sum_{c \ni v} w_c / 3 \tag{2}
$$

$$
d_e / \ell_e = \frac{1}{2} (\cot \gamma_e^- + \cot \gamma_e^+) \tag{3}
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{s}_v}$ | `(vertex, 2)` | m | $v, v', v''$ the corners of $c$ |
|  | $\rIn{\gamma_e^\pm}$ |  |  | angles, from the corners and the tables of ① |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{w_c}$ | `(cell,)` | m² | eq. 1 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{w_v}$ | `(vertex,)` | m² | eq. 2 |
|  | $\rOut{d_e / \ell_e}$ | `(edge,)` | — | eq. 3 |
:::

*↓ from potential vorticity to a streamfunction*

:::{card} ③ Invert potential vorticity

*`mx.solvers.solve_helmholtz` · meshax, on a gaussx operator*

$$
\mat{G} = \mat{B}_{ev}^\top \op{diag}(\vect{d} / \gvect{\ell}) \mat{B}_{ev} \tag{1}
$$

$$
(\mat{G} + L_d^{-2} \mat{W}) \gvect{\psi} = -\mat{W} \vect{q} \tag{2}
$$

$$
\psi_v = 0 \tag{3}
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{q}}$ | `(vertex,)` | s⁻¹ |  |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{L_d}$ | `()` | m |  |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{\mat{B}_{ev}}$ | `edge_vertices (edge, 2)` | int |  |
|  | $\rCon{\vect{d} / \gvect{\ell}}$, $\rCon{\mat{W}}$ | `(edge,), (vertex,)` | —, m² |  |
|  | $\rCon{\Omega_v^\circ, \partial \Omega_v}$ | `interior (vertex,)` | bool |  |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\mat{G}}$ | `(vertex, vertex)` | — | eq. 1, once |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\gvect{\psi}}$ | `(vertex,)` | m² s⁻¹ | eqs. 2, 3 |
:::

*↓ from the streamfunction to one flux per dual face*

:::{card} ④ Dual area flux

*`mx.dual_flux_from_streamfunction` · meshax*

$$
\bar{\psi}_c = \frac{1}{3} \sum_{v \in c} \psi_v \tag{1}
$$

$$
V_e = \bar{\psi}_{c^+} - \bar{\psi}_{c^-} \tag{2}
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\psi_v}$ | `(vertex,)` | m² s⁻¹ |  |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{c^-, c^+}$ | `edge_cells (edge, 2)` | int |  |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\bar{\psi}_c}$ | `(cell,)` | m² s⁻¹ | eq. 1 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{V_e}$ | `(edge,)` | m² s⁻¹ | eq. 2 |
:::

*↓ carry, diffuse and force the potential vorticity*

:::{card} ⑤ Tendency

*`mx.advect` · `mx.diffuse` · meshax; the sum is the model's*

$$
\hat{Q}_e = \frac{1}{2} (q_v + f_v + q_{v'} + f_{v'}) \tag{1}
$$

$$
\partial_t \vect{q} = \mat{W}^{-1} \mat{B}_{ev}^\top (\vect{V} \odot \hat{\vect{Q}}) - A_h \mat{W}^{-1} \mat{G} \vect{q} + \vect{F}_b \tag{2}
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{q}}$ | `(vertex,)` | s⁻¹ | $v, v'$ the ends of $e$ |
|  | $\rIn{\vect{V}}$ | `(edge,)` | m² s⁻¹ |  |
| <span class="gs-role gs-role-ext">External input</span> | $\rExt{\vect{F}_b}$ | `(vertex,)` | s⁻² | the forcing of day $b$ |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{A_h}$ | `()` | m² s⁻¹ |  |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{f_v}$ | `(vertex,)` | s⁻¹ | geophysix |
|  | $\rCon{\mat{B}_{ev}, \mat{G}, \mat{W}}$ |  |  | from ①, ③ and ② |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\hat{\vect{Q}}}$ | `(edge,)` | s⁻¹ | eq. 1 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\partial_t \vect{q}}$ | `(vertex,)` | s⁻² | eq. 2 |
:::

*↓ hand the tendency to a time stepper*

:::{card} ⑥ Time step

*`integrix.march.run` with RK3SSP · integrix*

$$
\vect{q}_{t+1} = \mathrm{RK3}(\vect{q}_t, \Delta t, r) \tag{1}
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{q}_t}$ | `(vertex,)` | s⁻¹ |  |
|  | $\rIn{r}$ |  |  | the right-hand side: boxes ③ to ⑤ as one function |
| <span class="gs-role gs-role-par">Parameter</span> | $\rPar{\Delta t}$ | `()` | s |  |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\vect{q}_{t+1}}$ | `(vertex,)` | s⁻¹ | eq. 1 |
:::

*↓ read the model where a satellite looked*

:::{card} ⑦ Observe

*`gaussx.fem_projector` or `functax.interp` · Core*

$$
\hat{\vect{y}}_p = \frac{f_0}{g} \mat{H}_p \gvect{\psi}_{t_p} \tag{1}
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\gvect{\psi}_{t_p}}$ | `(vertex,)` | m² s⁻¹ | at the step $t_p$ of pass $p$ |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{\mat{H}_p}$ | `(obs, vertex)` | — | three weights per row |
|  | $\rCon{f_0, g}$ | `(), ()` | s⁻¹, m s⁻² |  |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\hat{\vect{y}}_p}$ | `(obs,)` | m | eq. 1 |
:::

*↓ score the fit and move the coefficients*

:::{card} ⑧ Cost and minimisation

*vardax · argminax · inference layer*

$$
\mathcal{J}(\vect{z}) = \frac{1}{2} \sum_p \Vert \vect{y}_p - \hat{\vect{y}}_p \Vert^2_{\gmat{\Sigma}_{\varepsilon,p}^{-1}} + \frac{1}{2} \Vert \vect{z} \Vert^2 \tag{1}
$$

$$
\hat{\vect{z}} = \mathrm{argmin}_{\vect{z}} \mathcal{J}(\vect{z}) \tag{2}
$$

| Role | Symbol | Shape | Unit | Note |
|---|---|---|---|---|
| <span class="gs-role gs-role-in">Input</span> | $\rIn{\vect{y}_p}$ | `(obs,)` | m |  |
|  | $\rIn{\hat{\vect{y}}_p}$ | `(obs,)` | m | a function of $\vect{z}$ through ③ to ⑦ |
| <span class="gs-role gs-role-con">Constant</span> | $\rCon{\gmat{\Sigma}_{\varepsilon,p}}$ | `(obs, obs)` | m² |  |
| <span class="gs-role gs-role-est">Estimated</span> | $\rEst{\mathcal{J}}$ | `()` | — | eq. 1 |
| <span class="gs-role gs-role-out">Output</span> | $\rOut{\hat{\vect{z}}}$ | `(block, basis)` | — | eq. 2 |
:::

:::{tip} Where this is going

The next three subsections explain the mathematics inside the highlighted boxes. They answer three questions in turn. How is "how much is leaving this patch" computed on a mesh? Why does an ocean current in balance never pile water up? And how is "how different is this point from its neighbours" computed, which is what smoothing and the model's central equation both need?
:::

### Divergence and gradient are one matrix and its transpose

:::{tip} In plain words

**Divergence** answers: is more leaving this patch than arriving? Add up the flow out through every wall of the patch, subtract the flow in, and divide by the patch's area. Positive means the patch is a source, negative a sink, zero means it only passes things along.

**Gradient** answers: how fast does a value change from here to next door? Take the difference between two neighbours and divide by the distance between them.

On a mesh these two are the same table of +1 and −1 read in two directions, which is why the heading calls them a matrix and its transpose.
:::

Start from what a divergence means. For any flux $\vect{F}$ and any cell, Gauss's theorem says the integral of the divergence over the cell is what crosses its boundary:

$$
\int_c \nabla \cdot \vect{F} \mathrm{d}\vect{s} = \oint_{\partial c} \vect{F} \cdot \vect{n} \mathrm{d}l
$$

The finite-volume divergence is this statement with one number per edge, the flux through it. The same sentence holds for a vertex's dual cell and the dual faces around it. Written with the area fluxes $U_e$ and $V_e$ of the figure:

$$
(\nabla \cdot \vect{F})_c = \frac{1}{w_c} \sum_{e \in \partial c} \sigma_{ce} U_e
$$

$$
(\nabla \cdot \vect{F})_v = -\frac{1}{w_v} \sum_{e \ni v} [\mat{B}_{ev}]_{e,v} V_e
$$

In matrix form the cell divergence is $\mat{B}_{ce}$ and the vertex divergence is $-\mat{B}_{ev}^\top$, each scaled by an inverse area. The gradients are their transposes, scaled by inverse lengths. So integration by parts holds exactly on the mesh, which is the property an adjoint model needs, and it costs nothing: it is a transpose.

:::{prf:example} Divergence of one triangle

Take one 4 km triangle of the mesh, with area $w_c$ = 6.93 km². Suppose the flow out through its three edges is +300, +100 and −250 m² s⁻¹; the minus sign means the third edge carries flow in. The net outflow is $300 + 100 - 250 = 150$ m² s⁻¹, and the divergence is

$$
\frac{150 \ \mathrm{m^2\ s^{-1}}}{6.93 \times 10^{6} \ \mathrm{m^2}} = 2.2 \times 10^{-5} \ \mathrm{s^{-1}}
$$

The unit, per second, reads as "the fraction of the patch's contents that leaves each second". Had the three numbers been +300, −50 and −250, the answer would be zero: everything that came in went out.
:::

### Why the geostrophic current has no divergence

:::{tip} In plain words

Water in geostrophic balance flows along the contours of the height map and never across them (Background, idea 4). A flow that follows closed contours cannot pile water up anywhere: whatever enters a patch on one side leaves on the other. So its divergence should be exactly zero.

A careless scheme gets a small non-zero number here from rounding and approximation, and over thousands of time steps that false source or sink ruins a simulation. The point of this subsection is that the mesh tables make the zero exact, automatically, because of the loop identity of section 3.
:::

The current is $\vect{v} = \hat{\vect{k}} \times \nabla \psi$. Its flux across any curve from a point $\vect{a}$ to a point $\vect{b}$ is a difference of two streamfunction values, whatever the curve does in between:

$$
\int_{\vect{a}}^{\vect{b}} \vect{v} \cdot \vect{n} \mathrm{d}l = \psi(\vect{a}) - \psi(\vect{b})
$$

with $\vect{n}$ to the right of the direction of travel. Apply it to an edge, from tail to head, and to a dual face, from the centroid of $c^+$ to the centroid of $c^-$, with $\psi$ linear on each triangle:

$$
U_e = -[\mat{B}_{ev} \gvect{\psi}]_e
$$

$$
V_e = \bar{\psi}_{c^+} - \bar{\psi}_{c^-} = -[\mat{B}_{ce}^\top \bar{\gvect{\psi}}]_e
$$

The fluxes out of a cell then sum to $-\mat{B}_{ce} \mat{B}_{ev} \gvect{\psi} = \vect{0}$, and the fluxes out of an interior dual cell to $\mat{B}_{ev}^\top \mat{B}_{ce}^\top \bar{\gvect{\psi}} = \vect{0}$. On a boundary edge the missing cell's value is replaced by the edge-midpoint value $\frac{1}{2} (\psi_v + \psi_{v'})$, and where $\psi = 0$ on the boundary no flux crosses the coast.

:::{note} Running example

For a random $\gvect{\psi}$ with fluxes of order 2, the net flux out of every interior dual cell is at most 5.6 × 10⁻¹⁶. With $\psi = 0$ on the boundary the same holds at all 18 991 vertices, coast included.
:::

:::{prf:example} The square again, with a streamfunction on it

Put $\psi$ = 0, 10, 30, 20 on the four vertices of the two-triangle square of section 3. The flow across each edge is minus the difference of $\psi$ along it: −10, −30, −20, −20 and +10 for $e_0$ to $e_4$. Cell 0 has $e_0$ and $e_3$ with sign +1 and the diagonal $e_1$ with sign −1, so its net outflow is

$$
(-10) + (-20) - (-30) = 0
$$

and cell 1, with $e_1$ and $e_4$ at +1 and $e_2$ at −1, gives $(-30) + 10 - (-20) = 0$. Any four numbers give zero. The 30 that crosses the diagonal leaves one cell and enters the other.
:::

### Two Laplacians, and where gaussx's stiffness matrix comes from

:::{tip} In plain words

The **Laplacian** of a field at a point measures how much the point differs from the average of its surroundings. At the top of a hill it is negative, at the bottom of a dip positive, on a uniform slope zero. Two things in the model need it. Diffusion, which smooths a field by pulling every point towards its neighbours. And the link between height and potential vorticity, which is a Laplacian plus one extra term.

On a mesh it is "divergence of the gradient": take differences to the neighbours, weight each by how strongly the two are coupled, add them up, divide by the area. There is one version for numbers stored in triangles and one for numbers stored at vertices. The example uses the second.
:::

Compose divergence with gradient and there are two Laplacians, one for each placement.

::::{tab-set}

:::{tab-item} Cell field

$$
(\nabla^2 x)_c = \frac{1}{w_c} \sum_{e \in \partial c} \frac{\ell_e}{d_e} (x_{c'} - x_c)
$$

$$
\mat{L}_c = -\op{diag}(\vect{w}_c)^{-1} \mat{B}_{ce} \op{diag}(\gvect{\ell} / \vect{d}) \mat{B}_{ce}^\top
$$

Fluxes cross primal edges between cell centres $c$ and $c'$. Needs acute cells, so that $d_e > 0$.
:::

:::{tab-item} Vertex field

$$
(\nabla^2 \psi)_v = \frac{1}{w_v} \sum_{e \ni v} \frac{d_e}{\ell_e} (\psi_{v'} - \psi_v)
$$

$$
\mat{L}_v = -\mat{W}^{-1} \mat{B}_{ev}^\top \op{diag}(\vect{d} / \gvect{\ell}) \mat{B}_{ev} = -\mat{W}^{-1} \mat{G}
$$

Fluxes cross dual edges between vertices. Needs only a Delaunay mesh. This is the one the example uses.
:::
::::

The vertex one is not new: $\mat{G}$ is the P1 finite-element stiffness matrix that gaussx already assembles, and $\mat{W}$ is its lumped mass. That is the boundary with gaussx in one line. The two libraries reach the same matrices from different sides: gaussx from hat functions, to build the precision of a random field; meshax from fluxes, to step and invert physical operators with boundary conditions attached to tags.

:::{note} Running example

On the 18 991-vertex mesh, $\mat{B}_{ev}^\top \op{diag}(\vect{d} / \gvect{\ell}) \mat{B}_{ev}$ and the stiffness from `gaussx.fem_matrices` agree to 2 × 10⁻¹⁶ on a random vector, and $w_v$ equals gaussx's lumped mass to 4 × 10⁻¹⁶.
:::

:::{prf:example} The vertex Laplacian on equilateral triangles is the neighbours' average minus the centre

Use the two numbers from the end of section 3: every edge weight is 0.577 and every dual area is $0.866 h^2$. A vertex has six neighbours, so the formula in the right-hand card becomes

$$
(\nabla^2 \psi)_v = \frac{0.577}{0.866 h^2} \sum_{k=1}^{6} (\psi_k - \psi_v) = \frac{4}{h^2} (\bar{\psi}_\text{nb} - \psi_v)
$$

where $\psi_k$ are the six neighbouring values and $\bar{\psi}_\text{nb}$ is their average. With $h$ = 4 km, $4 / h^2 = 2.5 \times 10^{-7}$ m⁻². If the centre is at 100 m² s⁻¹ and its neighbours average 106, the Laplacian is $2.5 \times 10^{-7} \times 6 = 1.5 \times 10^{-6}$ s⁻¹: positive, because the centre sits in a dip. On an irregular mesh the six weights differ, and the cotangent formula is what supplies them.
:::

(design-meshax-model)=
## 5. The model and the assimilation

:::{tip} In plain words

This section has two halves. The first describes the ocean model: the rule that says how today's sea becomes tomorrow's. The second describes how that rule is combined with satellite data to make a map, and reports how well it worked. Background ideas 4 to 7 are the run-up to both.
:::

### The prior: quasi-geostrophic dynamics

Away from the equator, slow currents are in geostrophic balance: the sea surface tilts, and the current runs along its contours. The streamfunction is then the height itself, up to a constant, $\psi = g \eta / f_0$. What evolves is the potential vorticity, which combines the spin of the current with the stretching of the layer:

$$
q = \nabla^2 \psi - \frac{\psi}{L_d^2}
$$

The current carries the total vorticity $Q = q + f$, a weak diffusion removes what the mesh cannot resolve, and $F$ stands for everything the model leaves out:

$$
\partial_t q + \nabla \cdot (\vect{v} Q) = A_h \nabla^2 q + F
$$

:::{tip} Reading the two equations

The first equation is a definition. It says potential vorticity has two parts:

- $\nabla^2 \psi$ is the **spin** of the water. A dip in the height map (a Laplacian above zero) is water turning one way, a hill the other.
- $-\psi / L_d^2$ is the **stretching** of the layer: where the surface is raised the layer is thicker. The length $L_d$, the deformation radius, sets which part matters. Features much smaller than $L_d$ are mostly spin; much larger ones are mostly stretching.

The second equation is a ledger for $q$, of the kind in Background idea 3. Reading left to right:

- $\partial_t q$: how fast $q$ changes at a fixed place.
- $\nabla \cdot (\vect{v} Q)$: what the current carries away, net. $Q = q + f$ because the planet's own rotation $f$ is carried too, and $f$ grows towards the pole; this is what makes eddies drift west.
- $A_h \nabla^2 q$: a little smoothing, to remove wiggles smaller than the mesh can represent.
- $F$: a push from outside the model, such as wind. In the assimilation this is where the model is allowed to be wrong.
:::

One time step is therefore three moves: from $q$ find $\psi$ (box ③), from $\psi$ find the flow across every dual face (box ④), and use that flow to update $q$ (box ⑤).

On the mesh these are boxes ③ to ⑤. The elliptic equation is solved on the interior vertices with $\psi = 0$ on the boundary, which says no water crosses the coast. The transport uses the centred value $\hat{Q}_e$ on each dual face, and conserves the total $\sum_v w_v q_v$ because every $V_e \hat{Q}_e$ leaves one dual cell and enters another.

:::{admonition} Units check · From centimetres of height to a dimensionless time step
:class: note

| Expression | Check |
|---|---|
| $\psi = g \eta / f_0$ | $\mathrm{m\ s^{-2}} \cdot \mathrm{m} / \mathrm{s^{-1}} = \mathrm{m^2\ s^{-1}}$ → 0.058 m gives 6.0 × 10³ m² s⁻¹ |
| $q = \nabla^2 \psi - \psi / L_d^2$ | $\mathrm{m^2\ s^{-1}} / \mathrm{m^2} = \mathrm{s^{-1}}$ → $\psi / L_d^2$ = 2.7 × 10⁻⁵ s⁻¹ |
| $V_e = \bar{\psi}_{c^+} - \bar{\psi}_{c^-}$ | $\mathrm{m^2\ s^{-1}}$: a speed times a length |
| $\partial_t q_v = \frac{1}{w_v} [\mat{B}_{ev}^\top (\vect{V} \odot \hat{\vect{Q}})]_v$ | $\mathrm{m^{-2}} \cdot \mathrm{m^2\ s^{-1}} \cdot \mathrm{s^{-1}} = \mathrm{s^{-2}}$ |
| $A_h [\mat{G} \vect{q}]_v / w_v$ | $\mathrm{m^2\ s^{-1}} \cdot \mathrm{s^{-1}} / \mathrm{m^2} = \mathrm{s^{-2}}$ |
| $\frac{\Delta t}{w_v} \sum_{e \ni v} \max(\pm V_e, 0)$ | $\mathrm{s} \cdot \mathrm{m^{-2}} \cdot \mathrm{m^2\ s^{-1}} = 1$ → at most 0.66 with $\Delta t$ = 1 800 s |
| $\hat{y} = \frac{f_0}{g} \mat{H}_p \gvect{\psi}$ | ✓ s⁻¹ · m² s⁻¹ / m s⁻² = m, the unit of the altimeter data |
:::

### Shallow water, and why it is not run here

:::{tip} In plain words

The quasi-geostrophic model is a simplified ocean. It assumes the currents are always in balance with the height, so it needs only one unknown per point. The **shallow-water** model drops that assumption. It tracks the height and the two components of the current separately, which lets it represent fast waves and unbalanced motion, at the cost of three unknowns and a much smaller time step. You asked for either model; this subsection says why the page runs only the simpler one.
:::

The rotating shallow-water equations are the general model: a height $\eta$ and a current $\vect{v}$ that need not be in balance, coupled by the Coriolis force. Quasi-geostrophy is their limit for slow, balanced flow. The two put their unknowns in different places on a mesh.

::::{tab-set}

:::{tab-item} Quasi-geostrophic instance · run on this page

$$
\partial_t q + \nabla \cdot (\vect{v} Q) = A_h \nabla^2 q + F
$$

One scalar at vertices. Needs the vertex Laplacian, an elliptic solve and the dual flux. Every piece is in the first release.
:::

:::{tab-item} Shallow-water instance · not run

$$
\partial_t \eta + \nabla \cdot ((H + \eta) \vect{v}) = 0
$$

$$
\partial_t \vect{v} + (\zeta + f) \hat{\vect{k}} \times \vect{v} = -\nabla (g \eta + \frac{1}{2} \Vert \vect{v} \Vert^2)
$$

Height at cells, the normal current at edges. The Coriolis term needs the tangential current rebuilt from the normal ones, which on a mesh is a reconstruction of its own.
:::
::::

$H$ is the resting depth of the layer and $\zeta$ the relative vorticity. The height equation is box ⑤ on cells, with the divergence of section 4. The momentum equation is where the work is, and it is the reason decision D5 keeps the edge-normal placement for a second release.

### From a model to a map

The model alone is not a map. Started from the wrong sea it gives the wrong answer with great confidence. What it provides is a rule: once the sea at the start of the window is known, the sea at every later time follows. So the unknowns shrink from "the height everywhere at every time" to "the height everywhere at the start".

Two refinements make it work in practice.

- **Fewer knobs.** The starting map has 18 991 values, more than the data can pin down in the gaps. So it is built from 901 smooth bumps, and only their weights are fitted. Section 6 describes the bumps.
- **A model that is allowed to be wrong.** No model is exact. If it is treated as exact (a **strong constraint**), every mismatch with the data is blamed on the starting map. If it is given a correctable push each day, written in the same bumps (a **weak constraint**), the fit can blame the model too. Both are tried below.

The box that follows states this as a probability model, in the five steps used across these pages: what is uncertain, how it factors, what is minimised, what is assumed, and the formula that results. The key line is the last one, the cost $\mathcal{J}$. Its first term is "how badly does the model run miss the satellite data, measured in units of the data's noise". Its other terms are "how extreme are the knob settings". Minimising it balances the two.

::::{admonition} Model · Mapping as inference: a quasi-geostrophic prior with errors in a basis
:class: tip

**1 · Joint**

Everything in the window: the heights $\vect{y}_{1:P}$ the satellites measured, and the coefficients $\vect{z} = (\vect{z}_0, \vect{z}_1, \ldots, \vect{z}_B)$ that fix the initial state and the forcing. The model's parameters are fixed, after the semicolon.

$$
p(\vect{y}_{1:P}, \vect{z}; L_d, A_h) = p(\vect{z}) p(\vect{y}_{1:P} \mid \vect{z}; L_d, A_h)
$$

**2 · Factorisation** *(uses [A1](#design-meshax-a1), [A3](#design-meshax-a3))*

Given the coefficients the trajectory $\vect{q}_{0:T}$ is determined, and each pass depends on the state at its own time only:

$$
p(\vect{y}_{1:P}, \vect{z}) = p(\vect{z}_0) \prod_{b=1}^{B} p(\vect{z}_b) \prod_{p=1}^{P} p(\vect{y}_p \mid \vect{q}_{t_p}(\vect{z}))
$$

**3 · Objective**

The map is the trajectory at the most probable coefficients. Write the negative log posterior as a cost over $\vect{z}$:

$$
\mathcal{J}(\vect{z}) = -\sum_{p=1}^{P} \log p(\vect{y}_p \mid \vect{q}_{t_p}(\vect{z})) - \log p(\vect{z}_0) - \sum_{b=1}^{B} \log p(\vect{z}_b)
$$

$$
\hat{\vect{z}} = \mathrm{argmin}_{\vect{z}} \mathcal{J}(\vect{z})
$$

Nothing so far is Gaussian or quasi-geostrophic. The next step says what is assumed.

**4 · Assumptions**

:::{prf:assumption} A1 · Quasi-geostrophic dynamics
:label: design-meshax-a1

The state steps by boxes ③ to ⑥, with the forcing of the current day:

$$
\vect{q}_{t+1} = \mathrm{RK3}(\vect{q}_t, \Delta t, r(\cdot; \vect{F}_{b(t)}))
$$

*Breaks for fast or unbalanced motion: tides, internal waves, the narrow shelf. A shallow-water prior fixes it at several times the cost.*
:::

:::{prf:assumption} A2 · Errors live in a basis
:label: design-meshax-a2

The initial streamfunction and the forcing are combinations of the same functions:

$$
\gvect{\psi}_0 = s_\psi \gmat{\Phi} \vect{z}_0
$$

$$
\vect{F}_b = s_F \gmat{\Phi} \vect{z}_b
$$

$$
\vect{z}_0, \vect{z}_b \sim \mathcal{N}(\vect{0}, \mat{I})
$$

*Breaks below the finest scale of the basis. Here that leaves 0.46 cm unrepresentable (section 6). The scales $s_\psi$ and $s_F$ are hand-set.*
:::

:::{prf:assumption} A3 · Independent Gaussian noise
:label: design-meshax-a3

$$
\vect{y}_p \mid \vect{q}_{t_p} \sim \mathcal{N}(\frac{f_0}{g} \mat{H}_p \gvect{\psi}_{t_p}, \gmat{\Sigma}_{\varepsilon,p})
$$

*Breaks for SWOT, whose errors are correlated along and across the swath. A non-diagonal $\gmat{\Sigma}_{\varepsilon,p}$ fixes it, and is gaussx's to provide.*
:::

:::{prf:assumption} A4 · Closed basin
:label: design-meshax-a4

$\psi = 0$ on every boundary vertex, coast and open sea alike. (Wrong on the 95 open edges, where water does cross. A prescribed boundary streamfunction on the `open` tag fixes it.)
:::

**5 · Result** *(uses [A1](#design-meshax-a1), [A2](#design-meshax-a2), [A3](#design-meshax-a3), [A4](#design-meshax-a4))*

The cost is a sum of squares, with the dynamics inside the first term:

$$
\mathcal{J}(\vect{z}) = \frac{1}{2} \sum_{p=1}^{P} \Vert \vect{y}_p - \frac{f_0}{g} \mat{H}_p \gvect{\psi}_{t_p}(\vect{z}) \Vert^2_{\gmat{\Sigma}_{\varepsilon,p}^{-1}} + \frac{1}{2} \Vert \vect{z}_0 \Vert^2 + \frac{1}{2} \sum_{b=1}^{B} \Vert \vect{z}_b \Vert^2
$$

It is not quadratic, because the trajectory depends on $\vect{z}$ through the nonlinear transport. It is minimised by a quasi-Newton method with the gradient from reverse-mode differentiation through all 288 steps. Setting every $\vect{z}_b = \vect{0}$ gives the strong-constraint problem, where the model is taken as perfect.

**Where**

| Symbol | Meaning | Space | Unit |
|---|---|---|---|
| $\vect{y}_p$ | heights of pass $p$, at step $t_p$ | $\mathbb{R}^{N_p}$ | m |
| $\vect{z}_0$, $\vect{z}_b$ | coefficients of the initial state and of the forcing of day $b$ | $\mathbb{R}^{D_z}$ | — |
| $\gmat{\Phi}$ | the multiscale basis, zero on the boundary | $\mathbb{R}^{N_v \times D_z}$ | — |
| $s_\psi$, $s_F$ | prior scales: 5 cm of height as a streamfunction; 5 × 10⁻¹² s⁻² | $\mathbb{R}_{>0}$ | m² s⁻¹, s⁻² |
| $r$ | the right-hand side of boxes ③ to ⑤ | $\mathbb{R}^{N_v} \to \mathbb{R}^{N_v}$ | s⁻¹ → s⁻² |
| $\mat{H}_p$ | barycentric read of a vertex field at the points of pass $p$ | $\mathbb{R}^{N_p \times N_v}$ | — |
| $\gmat{\Sigma}_{\varepsilon,p}$ | noise covariance: (3 cm)² on nadir points, (2 cm)² on SWOT pixels | $\mathbb{R}^{N_p \times N_p}$ | m² |
| $\mathcal{J}$ | cost: the negative log posterior of the coefficients | $\mathbb{R}$ | — |
::::

### What the prototype measured

:::{tip} How to read the tables

All errors below are in centimetres of sea surface height, averaged over the whole sea. The true field has hills and dips of 5.8 cm (rms), so a map with 5.8 cm of error is no better than a blank page, and a map with 1 cm of error has the eddies in the right places with small mistakes in their shape. The four rows are: no map at all; a single frozen map fitted to all six days of data, with no model; the model treated as exact; and the model with a daily correction.
:::

Four maps of the same six days, scored against the truth at every vertex and every half hour. The error is the area-weighted rms difference in sea surface height. 77 % of the sea area is touched by at least one pass, 70 % by SWOT.

| Map | Coefficients | Whole window | Where no pass looked | Last step | Misfit per observation |
|---|---|---|---|---|---|
| No map | 0 | 5.77 cm | 4.39 cm | 5.82 cm | — |
| Static fit | 901 | 1.15 cm | 1.71 cm | 1.19 cm | 1.10 |
| Perfect model | 901 | 1.13 cm | 1.79 cm | 1.07 cm | 1.04 |
| Daily forcing | 6 307 | 1.07 cm | 1.73 cm | 1.00 cm | 1.02 |

"No map" is a flat sea. The static fit is one field in the basis for all six days. "Perfect model" fits $\vect{z}_0$ only, with the quasi-geostrophic model taken as exact. "Daily forcing" fits $\vect{z}_0$ and the six $\vect{z}_b$. The misfit is twice the observation term of the cost over the 111 355 observations; 1 means the map fits the data to within its noise. Each model fit took 80 quasi-Newton iterations and about 15 minutes on CPU.

| Error by day (cm) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| Static fit, then held fixed | 1.42 | 1.21 | 1.06 | 1.00 | 1.02 | 1.13 | 1.36 | 1.55 | 1.74 |
| Perfect model, then run forward | 1.32 | 1.20 | 1.10 | 1.04 | 1.02 | 1.05 | 1.12 | 1.20 | 1.30 |
| Daily forcing, then run forward | 1.27 | 1.15 | 1.05 | 0.99 | 0.97 | 0.99 | 1.04 | 1.10 | 1.17 |

Days 1 to 6 are the window, averaged over each day. Days 7 to 9 have no data: the value is the error at the end of that day, with the static map held fixed and the model run on from its analysis (the forced one with the mean of its six daily forcings).

- **Inside the window the dynamics add little.** The forced fit is 6 % better than the static one. The true field moves by only 1.9 cm in six days and SWOT alone sees 70 % of the sea, so a single field already explains most of the data.
- **After the window they add a lot.** Three days past the last pass the static map is off by 1.74 cm and the forced model by 1.17 cm. A static basis has no way to move an eddy; the prior does.
- **The forcing is partly recovered.** The mean of the six fitted forcings correlates 0.55 with the true one, at 30 % of its amplitude. The prior on the coefficients pulls it towards zero, and six days of heights constrain a vorticity source only weakly.
- **The first guess matters.** Started from a flat sea, the perfect-model fit was at 1.60 cm after 60 iterations, worse than the static map. Started from the static fit it reached 1.13 cm. The inference layer needs a preconditioner or a staged solve, and that is vardax's problem, not meshax's.
- **None of them fills the gaps well.** Where no pass looked the error stays near 1.7 cm in all three. Currents of 0.2 m s⁻¹ carry information about 100 km in six days, which is not enough to cover what the tracks miss.

(design-meshax-multiscale)=
## 6. Multiscale: in the mesh, in the basis, in time

:::{tip} In plain words

**Multiscale** means handling large and small features with different tools instead of one size for everything. The sea has both: basin-wide slopes hundreds of kilometres across and eddies of a few tens. Three things in the example come in more than one size: the triangles (small near the coast, large offshore), the bumps the map is built from (wide ones for the broad shape, narrow ones for the detail), and time (a half-hour step for the model, a one-day block for its correction).
:::

The example is multiscale in three places, and they belong to three libraries.

### In the mesh: resolution follows the coast

Boundary currents, islands and the shelf need fine cells; the open basin does not. The mesh spacing $h$ is a function of the distance to land, here a step:

$$
h(\vect{s}) = \begin{cases} 4 \ \mathrm{km} & \text{within 40 km of land} \\ 8 \ \mathrm{km} & \text{elsewhere} \end{cases}
$$

The vertices are two nested equilateral lattices: every 8 km point is also a 4 km point. A Delaunay triangulation joins them, and the land mask then removes cells. Nesting matters beyond tidiness, because a coarse mesh whose vertices are a subset of the fine one gives the transfer operators a multigrid solver or a multiresolution analysis needs.

:::{note} Running example

36 472 edges are 4 km long, 18 330 are 8 km, and 713 join the two lattices. The mesh has 36 516 cells where a uniform 4 km mesh of the same sea would have about 73 000. Angles run from 30° to 120°; 410 cells (1.1 %) are obtuse, all in the transition. The time step is set by the 4 km cells.
:::

### In the basis: one level per scale, and kernels that respect the coast

:::{tip} In plain words

A **basis function** is one smooth bump on the sea, centred somewhere, fading away from its centre. A map is built by adding many bumps, each multiplied by its own weight; the weights are the knobs of the fit. Wide bumps can only make broad shapes, so narrow ones are added on top, level by level, like sketching with a thick brush first and a fine one after.

The bumps here are made by letting a drop of dye diffuse on the mesh for a short while. Dye cannot cross land, so neither can a bump. The table below shows what each added level buys.
:::

The initial state and the forcing are written in $D_z = 901$ functions at three ranges $\rho_l$ = 80, 40 and 20 km. Each function is what two implicit diffusion steps make of a point source at a centre vertex $v_d$, scaled to a peak of one:

$$
\gvect{\phi}_d \propto (\mat{W} + \frac{\rho_l^2}{4} \mat{G})^{-1} \mat{W} (\mat{W} + \frac{\rho_l^2}{4} \mat{G})^{-1} \vect{e}_{v_d}
$$

$\vect{e}_{v_d}$ is the unit vector of the centre vertex. The centres sit on a lattice of spacing $1.5 \rho_l$. Because the diffusion runs on the mesh, with no flux through the coast, a function spreads through the water and around land. A bump defined by straight-line distance would reach across an island or a peninsula and tie together waters that never meet.

:::{note} Running example

A 40 km function centred 25 km north of Mallorca has the value 0.0011 at a point 111 km away on the south side of the island, and 0.0135 at a point 107 km away across open water: twelve times less, for the same distance. At 80 km the two values are 0.038 and 0.155.
:::

| Levels used | Functions | Part of the true height the basis cannot represent |
|---|---|---|
| 80 km | 45 | 3.84 cm |
| 80 and 40 km | 219 | 1.64 cm |
| 80, 40 and 20 km | 901 | 0.46 cm |

The last column is the rms residual of the area-weighted least-squares projection of the true initial height, whose rms is 5.75 cm. It is a floor: no amount of data gets a map in this basis below 0.46 cm.

**Who owns it.** The operator $\mat{W} + \frac{1}{4} \rho_l^2 \mat{G}$ with its coast is meshax's, as a gaussx sparse operator. The solves are gaussx and lineax. The basis as an object, with its centres and levels, is functax's; if the model library ties it to its own diffusion operator, as somax does with its Weaver–Courtier basis, the model owns the tie. Used with two arguments as a covariance, it is a kernellib kernel.

### In time: a forcing that changes daily

The forcing is constant within a day and free between days, so the control has $B + 1 = 7$ blocks of 901 coefficients. The step is 30 minutes, the forcing block one day, the window six days. The blocks are vardax's control transform; meshax sees one forcing field per step.

### Not done here

- **Sub-mesh data.** SWOT pixels are 2 km and the mesh is 4 to 8 km, so several pixels fall in one cell and $\mat{H}_p$ reads each at a point. An observation operator that averages over a cell or a footprint is the right one, and is functax's conservative scheme extended to mesh polygons.
- **Transfer between levels.** The nested lattices give a prolongation from the 8 km vertices to the 4 km ones. It is proposed as `mx.hierarchy`, for multigrid and for multiresolution bases, and was not prototyped.

(design-meshax-numerics)=
## 7. Numerics: what the measurements say

:::{tip} In plain words

This section is the evidence. A scheme on a mesh makes promises: nothing is lost, the balanced current creates no false sources, two libraries that compute the same matrix agree. Each row of the first table tests one promise by running the prototype and measuring how far it is from keeping it.

Most of the results are numbers like 10⁻¹⁵. A computer stores about 16 significant digits, so 10⁻¹⁵ or 10⁻¹⁶ is "zero, to the last digit the machine can hold", usually called **round-off**. A result of that size means the promise is kept exactly. A result like 10⁻² would mean it is only approximately kept and improves with a finer mesh.
:::

| Measured on the example mesh | Result |
|---|---|
| Stiffness and lumped mass against `gaussx.fem_matrices` | 2 × 10⁻¹⁶, 4 × 10⁻¹⁶ |
| Smallest cotangent weight: interior edges; boundary edges | −1 × 10⁻¹⁴; −0.29 (75 negative) |
| Net dual flux of a geostrophic current, relative to one flux | 3 × 10⁻¹⁶ |
| Uniform current carrying a linear field, error of the tendency at interior vertices | 4 × 10⁻¹⁴ |
| Drift of total potential vorticity over 480 steps, relative to $\sum_v w_v \vert q_v \vert$ | −4 × 10⁻¹⁵ |
| Inversion: sparse LU of 17 509 unknowns, fill, time per solve, residual | 1.27 M non-zeros, 7 ms, 1 × 10⁻¹⁵ |
| Largest Courant number at 1 800 s | 0.66 |
| JAX model against the NumPy model after 24 steps | 2 × 10⁻¹⁵ |
| Gradient of the cost: reverse mode against a centred difference | 2 × 10⁻⁹ |
| One cost and gradient, 288 steps and 864 solves each way, on CPU | 10 s |

:::{tip} What each row checks

- **Stiffness and lumped mass against gaussx**: the page's flux-based matrices and gaussx's finite-element ones are the same.
- **Smallest cotangent weight**: whether any pair of neighbours is coupled with the wrong sign, which would make smoothing do the opposite of smoothing.
- **Net dual flux**: the balanced current creates or destroys no water in any dual cell.
- **Uniform current carrying a linear field**: a case simple enough to know the answer; the scheme gets it exactly.
- **Drift of total potential vorticity**: the ledger of Background idea 3 balances over a long run.
- **Inversion**: how expensive it is to get $\psi$ from $q$, and how exactly the equation is solved.
- **Courant number**: the fraction of a dual cell's contents that leaves in one time step. Below 1 the step is safe.
- **JAX against NumPy**: the same model written for two array libraries gives the same answer.
- **Gradient of the cost**: the automatically computed "which way to turn the knobs" matches a slow, brute-force estimate.
- **One cost and gradient**: how long one turn of the fitting loop takes.
:::

The points below draw the consequences for the design. Three terms recur. A triangle is **obtuse** if one angle exceeds 90°, and **acute** otherwise. A mesh is **Delaunay** if its triangles are as close to equilateral as its points allow; technically, no vertex lies inside the circle through another triangle's corners. And the **adjoint** is the computation that runs the model backwards to get the gradient of the cost.

- **Delaunay matters more than acute.** On a Delaunay mesh every interior cotangent weight is non-negative, so the inversion matrix has the sign pattern that keeps the solve free of spurious extrema, obtuse cells included. A cell-centred scheme with circumcentres would have negative lengths on the 410 obtuse cells. That is why the example sits at vertices, and it changed my lean on decisions D5 and D6.
- **Boundary edges are not covered by Delaunay.** 75 coast edges have a negative weight. They join two boundary vertices, so they never enter the inversion, where boundary values are fixed. They do enter the diffusion term at the coast, as a small anti-diffusion between two coastal vertices. meshax should clip them or drop tangential diffusion on tagged edges, and say which.
- **The centred median-dual transport is exact for linear fields.** That holds at every interior vertex, including those next to the coast and those in the 4 to 8 km transition, so grading costs no consistency. It is not monotone; the diffusion $A_h$ is what keeps it clean. `Upwind` and limited reconstructions are the alternative strategies.
- **The adjoint of the inversion is the same solve.** The matrix is symmetric, so reverse mode needs one more solve per forward solve and no stored iterations. The prototype wraps a SciPy factorisation in a custom vector-Jacobian product. meshax should give the same behaviour through lineax's implicit differentiation, and must never differentiate through the iterations of a Krylov solver.
- **JAX has no sparse direct factorisation.** The choices are preconditioned conjugate gradients on a gaussx operator, or a host factorisation behind a callback as here. The second is faster on CPU for a fixed matrix and does not run on an accelerator. This is decision D10.
- **Vertex sums need a scatter.** A cell has three edges, so cell sums are a gather into a `(cell, 3)` table. A vertex has a varying number of edges, so vertex sums use `pipekit_array.arrays.add_at` on NumPy and `jax.ops.segment_sum` on JAX, or a padded `vertex_edges` table with zeros in the padding.
- **Topology and masks are static, geometry is differentiable.** The integer tables, tags and masks are concrete host arrays, so `jit` sees fixed shapes. The metric arrays are float leaves. Changing the connectivity is not differentiable, so remeshing inside a compiled loop is out of scope.
- **Geometry is float64 on the host,** computed once, and the operators cast to the field's dtype, as gridax does with its metrics.

### Closed-form checks on a sphere

:::{tip} In plain words

The Mediterranean example has no known exact answer, so it can show that promises are kept but not how *accurate* the operators are. For that, the same operators were run on spheres, where exact answers exist. The table shows the error at four mesh sizes, each twice as fine as the last. An error that halves from one row to the next is "first order"; one that does not shrink at all has a problem that a finer mesh will not cure. "ℓ²" is the error averaged over the whole mesh and "max" is the worst single point.
:::

The example has no exact solution to compare with, so the operators were also run on test meshes that do: functax's icospheres at levels 3 to 6, with the degree-2 harmonic as the field (its Laplacian is −6 times itself on the unit sphere), and a cosine bell carried once around a 20 480-cell icosphere by solid-body rotation (the first test of Williamson et al., 1992). These use the cell placement.

| Level | $\sqrt{\bar{w}_c}$ | Divergence ℓ² | Cell ∇² ℓ² | Cell ∇² max | Vertex ∇² ℓ² | Vertex ∇² max |
|---|---|---|---|---|---|---|
| 3 | 0.0991 | 1.31 × 10⁻² | 5.2 × 10⁻² | 9.7 × 10⁻² | 2.1 × 10⁻² | 1.2 × 10⁻¹ |
| 4 | 0.0495 | 6.48 × 10⁻³ | 3.5 × 10⁻² | 9.8 × 10⁻² | 1.0 × 10⁻² | 1.2 × 10⁻¹ |
| 5 | 0.0248 | 3.24 × 10⁻³ | 2.4 × 10⁻² | 9.8 × 10⁻² | 5.0 × 10⁻³ | 1.3 × 10⁻¹ |
| 6 | 0.0124 | 1.62 × 10⁻³ | 1.7 × 10⁻² | 9.8 × 10⁻² | 2.5 × 10⁻³ | 1.3 × 10⁻¹ |

Errors are relative. The vertex columns use the median-dual area, as the example does.

- **The divergence is first order in both norms.**
- **The cell Laplacian converges at half order in ℓ² and not at all pointwise.** The two-point flux is exact where the dual edge crosses the primal one, which on triangles is off the midpoint. Up- and down-pointing triangles err with opposite signs, the checkerboard known from triangular C-grids.
- **The vertex Laplacian is first order in ℓ² and stalls pointwise at 12 to 13 %.** With the Voronoi dual area in place of the median one the maximum drops to 2.7 % on the same stiffness. For an inversion, where the operator is applied in its weak form, the median dual is the consistent choice and matches gaussx. For a Laplacian applied pointwise, such as the diffusion term, the Voronoi area is more accurate where the mesh allows it.
- **Transport conserves to round-off** (drift below 10⁻¹⁵ over 2 880 steps). After one revolution first-order upwind keeps 23 % of the bell's peak and a limited second-order scheme 90 %, with relative ℓ² errors of 0.74 and 0.057.

(design-meshax-api)=
## 8. The API proposal

The package follows the stack's rule for where a name sits: primitives take plain arrays with the geometry passed in, operators take the data structures, and strategies are small objects that an operator is configured with. Structures and primitives install with NumPy; the same lines run on JAX arrays.

| Module | Rung | Holds | Extra |
|---|---|---|---|
| `meshax.mesh` | ⓪ structure | `TriMesh` (and later `PolyMesh`, padded); `from_triangles`, `icosphere`, `validate` | — |
| `meshax.mask` | ⓪ ① | `select_cells` from a boolean per cell; `clean` (largest basin, no pinch vertices); edge tags and `tag_edges`; `interior` and `boundary_loops`; wet and dry cells for a mask that changes | — |
| `meshax.topology` | ① primitive | edges from cells, the four tables, cell and vertex neighbours, the incidence matrices as sparse operators, reordering for locality | — |
| `meshax.geometry` | ⓪ ① | `MeshGeometry`; `plane_geometry`, `sphere_geometry`; dual rules `MedianDual`, `VoronoiDual`; `quality` | — |
| `meshax.fields` | ⓪ ① | `MField`, a field with its placement (cell, edge or vertex), as gridax's `CField`; moves between placements; the cell gradient of a vertex field | — |
| `meshax.boundary` | ② strategy | conditions attached to a tag: `Wall`, `Outflow`, `Dirichlet`, `Periodic` | — |
| `meshax.operators` | ① primitive | `divergence`, `gradient`, `curl`, `laplacian` at cells and vertices; `stiffness_apply`; `area_flux_from_streamfunction`, `dual_flux_from_streamfunction`; `courant_number`; area-weighted sums and means | — |
| `meshax.schemes` | ② ④ | strategies `Centred`, `Upwind`, `Muscl`, `LeastSquares`, `BarthJespersen`, `Venkatakrishnan`; algorithms `reconstruct`, `advect`, `diffuse` | — |
| `meshax.solvers` | ① ④ | `stiffness_operator`, `helmholtz_operator` as gaussx `SparseOperator`s restricted to the interior; `solve_poisson`, `solve_helmholtz` with an implicit adjoint | `jax` |
| `meshax.hierarchy` | ⓪ ① | nested levels of a mesh; prolongation and restriction between them | — |
| `meshax.build` | ④ algorithm | host-side meshing: `lattice` with a spacing function, `triangulate`, `refine`, `smooth` | `scipy` |
| `meshax.remap` | ④ algorithm | mesh ↔ grid and mesh ↔ points plans, built on functax schemes | `scipy` |
| `meshax.pipekit` | ⑤ step | pipekit Operators over the primitives, as `gridax.pipekit` | `pipekit` |

:::{tip} How to read this section

The table above uses the stack's ladder of roles. A **structure** holds data (the mesh). A **primitive** is a plain function on arrays (a divergence). A **strategy** is a small interchangeable choice (which scheme carries a field across a face). An **algorithm** combines primitives and strategies into a complete task (advect a field). A **step** wraps one for use in a pipeline. "Extra" is the optional install that a module needs.

The code blocks that follow are sketches, not working code: they show the intended shape of the API. Each is read in the same way:

- The first comment lists the array sizes by name, so `(N_v,)` means "one value per vertex".
- Above each line, in order: a marker saying whether the name exists today or is proposed, the equation the line computes, and the shape of the result.
- A type such as `Float[Array, "*batch edge"]` reads as "an array of floats with one value per edge, and any number of leading axes".
- The long quoted block under each function is its documentation: the equation it implements, the steps, and what goes in and out.
:::

### Structures

Two frozen dataclasses, registered as pytrees the way gridax's grids are. The integers, tags and masks are static metadata; the coordinates and the metric arrays are leaves. In the sketches every `meshax` name is marked `proposed`, and the symbols are those of the table in section 2.

```{code-block} python
# Shapes: N_v vertices (vertex); N_e edges (edge); N_c cells (cell); D_s = 2 or 3 (dim)
# Units:  [m] metres

# proposed (meshax)
@pytree_dataclass
class TriMesh:
    """A triangle mesh as data: where the vertices are and what touches what.

    The integer tables are the incidence matrices in gather form,

        [B_ev]_{e,v} = ±1   ⇔  edge_vertices[e] = (tail, head)
        σ_ce = [B_ce]_{c,e}  ⇔  cell_edges[c, k] = e and cell_edge_sign[c, k] = σ_ce

    so B_ce B_ev = 0 holds by construction. Land is not stored: a boundary
    is where ``edge_cells`` holds −1, and ``edge_tag`` says which boundary.

    Attributes:
        vertices: Vertex coordinates S, in one frame with no CRS.
        cell_vertices: The three vertices of each cell, counter-clockwise.
        edge_vertices: The tail and head of each edge, with tail < head.
        edge_cells: The cells c⁻ (σ = +1) and c⁺ (σ = −1) of each edge; −1
            where a boundary edge has no cell on that side.
        cell_edges: The three edges of each cell, in walking order.
        cell_edge_sign: σ_ce for those edges; 0 in a padded slot.
        edge_tag: The boundary tag of each edge; 0 on an interior edge.
        tag_names: The name of each tag, such as "coast" and "open".
    """

    vertices: Float[Array, "vertex dim"]
    cell_vertices: Int[np.ndarray, "cell 3"]
    edge_vertices: Int[np.ndarray, "edge 2"]
    edge_cells: Int[np.ndarray, "edge 2"]
    cell_edges: Int[np.ndarray, "cell 3"]
    cell_edge_sign: Int[np.ndarray, "cell 3"]
    edge_tag: Int[np.ndarray, " edge"]
    tag_names: tuple[str, ...]

    @property
    def interior(self) -> Bool[np.ndarray, " vertex"]:
        """The vertices that touch no boundary edge.

            Ω_v° = Ω_v ∖ {v ∈ e : e ∈ ∂Ω_e}

        Returns:
            True at an interior vertex.
        """
        ...

# proposed (meshax)
@pytree_dataclass
class MeshGeometry:
    """The metric of a mesh: every size an operator divides or multiplies by.

    Attributes:
        mesh: The mesh these arrays measure.
        cell_area: w_c, the quadrature weight of each cell.
        vertex_area: w_v, the area of each vertex's dual cell, by the dual rule.
        edge_length: ℓ_e, the length of each edge.
        edge_weight: d_e / ℓ_e = ½ (cot γ_e⁻ + cot γ_e⁺), the cotangent weight.
        cell_centre: s_c, the centroid or the circumcentre, by the dual rule.
        edge_centre: s_e, the midpoint of each edge.
        edge_normal: n_e, the unit normal pointing from c⁻ to c⁺.
    """

    mesh: TriMesh
    cell_area: Float[Array, " cell"]
    vertex_area: Float[Array, " vertex"]
    edge_length: Float[Array, " edge"]
    edge_weight: Float[Array, " edge"]
    cell_centre: Float[Array, "cell dim"]
    edge_centre: Float[Array, "edge dim"]
    edge_normal: Float[Array, "edge dim"]
```

### Primitives

A primitive takes arrays and returns an array. These three are boxes ③ to ⑤ in code, and the prototype runs them in this form; the operator of the same name unpacks a `MeshGeometry` and calls them. $\vect{x}$ is any vertex field. `scatter_add(values, index, size)` is the array namespace's sum of values by index: `add_at` on NumPy, `segment_sum` on JAX.

```{code-block} python
# Shapes: N_v vertices (vertex); N_e edges (edge); N_c cells (cell); any leading axes (*batch)
# Units:  [x] the field's unit; [ψ] = m² s⁻¹

# proposed (meshax)
def stiffness_apply(
    vertex_value: Float[Array, "*batch vertex"],
    edge_vertices: Int[Array, "edge 2"],
    edge_weight: Float[Array, " edge"],
) -> Float[Array, "*batch vertex"]:
    """Apply the stiffness matrix to a vertex field, without building it.

        [G x]_v = ∑_{e∋v} (d_e/ℓ_e) (x_v − x_{v'})

    Algorithm:
        1. Difference the field along every edge, head minus tail.
        2. Scale by the cotangent weight.
        3. Subtract the result at the tail and add it at the head.

    Args:
        vertex_value: x_v.
        edge_vertices: The tail and head of each edge.
        edge_weight: d_e / ℓ_e.

    Returns:
        [G x]_v, in the field's unit.
    """
    tail = edge_vertices[:, 0]
    head = edge_vertices[:, 1]
    # [B_ev x]_e = x_head − x_tail
    # (*batch, N_v) → (*batch, N_e)                                  [x]
    edge_difference = vertex_value[..., head] - vertex_value[..., tail]
    # (d_e/ℓ_e) [B_ev x]_e
    # → (*batch, N_e)                                                [x]
    edge_flux = edge_weight * edge_difference
    # G x = B_evᵀ diag(d/ℓ) B_ev x
    # (*batch, N_e) → (*batch, N_v)                                  [x]
    at_head = scatter_add(edge_flux, head, vertex_value.shape[-1])
    at_tail = scatter_add(edge_flux, tail, vertex_value.shape[-1])
    return at_head - at_tail

# proposed (meshax)
def dual_flux_from_streamfunction(
    streamfunction: Float[Array, "*batch vertex"],
    cell_vertices: Int[Array, "cell 3"],
    edge_vertices: Int[Array, "edge 2"],
    edge_cells: Int[Array, "edge 2"],
) -> Float[Array, "*batch edge"]:
    """The area flux of a non-divergent current through every dual face.

        V_e = ψ̄_{c⁺} − ψ̄_{c⁻},   ψ̄_c = (1/3) ∑_{v∈c} ψ_v

    Algorithm:
        1. Average the streamfunction over the corners of every cell.
        2. On a boundary edge, use the edge-midpoint value for the missing cell.
        3. Difference the two sides of every edge.

    Args:
        streamfunction: ψ_v.
        cell_vertices: The three vertices of each cell.
        edge_vertices: The tail and head of each edge.
        edge_cells: The cells c⁻ and c⁺ of each edge; −1 where there is none.

    Returns:
        V_e, positive from the tail's dual cell to the head's.
    """
    # ψ̄_c = (1/3) ∑_{v∈c} ψ_v
    # (*batch, N_v) → (*batch, N_c, 3) → (*batch, N_c)                [ψ]
    corner_value = streamfunction[..., cell_vertices]
    cell_mean = einx.mean("... cell [corner]", corner_value)
    # ½ (ψ_tail + ψ_head)
    # → (*batch, N_e)                                                [ψ]
    end_value = streamfunction[..., edge_vertices]
    midpoint = einx.mean("... edge [end]", end_value)
    # ψ̄ on each side, the midpoint where a side has no cell
    # → (*batch, N_e), (*batch, N_e)                                 [ψ]
    minus_side = xp.where(edge_cells[:, 0] >= 0, cell_mean[..., edge_cells[:, 0]], midpoint)
    plus_side = xp.where(edge_cells[:, 1] >= 0, cell_mean[..., edge_cells[:, 1]], midpoint)
    # V_e = ψ̄_{c⁺} − ψ̄_{c⁻}
    # → (*batch, N_e)                                                [ψ]
    return plus_side - minus_side

# proposed (meshax)
def vertex_divergence(
    dual_transport: Float[Array, "*batch edge"],
    edge_vertices: Int[Array, "edge 2"],
    vertex_area: Float[Array, " vertex"],
) -> Float[Array, "*batch vertex"]:
    """The net outflow from every dual cell, per unit area.

        (∇·F)_v = −(1/w_v) [B_evᵀ T]_v,   T_e the transport through dual face e

    Algorithm:
        1. Add each transport at its tail vertex, where it leaves.
        2. Subtract it at its head vertex, where it arrives.
        3. Divide by the dual area.

    Args:
        dual_transport: T_e, positive from the tail's dual cell to the head's.
        edge_vertices: The tail and head of each edge.
        vertex_area: w_v.

    Returns:
        (∇·F)_v, in the transport's unit per square metre.
    """
    tail = edge_vertices[:, 0]
    head = edge_vertices[:, 1]
    # ∑ of T_e over the edges leaving v, and over those arriving
    # (*batch, N_e) → (*batch, N_v), (*batch, N_v)
    leaving = scatter_add(dual_transport, tail, vertex_area.shape[-1])
    arriving = scatter_add(dual_transport, head, vertex_area.shape[-1])
    # (∇·F)_v = (leaving − arriving) / w_v
    # → (*batch, N_v)
    return (leaving - arriving) / vertex_area
```

`xp` is the array namespace of the inputs, from `pipekit_array.arrays.namespace_of`, as in gridax.

### Strategies

| Protocol | Must provide | Implementations |
|---|---|---|
| `DualRule` | the cell centre and $w_v$ | `MedianDual` (centroids; positive on any mesh; matches gaussx), `VoronoiDual` (circumcentres; orthogonal fluxes; needs acute cells) |
| `Reconstruction` | the value a face carries, from the field and the flux | `Centred`, `Upwind`, `Muscl(gradient, limiter)` |
| `GradientRule` | a gradient per cell or vertex, from the field and its neighbours | `GreenGauss`, `LeastSquares` |
| `Limiter` | a factor in $[0, 1]$ that keeps a reconstruction inside its neighbours' range | `BarthJespersen` (strict, not smooth), `Venkatakrishnan` (smooth, so better behaved under `grad`), `Unlimited` |
| `EdgeCondition` | the flux through, or the value on, a tagged boundary edge | `Wall`, `Outflow`, `Dirichlet`, `Periodic` |

(design-meshax-examples)=
## 9. API examples, on the running example

:::{tip} In plain words

These five scripts are the running example written as a user would write it if meshax existed. They follow the pipeline of section 4 in order: make the mesh, define the model and run it, build the bumps, read the model where the satellites looked, and score the fit. Reading only the comments above each line gives the story; the code under each comment is the proposed call.
:::

Five scripts, one per stage of the mapping problem. Lines marked `today` call names that ship; `today*` means the name ships and the prototype did the same step with its own code. The symbols are those of sections 2 and 5.

### A. From a land mask to a graded mesh

`distance_to_land` and `is_sea` are functions of map coordinates that geotoolz provides from a coastline or a raster mask; meshax never sees the CRS.

```{code-block} python
import meshax as mx

# Shapes: N_v = 18,991 (vertex); N_e = 55,515 (edge); N_c = 36,516 (cell); 71,263 candidate cells
# Units:  [m] metres on the map plane

# proposed (meshax)
# h(s) = 4 km within 40 km of land, 8 km elsewhere
spacing = mx.build.Graded(fine=4.0e3, coarse=8.0e3, band=40.0e3, distance=distance_to_land)

# proposed (meshax)
# two nested equilateral lattices, then a Delaunay triangulation
# → (35,961, 2) points, (71,263, 3) triangles over sea and land      [m]
points = mx.build.lattice(bounds, spacing)
covering = mx.build.triangulate(points)

# user
# sea_c = [the centroid of c is in the sea]
# (71,263, 2) → (71,263,) bool
sea = is_sea(mx.cell_centroids(covering))

# proposed (meshax)
# Ω_c = {c : sea_c}; then keep the largest basin and remove pinch vertices
# → TriMesh with N_c = 36,516 cells
mesh = mx.select_cells(covering, sea, boundary_tag="coast")
mesh = mx.clean(mesh)

# proposed (meshax)
# retag the boundary edges that lie on the edge of the box and in open water
# → 1,387 edges "coast", 95 edges "open"
mesh = mx.tag_edges(mesh, on_box_edge, tag="open")

# proposed (meshax)
# w_c, w_v = ∑_{c∋v} w_c/3, ℓ_e, d_e/ℓ_e = ½ (cot γ_e⁻ + cot γ_e⁺)
# → (N_c,), (N_v,), (N_e,), (N_e,)                                  m², m², m, —
geometry = mx.plane_geometry(mesh, dual=mx.MedianDual())

# proposed (meshax)
# smallest and largest angle, obtuse cells, negative edge weights, islands
report = mx.quality(geometry)
```

:::{note} Running example

The prototype's report: angles 30° to 120°, 410 obtuse cells, no negative weight on an interior edge, 75 on boundary edges, 10 boundary loops. Building the mesh takes 1.5 s.
:::

### B. The quasi-geostrophic right-hand side, and a forward run

```{code-block} python
import meshax as mx
from integrix import march

# Shapes: N_v = 18,991 (vertex); N_e = 55,515 (edge); T = 288 steps
# Units:  [q] = s⁻¹; [ψ] = m² s⁻¹

# proposed (meshax): a gaussx SparseOperator on the interior vertices, factorised once
# A = G + W / L_d², with ψ = 0 on every tagged edge
# → (17,509, 17,509) sparse, symmetric positive definite
helmholtz = mx.solvers.helmholtz_operator(
    geometry, shift=1.0 / deformation_radius**2, boundary={"coast": mx.Dirichlet(0.0), "open": mx.Dirichlet(0.0)}
)

# user: this function is the model, and belongs to the model library
def tendency(
    time: Float[Array, ""],
    vorticity: Float[Array, " vertex"],
    forcing: Float[Array, " vertex"],
) -> Float[Array, " vertex"]:
    """The rate of change of potential vorticity at every vertex.

        ∂q/∂t = W⁻¹ B_evᵀ (V ⊙ Q̂) − A_h W⁻¹ G q + F

    Algorithm:
        1. Invert q for the streamfunction ψ.
        2. Turn ψ into the area flux V through every dual face.
        3. Carry the total vorticity Q = q + f with the centred scheme.
        4. Add the diffusion of q and the forcing.

    Args:
        time: t, unused because nothing depends on it explicitly.
        vorticity: q_v.
        forcing: F_v.

    Returns:
        ∂q_v/∂t, in s⁻².
    """
    # proposed (meshax), on today (lineax) with an implicit adjoint
    # (G + W / L_d²) ψ = −W q on Ω_v°, ψ = 0 on ∂Ω_v
    # (N_v,) → (N_v,)                                                [ψ]
    streamfunction = mx.solvers.solve_helmholtz(helmholtz, -geometry.vertex_area * vorticity)
    # proposed (meshax)
    # V_e = ψ̄_{c⁺} − ψ̄_{c⁻}
    # (N_v,) → (N_e,)                                                m² s⁻¹
    dual_flux = mx.dual_flux_from_streamfunction(streamfunction, geometry)
    # proposed (meshax)
    # −(∇·(v Q))_v = W⁻¹ B_evᵀ (V ⊙ Q̂), with Q̂_e = ½ (Q_v + Q_v')
    # (N_v,), (N_e,) → (N_v,)                                        s⁻²
    total_vorticity = vorticity + coriolis
    transport = mx.advect(total_vorticity, dual_flux, geometry, at="vertex", scheme=mx.Centred())
    # proposed (meshax)
    # A_h ∇²q = −A_h W⁻¹ G q
    # (N_v,) → (N_v,)                                                s⁻²
    diffusion = mx.diffuse(vorticity, geometry, at="vertex", diffusivity=diffusivity)
    return transport + diffusion + forcing

# today (integrix)
# q_{t+1} = RK3(q_t, Δt, r), 288 times
# (N_v,) → (N_v,)                                                    [q]
final_vorticity = march.run(
    march.RK3SSP(), tendency, 0.0, initial_vorticity, 1800.0, 288, args=forcing
)
```

`mx.advect` returns the tendency $-\nabla \cdot (\vect{v} Q)$, so the three terms add. `march.run` was run for this page with `RK2Heun` on a mesh tendency; the prototype steps the model above with its own three-stage loop, which is the same scheme as `RK3SSP`. Passing the daily forcing through `args` is the simplest wiring, and one the model library would replace with its own forcing term.

### C. The multiscale basis, and the same mesh in the Core libraries

gaussx and kernellib take the mesh as two arrays. The first line is the hand-off; the rest builds one level of the basis of section 6.

```{code-block} python
import functax as fx
import gaussx as gx
import meshax as mx

# Shapes: N_v = 18,991 (vertex); N_c = 36,516 (cell); D_l functions at level l (basis)

# today (gaussx)
# W = diag(w_v) with w_v = ∑_{c∋v} w_c/3,   G = B_evᵀ diag(d/ℓ) B_ev
# (N_v, 2), (N_c, 3) → (N_v, N_v) diagonal, (N_v, N_v) sparse PSD     m², —
mass, stiffness = gx.fem_matrices(mesh.vertices, mesh.cell_vertices)

# proposed (meshax)
# centres v_d on a lattice of spacing 1.5 ρ_l, snapped to the nearest vertex
# → (D_l,) int
centres = mx.build.lattice_vertices(mesh, spacing=1.5 * correlation_range)

# today* (gaussx, lineax)
# φ_d ∝ (W + ρ_l²/4 G)⁻¹ W (W + ρ_l²/4 G)⁻¹ e_{v_d}
# (D_l,) → (N_v, D_l)
diffusion = mass + (correlation_range**2 / 4.0) * stiffness
basis_level = mx.solvers.diffusion_kernels(diffusion, mass, centres, passes=2)

# proposed (functax): the basis as an object, with its levels
# Φ = [Φ_80 km, Φ_40 km, Φ_20 km], zero on ∂Ω_v
# → (N_v, 901)
basis = fx.basis.Multilevel(levels=(basis_80, basis_40, basis_20), mask=mesh.interior)
```

:::{note} Running example

`gx.fem_matrices` was run on this mesh and agrees with the page's stiffness to 2 × 10⁻¹⁶. The kernels were computed with a SciPy factorisation: 901 functions, two solves each. Where `diffusion_kernels` should live is open; it is a solve, so it could equally be a gaussx recipe.
:::

### D. Reading the model along the tracks

```{code-block} python
# Shapes: N_p points of pass p (obs); N_v = 18,991 (vertex)
# Units:  [η] = m

# today* (gaussx)
# [H_p]_{n,v} = the barycentric weight of vertex v at point s_n; three per row
# (N_p, 2) → (N_p, N_v) sparse operator
observe = gx.fem_projector(mesh.vertices, mesh.cell_vertices, pass_points)

# today (gaussx)
# ŷ_p = (f_0 / g) H_p ψ_{t_p}
# (N_v,) → (N_p,)                                                    [η]
predicted_height = (coriolis_reference / gravity) * observe.mv(streamfunction)
```

**Gap.** `fem_projector` finds the containing triangle by testing every triangle against every point, which for an 18 000-pixel SWOT pass on 36 516 cells is about 7 × 10⁸ tests. The prototype used a search tree instead. Point location on a mesh needs an index, and that index belongs with functax's location code, shared by gaussx (decision D3). A point outside the mesh, on land or beyond the box, has no triangle and is dropped, which is the observation mask.

### E. The cost and its gradient

```{code-block} python
import jax

# Shapes: D_z = 901 (basis); B + 1 = 7 blocks (block); P = 30 passes; T = 288 steps

# user: the cost is the inference layer's; shown here as a plain function
def cost(coefficients: Float[Array, "block basis"]) -> Float[Array, ""]:
    """The negative log posterior of the basis coefficients.

        J(z) = ½ ∑_p ‖y_p − (f_0/g) H_p ψ_{t_p}(z)‖²_{Σ_ε⁻¹} + ½ ‖z‖²

    Algorithm:
        1. Build the initial vorticity from z_0 and the daily forcings from z_b.
        2. Run the model over the window, keeping ψ at every step.
        3. Read ψ at each pass, and sum the squared, noise-scaled misfits.
        4. Add the prior term.

    Args:
        coefficients: z, block 0 for the initial state and blocks 1..B for the forcing.

    Returns:
        J(z), dimensionless.
    """
    ...

# today (jax)
# J(z) and ∇_z J(z), by reverse mode through 288 steps and 864 solves
# (7, 901) → (), (7, 901)
value, gradient = jax.value_and_grad(cost)(coefficients)
```

The cost, the split of $\vect{z}$ into blocks and the minimiser are vardax and argminax's. I did not check their current APIs for this page, so the sketch stops at a plain function. What meshax owes them is in the function's body: every operator differentiable, and the inversion with an implicit adjoint.

(design-meshax-boundaries)=
## 10. Boundaries: who owns what

:::{tip} In plain words

The stack is many small libraries, and each piece of code should have exactly one home. This section decides the homes. One rule does most of the work: the libraries are stacked in layers, and a library may use the ones below it but never the ones above. meshax would sit in the middle. So the mathematical libraries at the bottom (functax, gaussx, kernellib) cannot call meshax, and anything they need from a mesh has to be handed to them as plain arrays.

The diagram shows the layers. The first table walks the running example step by step and names the owner of each step. The second lists, neighbour by neighbour, what stays with them and what would be meshax's. The third is a quick test for new code.
:::

The import rule decides most of it. functax, gaussx, kernellib and pyrox are Core; meshax is GeoNumerics; a layer never imports the one above. So anything a Core library needs from a mesh must either live in Core or arrive as plain arrays.

```{code-block} text
  GeoModels    sesmax · plumax
                  │   equations, forcing, the model's state
                  ▼
  GeoStack     geoarray · geoops · xrops
                  │   CRS, land masks, UGRID files, carriers
                  ▼
  GeoNumerics  diagnostix · tracerax        (tier 2 and up)
                  │
                  ▼
               meshax   gridax   spectraldiffx   (tier 1)
                  │
                  ▼
               geophysix                         (tier 0)
  ════════════════╪═══════════ no import upward
                  ▼
  Core         vardax · argminax        costs, minimisers
               pyrox-lgm ─▶ kernellib ─▶ gaussx
                    │           │
                    └───────────┴──────▶ functax
               integrix · pipekit-array

  across the line, downward only:
    mesh.vertices, mesh.cell_vertices   (vertex, dim), (cell, 3)
```

### The example, box by box

| Step | Owner | Why |
|---|---|---|
| The coastline, its projection, the land mask as a function | geotoolz | it has a CRS |
| ① Lattice, triangulation, cell selection, tags, interior mask | meshax | it creates and edits topology |
| ② Areas, dual areas, cotangent weights | meshax, on functax's corner geometry | the per-triangle kernel is shared with gaussx and kernellib (D3) |
| ③ The Helmholtz operator with its boundary tags | meshax | a physical operator with conditions on tagged edges |
| ③ The sparse storage and the solve | gaussx, lineax | sparse linear algebra |
| ④ ⑤ Dual flux, transport, diffusion | meshax | fluxes between dual cells |
| The equations: which terms, which parameters, the state | sesmax | it names physical processes |
| $f_0$, $\beta$, $g$ | geophysix | constants of the planet |
| ⑥ The Runge–Kutta march and its checkpointed adjoint | integrix | it advances a state in time |
| The basis as an object with levels | functax | a basis is a function space |
| ⑦ Point location and barycentric weights | functax, wrapped by gaussx | needs only vertices and triangles |
| The noise covariance, correlated for SWOT | gaussx | a structured Gaussian |
| ⑧ The cost, the control blocks, the minimiser | vardax, argminax | variational machinery |
| The map as a product with coordinates and metadata | geoarray | a carrier |

### The ownership map

| Neighbour | The neighbour owns | meshax owns | The line |
|---|---|---|---|
| functax | the mesh as a function space: `icosphere`, `mesh_vertex_areas`, `spherical_polygon_area`; point location and barycentric reads (`Delaunay`); conservative overlap weights (`Conservative`); bases and eigenbases; the triangle's corner geometry | edges, neighbours and the dual; tags and masks; fluxes; mesh building and quality | if it needs only vertices and triangles and returns weights, a basis or an integral, it is functax's. If it needs an edge or a tag, it is meshax's. |
| gaussx | matrices for inference: `fem_matrices`, `fem_projector`, `spde_precision`, `SparseOperator`, the solvers and their tags | physical operators with boundary conditions, and their application to fields; the choice of dual | a matrix that becomes a precision or feeds a Gaussian is gaussx's. meshax returns its sparse operators as gaussx `SparseOperator`s and never defines its own sparse type. |
| kernellib | kernels and features: `mesh_graph`, `MeshMatern`, `MeshHeat`, `MeshLaplaceFeatures`; the `Graph` type | nothing that returns a covariance | anything with two arguments $k(\vect{s}, \vect{s}')$ is kernellib's. |
| pyrox | priors and model components: `SPDE(mesh=…)` | nothing | pyrox reaches a mesh only through gaussx and kernellib. |
| vardax, argminax | costs, control transforms, background terms, minimisers | differentiable operators and solves | meshax never sees an observation or a cost. |
| gridax | structured grids, their masks over a rectangle, ghost rings, stencils, FFT and multigrid solvers | everything addressed through a table instead of a slice | if the neighbour of a cell is found by adding one to an index, it is gridax's. Shared: scalar limiters and Riemann fluxes (D7). |
| geophysix | the sphere and the ellipsoid, constants, Coriolis | metric arrays on a given body | meshax takes `earth=` and holds no radius of its own. |
| integrix | time steppers, `march.run`, `stable_step`, adjoints of long loops | tendencies and the Courant number | meshax never loops over time. |
| tracerax, diagnostix | particles; named diagnostics | the velocity a particle reads on a mesh; the difference operators | vorticity as a diagnostic is diagnostix's; `curl` is meshax's. |
| geoarray, geoops, xrops | the CRS, land masks and coastlines as data, file formats, carriers with named dims | CRS-free arrays | reading a UGRID file and reprojecting a coastline happen in geotoolz, which then passes coordinate arrays and booleans down. |
| sesmax, plumax | equation sets, forcing, vertical structure, the model's state, model-tied bases | the discretisation they call | if it names a physical process, it is a model's. |

### Where does X go?

| The new code… | Goes to |
|---|---|
| reads a field at scattered points, given vertices and triangles | functax |
| returns quadrature weights or a basis on the mesh | functax |
| returns a matrix that will be a precision, or be factorised for a Gaussian | gaussx |
| is a kernel, a feature map or a graph construction | kernellib |
| is a cost, a control transform or a minimiser | vardax, argminax |
| needs an edge, a neighbour table, a normal, a tag or a mask on the mesh | meshax |
| computes a flux, or must conserve a total | meshax |
| applies or inverts a physical operator with a boundary condition | meshax, on gaussx's algebra |
| creates, cuts, refines, smooths or grades a mesh | meshax |
| slices a rectangular array or assumes a ghost ring | gridax |
| advances a state in time | integrix |
| opens a file, holds a CRS, or says where the land is | geoarray and the geotoolz operators |
| names a physical process or a forcing | sesmax or plumax |

(design-meshax-decisions)=
## 11. Decisions to make

:::{tip} In plain words

These are the open questions, each with the choices, the one I would pick, and what picking it costs. They are ordered from the most structural (where the library sits) to the most technical (how one equation is solved). D1 to D4 can be read without the mathematics; D5, D6 and D10 depend on sections 4 and 7.
:::

Ten choices where there are real options. Each has my lean and what it costs; none is settled. D5 and D6 changed with this example, and D10 is new.

(design-meshax-d1)=
### D1 · Layer: GeoNumerics, not Core

**Options.** (A) GeoNumerics tier 1, beside gridax. (B) Core, so gaussx and kernellib can import it. (C) Split: a mesh type in Core, the schemes in GeoNumerics.

**Lean: A.** The Core libraries need two arrays and already take them. B would put finite-volume schemes under the Gaussian libraries, and C creates the second mesh type that D2 argues against. The cost of A is that Core can never call `meshax.build`; a user builds the mesh and passes the arrays down.

(design-meshax-d2)=
### D2 · One mesh type, in meshax

**Options.** (A) functax adds the `Mesh` type its design page plans, and meshax extends it. (B) meshax owns the only type; functax keeps taking `Points` plus `simplices=`, and Core functions keep taking arrays.

**Lean: B.** It follows your own rule that primitives take arrays and operators take structures: everything in Core that touches a mesh is a primitive. A functax `Mesh` holding two arrays adds a name and no behaviour. The cost is that functax's design page changes, and that a Core function can never ask a mesh for its tags.

(design-meshax-d3)=
### D3 · One home for the triangle's corner geometry and for point location

**Context.** Areas and cotangents are computed in functax (`_corner_geometry`), gaussx (`_local_geometry`) and kernellib (`mesh_graph`), and point location in both functax and gaussx, by brute force in each. All agree numerically. meshax would be a fourth.

**Options.** (A) Leave them, add a fourth. (B) Make functax's kernels public, give its point location a spatial index, and have gaussx, kernellib and meshax call them. (C) meshax owns them.

**Lean: B.** C is impossible under D1. B is already the direction of the functax design page, which says gaussx's projector is rebuilt on functax geometry. It makes gaussx import functax, which it does not today. This is Core work, the SWOT example needs the index, and it can go ahead before meshax exists.

(design-meshax-d4)=
### D4 · One package, like gridax

**Options.** (A) One package with extras. (B) `meshax-core` on NumPy and `meshax-ops` on JAX, as the layer map's placeholder still shows.

**Lean: A.** gridax went from B to A on 26 Nov, and the operators need no JAX. The placeholder on the layer map should become one box.

(design-meshax-d5)=
### D5 · Which placement first: vertices

**Options.** (A) Cell scalars with fluxes on primal edges. (B) Vertex scalars with fluxes on dual faces. (C) Both, plus edge-normal vectors and the Coriolis reconstruction a shallow-water model needs.

**Lean: B first, A with it where it is cheap, C second.** The first version of this page led with cells. The masked, graded mesh has 410 obtuse cells, which the cell scheme with circumcentres cannot use, and every existing consumer in the stack (gaussx, kernellib, functax, pyrox) already keeps its unknowns at vertices. B needs only a Delaunay mesh. The cost is that the shallow-water model you asked about waits for C.

(design-meshax-d6)=
### D6 · Median dual by default

**Options.** (A) Voronoi dual (circumcentres) always. (B) Median dual (centroids) always. (C) A `DualRule` strategy, median by default, Voronoi on request with an error naming the obtuse cells.

**Lean: C.** The median dual has positive areas on any mesh, equals gaussx's lumped mass, and gives a transport that is exact for linear fields. The Voronoi dual is more accurate for a pointwise Laplacian (2.7 % against 12.6 % on the sphere test) and is what a two-point cell flux requires, so it must stay available.

(design-meshax-d7)=
### D7 · What is shared with gridax

**Context.** gridax exports `minmod`, `van_leer`, `superbee`, `mc`, `upwind_flux` and `rusanov_flux`. A mesh scheme can reuse the Riemann fluxes as they are. Its limiters are different functions: they bound a multi-dimensional gradient, where gridax's limit a ratio of slopes along a grid line. Masks are not shared at all: gridax's are arrays over a rectangle, meshax's are tags.

**Options.** (A) meshax imports gridax for the flux functions. (B) Copy them. (C) Move the shared scalar functions to a small module both import.

**Lean: A, when the first system of equations needs a Riemann flux.** The quasi-geostrophic model needs none. Both libraries are in the same repo, so the import is cheap, and it keeps the finitevolX name free as you wanted.

(design-meshax-d8)=
### D8 · How much mesh generation

**Options.** (A) None: read meshes others built. (B) Nested lattices with a spacing function, SciPy's Delaunay, cell selection by a mask, cleaning, smoothing. (C) Constrained triangulation that follows a coastline exactly, through an external mesher.

**Lean: B in the `scipy` extra, C behind its own extra.** B is what built the example in 1.5 s, and its coast is a staircase at the 4 km spacing, which is the resolution of the model anyway. C gives a smooth coast and needs a constrained mesher: Gmsh is GPL, which your licence rule confines to an optional extra with lazy imports; Triangle's licence restricts commercial use. Which mesher to wrap is a research task of its own.

(design-meshax-d9)=
### D9 · When to start, and with what

**Context.** Your rule is a second consumer. The Core libraries consume meshes but, under D1 and D2, only as arrays. No design page names a consumer of unstructured model output yet.

**Options.** (A) Wait for a model that needs transport on a mesh. (B) Start with what has consumers today: building, masks, quality, the structures. (C) Start with this page's example as the acceptance test.

**Lean: B, then C.** pyrox-lgm's `SPDE`, kernellib's mesh kernels and gaussx's FEM functions all need a mesh someone else made, so B has three users on day one. C adds the inversion operator, the dual flux and the vertex transport, which is a few hundred lines in the prototype, and gives sesmax a coast-fitted quasi-geostrophic prior to assimilate with.

(design-meshax-d10)=
### D10 · How the elliptic solve is done under JAX

**Options.** (A) Preconditioned conjugate gradients on a gaussx `SparseOperator`, through lineax. (B) A host sparse factorisation behind a callback with a hand-written adjoint, as the prototype does. (C) Both, behind one `solve_helmholtz`.

**Lean: C, with A as the default.** A runs on any device and needs a preconditioner to be competitive; the cotangent matrix is well suited to algebraic multigrid, which the stack does not have. B took 7 ms per solve here and is exact, and it does not run on an accelerator or under `vmap` without care. The interface is the same, and the adjoint is implicit in both.

(design-meshax-release)=
## 12. First release, and its tests

:::{tip} In plain words

The first table splits the proposal into what a first version would contain and what waits. The second turns every measurement on this page into a test the library would run automatically: each row names something that must hold, and the number the prototype got.
:::

| In | Out, for later |
|---|---|
| `TriMesh`, `MeshGeometry` on the plane and the sphere; both dual rules; `quality` | `PolyMesh`, hexagonal cells |
| `select_cells`, `clean`, `tag_edges`, `interior`, `boundary_loops` | wetting and drying; masks that change in time |
| `build.lattice` with a spacing function, `triangulate`, `smooth`; `icosphere` | constrained (coastline) meshing; adaptive refinement |
| divergence, gradient, curl and Laplacian at vertices and cells; both streamfunction fluxes | edge-normal vectors, Coriolis reconstruction, shallow water |
| `Centred`, `Upwind`, `Muscl`; `advect`, `diffuse`; `Wall`, `Dirichlet`, `Outflow` | systems of equations, Riemann fluxes |
| `stiffness_operator`, `helmholtz_operator`, the two solves with an implicit adjoint | algebraic multigrid; `hierarchy` transfer operators |
| hand-off tests against functax, gaussx and kernellib | mesh ↔ grid conservative remap; footprint-averaging observation operators |

Every number on this page is a test with a closed-form or cross-library oracle:

| Test | Oracle | Prototype result |
|---|---|---|
| Euler characteristic with a mask | $N_v - N_e + N_c = 1 - N_\text{island}$ | −8 = 1 − 9 |
| Boundary of a boundary | $\mat{B}_{ce} \mat{B}_{ev} = \mat{0}$ | 0 exactly |
| Areas | $\sum_v w_v = \sum_c w_c$; $4 \pi R^2$ on a sphere | equal; 2 × 10⁻¹⁶ |
| Delaunay sign | every interior cotangent weight ≥ 0 | smallest −1 × 10⁻¹⁴ |
| Stiffness, cross-library | `gaussx.fem_matrices`; `kernellib.mesh_graph`; functax's eigenvalues | 2 × 10⁻¹⁶; 9 × 10⁻¹⁶; 7 × 10⁻¹⁴ |
| Non-divergent current, primal and dual | net flux zero in every cell and every dual cell | 6 × 10⁻²⁰ s⁻¹; 3 × 10⁻¹⁶ |
| Linear exactness of the vertex transport | a uniform current carrying a linear field | 4 × 10⁻¹⁴ |
| Inversion round trip | $q \to \psi \to q$ on the interior | 2 × 10⁻¹⁵ |
| Conservation over 480 steps | $\sum_v w_v q_v$ constant with no forcing | −4 × 10⁻¹⁵ |
| Adjoint | reverse mode against a centred difference of the cost | 2 × 10⁻⁹ |
| Backend equality | JAX model against NumPy model, 24 steps | 2 × 10⁻¹⁵ |
| Kernel and coast | a diffusion kernel is smaller behind an island than across open water at the same distance | 0.0011 against 0.0135 |
| Sphere: order of the divergence; solid-body rotation | error halves per level; the initial field after one revolution | 1.31 → 0.16 × 10⁻²; ℓ² 0.057 |
| Twin experiment | the map beats a static fit of the same basis | 1.07 against 1.15 cm in the window; 1.17 against 1.74 cm three days later |

(design-meshax-glossary)=
## Glossary

Adjoint
: The computation that carries sensitivities backwards through a model, giving the gradient of a cost with respect to every input in about the time of one extra model run.

Altimeter
: A satellite radar that measures the height of the sea surface. Nadir altimeters measure along a line; SWOT measures two 50 km strips.

Basis function
: One of a fixed set of smooth shapes that are added together, each with its own weight, to build a field.

Boundary condition
: The rule applied at the edge of the domain, such as "no water crosses the coast".

Cell
: One triangle of the mesh.

Conservative
: A scheme in which whatever leaves one cell enters another, so that totals are preserved exactly.

Coriolis parameter
: $f$, the local strength of the planet's rotation; zero at the equator and largest at the poles. $f_0$ is its value at the centre of the domain and $\beta$ its rate of change northward.

Cost
: The number a fit tries to make small: the misfit to the data plus a penalty on unlikely settings.

Cotangent weight
: The strength of the coupling between two neighbouring vertices, computed from the two angles opposite their shared edge.

Courant number (CFL)
: The fraction of a cell's contents that the flow removes in one time step. Explicit schemes need it below about 1.

Data assimilation
: Combining a model with observations to estimate the state of a system. 4D-Var is the variant that fits a whole time window at once by minimising a cost.

Deformation radius
: $L_d$, the length scale at which rotation and stratification balance; it sets the size of ocean eddies. About 15 km in the Mediterranean example.

Delaunay
: A triangulation in which no vertex lies inside the circle through the corners of any triangle. It avoids thin triangles as far as the points allow.

Dirichlet condition
: A boundary condition that fixes the value of the unknown on the boundary.

Divergence
: Net outflow from a small region, per unit area.

Dual cell, dual face
: The patch of the domain that belongs to one vertex, and the piece of its boundary shared with one neighbouring vertex. The median dual is built from edge midpoints and triangle centroids; the Voronoi dual from circumcentres.

Elliptic solve
: Solving an equation in which every point depends on every other at once, such as finding $\psi$ from $q$. It is a large linear system.

Finite volume
: A numerical method that tracks the amount of a quantity in each cell and the fluxes between cells.

Flux
: The amount of something crossing a boundary per unit time.

Forcing
: A term in a model that pushes the state from outside, such as wind.

Geostrophic balance
: The balance between the slope of the sea surface and the Coriolis force, in which currents flow along lines of equal height.

Gradient
: The rate of change of a field in space; also, the slope of a cost with respect to its inputs.

Helmholtz equation
: A Laplacian plus a multiple of the unknown, set equal to a known field. The equation that links $\psi$ to $q$ has this form.

Incidence matrix
: A table of +1, −1 and 0 recording which mesh elements touch and with what orientation.

Laplacian
: A measure of how much a value differs from the average of its surroundings.

Lumped mass
: A diagonal matrix holding the area that belongs to each vertex.

Mask
: A true/false array marking which elements are in use, for example sea and not land.

Mesh
: A division of a domain into simple cells, here triangles, together with the record of how they connect.

Potential vorticity
: $q$, the spin of the water corrected for the stretching of the layer. The flow carries it, and it determines the streamfunction.

Prior
: What is assumed about the unknown before looking at the data.

Quasi-geostrophic (QG)
: A simplified ocean model for slow, balanced flow, with potential vorticity as its one unknown.

Reverse mode
: The way automatic differentiation computes a gradient by running the calculation backwards. It is how the adjoint is obtained without writing it by hand.

rms
: Root mean square: the typical size of a quantity that takes both signs.

Round-off
: The error from storing numbers with about 16 digits. Results of 10⁻¹⁵ or smaller are zero to round-off.

Sparse matrix
: A matrix that is almost all zeros and is stored by listing only its non-zero entries.

Stiffness matrix
: The matrix $\mat{G}$ that holds the cotangent weights; applying it to a vertex field gives minus its Laplacian times the dual area.

Streamfunction
: $\psi$, sea surface height rescaled so that the flow between two points equals the difference in $\psi$.

Strong and weak constraint
: In data assimilation, treating the model as exact (strong) or as correctable (weak).

Tag
: A label on a boundary edge saying what kind of boundary it is.

Topology
: What touches what in a mesh, regardless of sizes and positions.

Twin experiment
: A test in which the "truth" is itself a model run, so the result of a fit can be compared with a known answer.

Vertex
: A corner point of the mesh.

---

**What was checked.** Repositories read at: gridax `aa19982`, functax 0.0.15 `b1086f4`, gaussx 0.8.4 `953111b`, kernellib 0.0.22 `26943cb`, pyrox `d09ab50`, integrix 0.0.13 `dc3279f`, geophysix 0.0.10 `3f3fd07`, pipekit `def0428`, geostack 0.2.7 `d42019e` (26 to 28 Nov 2026). The meshax numbers come from a prototype written for this page: NumPy and SciPy for the mesh, the operators and the truth run, JAX 0.12.1 in float64 for the assimilation, SciPy's L-BFGS for the minimisation. The prototype is not a library. **What is synthetic.** The land mask is the 1 km GLOBE mask as packaged by `global-land-mask`, on an equirectangular map plane centred at 4.5°E, 40.5°N. Everything else in the example is made up to be plausible: the eddy field, the deformation radius of 15 km, straight tracks at ±12° from north, four nadir passes and one SWOT pass a day, white noise of 3 and 2 cm. The truth and the prior are the same model apart from an unknown steady forcing, so the scores say the machinery works and say little about real skill. **What was not checked.** The current APIs of vardax, argminax and sesmax. The licences of constrained meshers beyond Gmsh and Triangle. The checkerboard remark for triangular C-grids is the literature's description of the pattern the sphere table shows. **References.** Williamson, Drake, Hack, Jakob and Swarztrauber (1992), a standard test set for the shallow water equations in spherical geometry, *J. Comput. Phys.* 102. Barth and Jespersen (1989), the design and application of upwind schemes on unstructured meshes, AIAA 89-0366. Weaver and Courtier (2001), correlation modelling on the sphere using a generalized diffusion equation, *Q. J. R. Meteorol. Soc.* 127. Lindgren, Rue and Lindström (2011), the SPDE link between Gaussian fields and Gaussian Markov random fields, *JRSS B* 73. Maths per the `style-math` skill, sketches per `code-sketch`, page components from the explainer kit.

:::{admonition} Sources and status
:class: dropdown

From the artifact "meshax: the mesh as a discretisation", a GeoNumerics design proposal, converted on 8 December 2026.

Every section of the page is here, in its order. Changed in conversion: the operator boxes are cards whose signature tables carry the site's role colours; the green, dashed and blue boxes are tips, examples and notes; the decisions are headings of their own so other pages can link them; the two-column comparisons are tabs; the maths, rendered in the browser by MathJax, is MyST maths; the three static figures are SVG files with the source's colours, light and dark.

Not linked, because their pages are not on this site: nothing.
:::
