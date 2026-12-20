# Optimisation

Builds on the cost $`\mathcal{J}(\mathbf{x}; \boldsymbol{\theta})`$ and loss $`\mathcal{L}(\boldsymbol{\theta})`$ of `SKILL.md`.

The symbols themselves (letter, shape, units, code name, what papers write, what never to write) are symbol entries in jejjohnson/geoknowledge, listed on the [Notation page](https://jejjohnson.github.io/geoknowledge/notation) under Optimisation; this file keeps only the rules for writing them. Where the two disagree, the entries win.

## Optimisation

→ The symbols: [Notation page](https://jejjohnson.github.io/geoknowledge/notation), or `python -m geokb symbol <letter or words>`.

- Problems are written with "s.t." in text: $`\min_{\mathbf{x}} \mathcal{J}(\mathbf{x}) \ \text{s.t.} \ c_\text{eq}(\mathbf{x}) = \mathbf{0}`$.
- Never $`\alpha`$ for a step size (significance level, enhancement), $`\eta`$ for a step size (model noise), $`\lambda`$ for a regularisation weight (wavelength), $`\mathcal{L}`$ for a Lagrangian (loss) or $`\epsilon`$ for a tolerance (write $`\mathrm{tol}`$).
- Regression coefficients are parameters, so they are $`\boldsymbol{\theta}`$.
- Implicit differentiation of $`\mathbf{x}^\star(\boldsymbol{\theta}) = \mathrm{argmin}_{\mathbf{x}} \mathcal{J}(\mathbf{x}; \boldsymbol{\theta})`$:

```math
\frac{\partial \mathbf{x}^\star}{\partial \boldsymbol{\theta}} = -\left(\nabla^2_{\mathbf{x}} \mathcal{J}\right)^{-1} \nabla^2_{\mathbf{x}\boldsymbol{\theta}} \mathcal{J}
```

```math
\frac{\mathrm{d}\mathcal{L}}{\mathrm{d}\boldsymbol{\theta}} = \nabla_{\boldsymbol{\theta}} \mathcal{L} + \left(\frac{\partial \mathbf{x}^\star}{\partial \boldsymbol{\theta}}\right)^\top \nabla_{\mathbf{x}} \mathcal{L}
```
