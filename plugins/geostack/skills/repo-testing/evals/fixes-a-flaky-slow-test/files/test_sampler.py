import jax
import jax.numpy as jnp
import numpy as np
import pytest

from sampler import draw_gaussian


@pytest.mark.parametrize("dim", [2, 8, 256])
@pytest.mark.parametrize("n", [100, 1_000, 200_000])
def test_mean(dim, n):
    key = jax.random.key(np.random.randint(0, 10_000))
    mean = jnp.arange(dim, dtype=float)
    cov = jnp.eye(dim)
    samples = draw_gaussian(key, mean, cov, n)
    assert jnp.allclose(samples.mean(0), mean, atol=0.1)


def test_zero_cov_gives_the_mean():
    mean = jnp.ones(3)
    samples = draw_gaussian(jax.random.key(0), mean, 1e-30 * jnp.eye(3), 5)
    assert jnp.allclose(samples, mean)
