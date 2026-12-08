import equinox as eqx
import jax
import jax.numpy as jnp


class Decay(eqx.Module):
    rate: jax.Array
    dt: float = eqx.field(static=True)

    def step(self, x):
        return x - self.dt * self.rate * x


def rollout(model, x0, n_steps):
    @jax.jit
    def run(x):
        out = []
        for _ in range(n_steps):
            x = model.step(x)
            out.append(x)
        return jnp.stack(out)

    return run(x0)
