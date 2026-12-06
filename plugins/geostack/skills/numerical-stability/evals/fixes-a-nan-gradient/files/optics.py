import jax.numpy as jnp


def escape_fraction(x):
    """(1 - exp(-x)) / x, the fraction of photons escaping a slab of optical depth x."""
    return jnp.where(x == 0.0, 1.0, (1.0 - jnp.exp(-x)) / x)


def gaussian_logpdf(y, mean, cov):
    d = y.shape[0]
    r = y - mean
    return -0.5 * (r @ jnp.linalg.inv(cov) @ r + jnp.log(jnp.linalg.det(cov)) + d * jnp.log(2 * jnp.pi))
