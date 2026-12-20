# Functions, operators and calculus

Functions versus linear maps versus operators, derivatives, integration, and neural operators.

The symbols themselves (letter, shape, units, code name, what papers write, what never to write) are symbol entries in jejjohnson/geoknowledge, listed on the [Notation page](https://jejjohnson.github.io/geoknowledge/notation) under Functions and linear maps, Calculus and Neural operators; this file keeps only the rules for writing them. Where the two disagree, the entries win.

## Functions, operators and estimates

**Functions and linear maps.**

→ The symbols: [Notation page](https://jejjohnson.github.io/geoknowledge/notation), or `python -m geokb symbol <letter or words>`.

- Pairs: dynamics $`f`$ and $`\mathbf{F}`$; observation $`h`$ and $`\mathbf{H}`$. The observation operator keeps $`h`$ and $`\mathbf{H}`$ because every alternative ($`g`$, $`\mathbf{A}`$, $`F`$, $`\mathbf{K}`$) collides with an agreed role.
- A basis is the linear decoder: $`x(\mathbf{s}) = \sum_{d=1}^{D_z} z_d \phi_d(\mathbf{s})`$ discretises to $`\mathbf{x} = \boldsymbol{\Phi} \mathbf{z}`$ with $`[\boldsymbol{\Phi}]_{nd} = \phi_d(\mathbf{s}_n)`$, $`\mathbf{s}_n \in \Omega_x`$. The linear encoder is $`\boldsymbol{\Phi}^\top`$ for an orthonormal basis (EOFs, PCA) and $`\boldsymbol{\Phi}^{+}`$ otherwise. Kernel features fit the same pattern: $`k(\mathbf{x}, \mathbf{x}') \approx \boldsymbol{\phi}(\mathbf{x})^\top \boldsymbol{\phi}(\mathbf{x}')`$.
- Calligraphic letters cover sets, functionals ($`\mathcal{J}`$, $`\mathcal{L}`$), distributions ($`\mathcal{N}`$, $`\mathcal{GP}`$) and field operators, one role per letter. Field operators take square brackets.
- Signatures use $`\to`$, rules $`\mapsto`$, composition $`\circ`$: $`h \circ f`$.
- A change of geometry is $`\Pi_{y \leftarrow x}`$, read destination ← source, so a chain reads right to left like the composition it is: $`\Pi_{z \leftarrow y} \Pi_{y \leftarrow x}`$ (N22). It leaves the physics alone and is linear almost always, a sparse matrix of weights whose rows sum to one when it averages. Its adjoint $`\Pi_{y \leftarrow x}^\top`$ spreads a residual back onto the state grid; it is not $`\Pi_{x \leftarrow y}`$, the map back (downscaling). The arrow keeps it apart from Buckingham's groups $`\Pi_j`$.
- An observation operator is physics, then geometry: $`h = \Pi_{y \leftarrow x} \circ h_\text{phys}`$, where $`h_\text{phys}`$ computes what the instrument would see in each state cell and model time (the radiance through each model column). Its Jacobian splits the same way, $`\mathbf{H} = \Pi_{y \leftarrow x} \mathbf{H}_\text{phys}`$, and the adjoint is $`\mathbf{H}_\text{phys}^\top \Pi_{y \leftarrow x}^\top`$. A page whose $`h`$ already holds the geometry writes $`h`$ alone.

**Derivatives.**

- Jacobian rows are outputs: $`\mathbf{J}_f = \partial f / \partial \mathbf{x} \in \mathbb{R}^{D_\text{out} \times D_\text{in}}`$.
- The gradient is a column, $`\nabla_{\boldsymbol{\theta}} \mathcal{L} \in \mathbb{R}^{D_\theta}`$.
- A Hessian never gets a letter. Write it with its variable, $`\nabla^2_{\boldsymbol{\theta}} \mathcal{L} \in \mathbb{R}^{D_\theta \times D_\theta}`$, or by its meaning: at a 3D-Var optimum it is the posterior precision $`\boldsymbol{\Lambda}_{x \mid y} = \nabla^2_{\mathbf{x}} \mathcal{J}(\mathbf{x}^\star)`$. Bare $`\nabla^2`$ is the Laplacian.
- $`\partial_t`$ is allowed in PDEs; $`\dot{\mathbf{x}} = \mathrm{d}\mathbf{x} / \mathrm{d}t`$ is only a time derivative.

**Estimates and decorations.**

→ The symbols: [Notation page](https://jejjohnson.github.io/geoknowledge/notation), or `python -m geokb symbol <letter or words>`.

## Differential operators

→ The symbols: [Notation page](https://jejjohnson.github.io/geoknowledge/notation), or `python -m geokb symbol <letter or words>`.

- A field page may declare $`\nabla := \nabla_{\mathbf{s}}`$ once; bare $`\nabla`$, $`\nabla \cdot`$, $`\nabla \times`$ and $`\nabla^2`$ are then spatial.
- $`\Delta`$ is always a difference or increment ($`\Delta t_k = t_k - t_{k-1}`$, $`\Delta \tau`$), never the Laplacian.
- Spatial directions are $`s_d`$, never `\partial_x`, which reads as a derivative with respect to the state.
- $`\delta \mathbf{x}`$ is a linearised increment (incremental 4D-Var, tangent linear); $`\tilde{\mathbf{x}}`$ stays the anomaly from a sample mean.
- A multiplier has the shape of the variable it constrains. In strong-constraint 4D-Var with $`\mathbf{x}_k = f(\mathbf{x}_{k-1})`$ and $`\mathbf{F}_k = \mathbf{J}_f(\mathbf{x}_{k-1})`$, the adjoint recursion is $`\mathbf{x}^\dagger_{k-1} = \mathbf{F}_k^\top \mathbf{x}^\dagger_k + \nabla_{\mathbf{x}_{k-1}} \mathcal{J}_{k-1}`$, with $`\nabla_{\mathbf{x}_0} \mathcal{J} = \mathbf{x}^\dagger_0`$.

## Integration and measures

- The differential is upright and last, with no spacing macro before it: $`\int_\Omega x(\mathbf{s}) \mathrm{d}\mathbf{s}`$. It is bold when the variable is a vector.
- The domain always sits under the integral sign, using the axis domains: $`\int_\Omega`$, $`\int_{\mathcal{T}}`$, $`\int_{\mathcal{S}}`$, $`\int_{t_{k-1}}^{t_k}`$. Nested integrals close innermost-first: $`\int_{\mathcal{T}} \int_\Omega \ldots \mathrm{d}\mathbf{s} \mathrm{d}t`$.
- Against a density, write the expectation $`\mathbb{E}_{p(\mathbf{x})}[g(\mathbf{x})]`$; use $`\int g(\mathbf{x}) p(\mathbf{x}) \mathrm{d}\mathbf{x}`$ only when the density form is the point.
- Densities are with respect to Lebesgue measure. When a measure is needed, write $`\mathbb{P}(\mathrm{d}\mathbf{x})`$. For a continuous set, $`\vert \Omega \vert`$ is its measure (area, duration).
- Quadrature: $`\int_\Omega x(\mathbf{s}) \mathrm{d}\mathbf{s} \approx \sum_{n=1}^{N_{\Omega_x}} w_n x(\mathbf{s}_n)`$ with weights $`\mathbf{w} \in \mathbb{R}^{N_{\Omega_x}}_{>0}`$. Monte Carlo: $`\mathbb{E}_{p(\mathbf{x})}[g(\mathbf{x})] \approx \frac{1}{N_{\mathcal{E}}} \sum_{e \in \mathcal{E}} g(\mathbf{x}^{(e)})`$, importance weights $`w^{(e)}`$.
- Dynamics keep one letter with the discretisation in the subscript. Continuous: $`\dot{\mathbf{x}}(t) = f(\mathbf{x}(t), \mathbf{u}(t); \boldsymbol{\theta})`$. One step: $`\mathbf{x}_k = f_{\Delta t_k}(\mathbf{x}_{k-1}, \mathbf{u}_k; \boldsymbol{\theta})`$. Name the solver $`\mathrm{ODESolve}(f, \mathbf{x}_{k-1}, t_{k-1}, t_k; \boldsymbol{\theta})`$ when it matters.
- Solvers are upright operators with one argument order, what to integrate, the start, from, to, then the parameters (N23):
  - $`\mathrm{ODESolve}(f, \mathbf{x}_{t_0}, t_0, t_1; \boldsymbol{\theta})`$ solves $`\dot{\mathbf{x}} = f(\mathbf{x}, \mathbf{u}; \boldsymbol{\theta})`$; over one step it is $`f_{\Delta t_k}`$.
  - $`\mathrm{PDESolve}(\mathcal{F}, x(\cdot, t_0), t_0, t_1; \boldsymbol{\theta})`$ solves $`\partial_t x = \mathcal{F}[x; \boldsymbol{\theta}]`$; discretised on $`\Omega_x`$ it is ODESolve on the state vector (the method of lines).
  - $`\mathrm{SDESolve}(f, \mathbf{L}, \mathbf{x}_{t_0}, t_0, t_1; \boldsymbol{\theta})`$ draws one path of $`\mathrm{d}\mathbf{x} = f \mathrm{d}t + \mathbf{L} \mathrm{d}\mathbf{b}`$; the code takes a key; with $`\mathbf{L} = \mathbf{0}`$ it is ODESolve.

  The scheme (Euler, RK4, Euler–Maruyama) is named in words or as a subscript, $`\mathrm{ODESolve}_\text{RK4}`$. The flow map takes no letter ($`\boldsymbol{\Phi}`$ is the basis matrix, $`\Phi`$ the normal CDF).

## Operators and neural operators

**Vocabulary.**

→ The symbols: [Notation page](https://jejjohnson.github.io/geoknowledge/notation), or `python -m geokb symbol <letter or words>`.

- An emulator of a vector map $`f`$ is $`\hat{f}(\mathbf{x}; \boldsymbol{\theta}_\text{emu})`$, visibly apart from the simulator. An operator on fields with a role keeps the role letter and adds parameters: a learned dynamics operator is $`\mathcal{F}[x; \boldsymbol{\theta}]`$, a learned observation operator $`\mathcal{H}[x; \boldsymbol{\theta}]`$. $`\mathcal{G}`$ and $`g`$ are only for learned operators and maps with no role.
- Function spaces are named after their variable: $`u \in \mathcal{U}`$, $`x \in \mathcal{X}`$, $`y \in \mathcal{Y}`$, $`z \in \mathcal{Z}`$. A neural operator is $`\mathcal{G}: \mathcal{U} \to \mathcal{X}`$, evaluated as $`\mathcal{G}[u; \boldsymbol{\theta}](\mathbf{s})`$ or on a grid as $`\mathcal{G}[u; \boldsymbol{\theta}](\mathbf{S}_x)`$.
- Sensors, where an input function is sampled, are a discrete set $`\Omega_u \subset \Omega`$ with $`N_{\Omega_u}`$ points.
- Hidden fields are latents with a layer superscript, $`z^{(l)}(\mathbf{s}) \in \mathbb{R}^{N_{\mathcal{V}_z}}`$, $`l = 0, \ldots, N_\text{layer}`$; per-point channels are variables per point, so on a grid $`D_z = N_{\Omega_x} N_{\mathcal{V}_z}`$. Layer operators are $`\mathcal{G}^{(l)}`$ and weights $`\mathbf{W}^{(l)}`$; the activation $`\sigma`$ is declared per page.
- Building blocks reuse `functions-and-calculus.md`: lifting and projection are a pointwise $`g_\text{enc}`$ and $`g_\text{dec}`$; a DeepONet branch is an encoder and its trunk a learned basis $`\boldsymbol{\phi}(\mathbf{s}; \boldsymbol{\theta})`$.
- The Fourier transform is fraktur because $`\mathcal{F}`$ is the field dynamics and a hat is an estimate. A kernel's spectral density is $`\mathfrak{F}[k](\boldsymbol{\kappa})`$.
- The adjoint of a linear operator is $`\mathcal{K}^\dagger`$, of a real matrix $`\mathbf{F}^\top`$; never `^*`. The identity operator is $`\mathrm{Id}`$, since $`\mathcal{I}`$ is the inducing set.

DeepONet is an encoder plus a learned basis:

```math
\mathbf{z} = g_\text{enc}(u(\mathbf{S}_u); \boldsymbol{\theta})
```

```math
x(\mathbf{s}) = \mathcal{G}[u; \boldsymbol{\theta}](\mathbf{s}) = \boldsymbol{\phi}(\mathbf{s}; \boldsymbol{\theta})^\top \mathbf{z}
```

A Fourier neural operator emulating the dynamics, with $`x_k(\mathbf{s}) = x(\mathbf{s}, t_k)`$:

```math
x_k = \mathcal{F}[x_{k-1}; \boldsymbol{\theta}] = g_\text{dec} \circ \mathcal{G}^{(N_\text{layer}-1)} \circ \ldots \circ \mathcal{G}^{(0)} \circ g_\text{enc}[x_{k-1}]
```

```math
\mathcal{G}^{(l)}[z] = \sigma\left(\mathbf{W}^{(l)} z + \mathfrak{F}^{-1}\left[\mathbf{R}^{(l)} \odot \mathfrak{F}[z]\right]\right)
```

Here $`\mathbf{W}^{(l)} \in \mathbb{R}^{N_{\mathcal{V}_z} \times N_{\mathcal{V}_z}}`$ and $`\mathbf{R}^{(l)}(\boldsymbol{\kappa}) \in \mathbb{C}^{N_{\mathcal{V}_z} \times N_{\mathcal{V}_z}}`$ on the retained wavenumbers $`\boldsymbol{\kappa} \in \mathcal{W}_{s,x}`$.
