# Sets, norms and linear algebra

## Sets, spaces and norms

The symbols themselves (letter, shape, units, code name, what papers write, what never to write) are symbol entries in jejjohnson/geoknowledge, listed on the [Notation page](https://jejjohnson.github.io/geoknowledge/notation) under Linear algebra; this file keeps only the rules for writing them. Where the two disagree, the entries win.

→ The symbols: [Notation page](https://jejjohnson.github.io/geoknowledge/notation), or `python -m geokb symbol <letter or words>`.

**One parameterisation per page.** A cost, density or derivation works either in covariances or in precisions and does not mix them.
In covariance form the weight is an inverse covariance; in precision form it is the precision itself:

```math
\mathcal{J}(\mathbf{x}; \boldsymbol{\theta}) = \frac{1}{2} \Vert \mathbf{y} - h(\mathbf{x}; \boldsymbol{\theta}) \Vert^2_{\boldsymbol{\Sigma}_\varepsilon^{-1}} + \frac{1}{2} \Vert \mathbf{x} - \boldsymbol{\mu}_x \Vert^2_{\boldsymbol{\Sigma}_x^{-1}}
```

```math
\mathcal{J}(\mathbf{x}; \boldsymbol{\theta}) = \frac{1}{2} \Vert \mathbf{y} - h(\mathbf{x}; \boldsymbol{\theta}) \Vert^2_{\boldsymbol{\Lambda}_\varepsilon} + \frac{1}{2} \Vert \mathbf{x} - \boldsymbol{\mu}_x \Vert^2_{\boldsymbol{\Lambda}_x}
```

Here $`\mathbf{x}, \boldsymbol{\mu}_x \in \mathbb{R}^{D_x}`$, $`\mathbf{y} \in \mathbb{R}^{D_y}`$, the observation weights are $`D_y \times D_y`$ and the state weights $`D_x \times D_x`$.
