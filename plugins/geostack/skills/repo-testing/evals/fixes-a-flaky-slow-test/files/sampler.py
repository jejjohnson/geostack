import jax
import jax.numpy as jnp


def draw_gaussian(key, mean, cov, n):
    """Draw n samples from N(mean, cov)."""
    chol = jnp.linalg.cholesky(cov)
    eps = jax.random.normal(key, (n, mean.shape[0]))
    return mean + eps @ chol.T
