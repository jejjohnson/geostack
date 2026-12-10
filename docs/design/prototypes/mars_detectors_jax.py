# ruff: noqa: E501, RUF001, RUF002
"""Prototype measurements for the MARS detectors in JAX design (tier 1 parity).

Builds marss2l's `UnetOriginal` (the architecture of the released MARS-S2L
weights) in PyTorch, converts its state dict into an Equinox U-Net with the
BatchNorm folded into the convolutions, and measures how far the Equinox logits
are from PyTorch's: for the faithful port, and with each of the two silent
mismatches the design warns about (half-pixel instead of align-corners
upsampling, tanh instead of erf GELU). Every setting comes from
`configs/mars_detectors_jax.yaml`. Given a path, it also writes the numbers there
as a flat JSON dict of scalars.

The weights are PyTorch's random initialisation with randomised BatchNorm
statistics, not the released ones: the released weights are CC BY-NC-SA 4.0 and
are not downloaded here. Nothing is downloaded.

It needs PyTorch and marss2l, which no geostack environment carries, so it is
run by hand:

    pip install torch jax equinox numpy pyyaml segmentation-models-pytorch
    pip install --no-deps marss2l==0.2.14

marss2l's package `__init__` imports georeader and Earth Engine, so the script
loads `marss2l/models.py` by file path with a stub for the one sibling module it
imports. It copies no marss2l code.
"""

from __future__ import annotations

import importlib.util
import json
import sys
import types
from pathlib import Path

import equinox as eqx
import jax
import jax.numpy as jnp
import numpy as np
import torch
import yaml


jax.config.update("jax_enable_x64", True)

CFG = yaml.safe_load(
    (
        Path(__file__).resolve().parents[3] / "configs" / "mars_detectors_jax.yaml"
    ).read_text()
)
METRICS: dict[str, float] = {}


def record(**values: float) -> None:
    """Keep the numbers a printed row shows."""
    METRICS.update(values)


# --- the PyTorch reference, from the installed marss2l ------------------------


def load_marss2l_models() -> types.ModuleType:
    """Import `marss2l.models` without running `marss2l.mars_sentinel2.__init__`."""
    spec = importlib.util.find_spec("marss2l")
    if spec is None or spec.origin is None:
        raise ImportError("marss2l is not installed: pip install --no-deps marss2l")
    root = Path(spec.origin).parent
    pkg = types.ModuleType("marss2l.mars_sentinel2")
    pkg.__path__ = [str(root / "mars_sentinel2")]
    sys.modules["marss2l.mars_sentinel2"] = pkg
    for name, path in [
        (
            "marss2l.mars_sentinel2.utils_torch",
            root / "mars_sentinel2" / "utils_torch.py",
        ),
        ("marss2l.models", root / "models.py"),
    ]:
        module_spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(module_spec)
        sys.modules[name] = module
        module_spec.loader.exec_module(module)
    pkg.utils_torch = sys.modules["marss2l.mars_sentinel2.utils_torch"]
    return sys.modules["marss2l.models"]


def torch_reference(dtype: torch.dtype) -> torch.nn.Module:
    """UnetOriginal in eval mode, with BatchNorm statistics and affines randomised."""
    models = load_marss2l_models()
    torch.manual_seed(CFG["seed"])
    model = models.UnetOriginal(
        in_channels=CFG["model"]["in_channels"],
        out_channels=CFG["model"]["out_channels"],
        div_factor=CFG["model"]["div_factor"],
    )
    bn = CFG["batchnorm"]
    generator = torch.Generator().manual_seed(CFG["seed"] + 1)
    for module in model.modules():
        if isinstance(module, torch.nn.BatchNorm2d):
            n = module.num_features
            module.running_mean.copy_(
                bn["running_mean_scale"] * torch.randn(n, generator=generator)
            )
            low, high = bn["running_var_low"], bn["running_var_high"]
            module.running_var.copy_(
                low + (high - low) * torch.rand(n, generator=generator)
            )
            module.weight.data.copy_(1.0 + 0.1 * torch.randn(n, generator=generator))
            module.bias.data.copy_(0.1 * torch.randn(n, generator=generator))
    return model.to(dtype).eval()


# --- the Equinox port -----------------------------------------------------------


def fold_batchnorm(
    sd: dict[str, np.ndarray], conv: str, bn: str, eps: float
) -> tuple[np.ndarray, np.ndarray]:
    """W' = W γ/√(σ² + ε), b' = (b − μ) γ/√(σ² + ε) + β, per output channel."""
    scale = sd[f"{bn}.weight"] / np.sqrt(sd[f"{bn}.running_var"] + eps)
    weight = sd[f"{conv}.weight"] * scale[:, None, None, None]
    bias = (sd[f"{conv}.bias"] - sd[f"{bn}.running_mean"]) * scale + sd[f"{bn}.bias"]
    return weight, bias


def make_conv(weight: np.ndarray, bias: np.ndarray, padding: int) -> eqx.nn.Conv2d:
    """An eqx.nn.Conv2d holding the given (O, I, k, k) weight and (O,) bias."""
    out_ch, in_ch, k, _ = weight.shape
    conv = eqx.nn.Conv2d(
        in_ch, out_ch, k, padding=padding, key=jax.random.PRNGKey(0), dtype=weight.dtype
    )
    return eqx.tree_at(
        lambda c: (c.weight, c.bias),
        conv,
        (jnp.asarray(weight), jnp.asarray(bias)[:, None, None]),
    )


class DoubleConv(eqx.Module):
    conv_a: eqx.nn.Conv2d
    conv_b: eqx.nn.Conv2d
    exact_gelu: bool = eqx.field(static=True)

    def __call__(self, x: jax.Array) -> jax.Array:
        x = jax.nn.gelu(self.conv_a(x), approximate=not self.exact_gelu)
        return jax.nn.gelu(self.conv_b(x), approximate=not self.exact_gelu)


def align_corners_matrix(n_in: int, n_out: int, dtype) -> jax.Array:
    """(n_out, n_in) linear interpolation with the end samples on the end samples."""
    if n_in == 1:
        return jnp.ones((n_out, 1), dtype)
    position = jnp.arange(n_out, dtype=dtype) * (n_in - 1) / (n_out - 1)
    left = jnp.clip(jnp.floor(position).astype(int), 0, n_in - 2)
    frac = position - left
    rows = jnp.arange(n_out)
    matrix = jnp.zeros((n_out, n_in), dtype)
    matrix = matrix.at[rows, left].add(1 - frac)
    return matrix.at[rows, left + 1].add(frac)


def upsample2(x: jax.Array, align_corners: bool) -> jax.Array:
    """(C, H, W) → (C, 2H, 2W), bilinear."""
    c, h, w = x.shape
    if not align_corners:
        return jax.image.resize(x, (c, 2 * h, 2 * w), method="bilinear")
    rows = align_corners_matrix(h, 2 * h, x.dtype)
    cols = align_corners_matrix(w, 2 * w, x.dtype)
    return jnp.einsum("ph,chw,qw->cpq", rows, x, cols)


class UpStage(eqx.Module):
    conv: DoubleConv
    align_corners: bool = eqx.field(static=True)

    def __call__(self, low: jax.Array, skip: jax.Array) -> jax.Array:
        up = upsample2(low, self.align_corners)
        dy = skip.shape[1] - up.shape[1]
        dx = skip.shape[2] - up.shape[2]
        up = jnp.pad(up, ((0, 0), (dy // 2, dy - dy // 2), (dx // 2, dx - dx // 2)))
        return self.conv(jnp.concatenate([skip, up], axis=0))


class ClassicUNetJax(eqx.Module):
    inc: DoubleConv
    downs: tuple[DoubleConv, ...]
    ups: tuple[UpStage, ...]
    head: eqx.nn.Conv2d
    pool: eqx.nn.MaxPool2d

    def __call__(self, x: jax.Array) -> jax.Array:
        skips = [self.inc(x)]
        for down in self.downs:
            skips.append(down(self.pool(skips[-1])))
        y = skips.pop()
        for up in self.ups:
            y = up(y, skips.pop())
        return self.head(y)[0]


def from_state_dict(
    sd: dict[str, np.ndarray], *, align_corners: bool, exact_gelu: bool
) -> ClassicUNetJax:
    """Map UnetOriginal's state-dict keys onto the Equinox tree, refusing any key left over."""
    eps = CFG["batchnorm"]["eps"]
    used: set[str] = set()

    def double(prefix: str) -> DoubleConv:
        convs = []
        for conv_i, bn_i in [(0, 1), (3, 4)]:
            conv, bn = f"{prefix}.{conv_i}", f"{prefix}.{bn_i}"
            used.update({f"{conv}.weight", f"{conv}.bias"})
            used.update(
                f"{bn}.{k}"
                for k in [
                    "weight",
                    "bias",
                    "running_mean",
                    "running_var",
                    "num_batches_tracked",
                ]
            )
            convs.append(make_conv(*fold_batchnorm(sd, conv, bn, eps), padding=1))
        return DoubleConv(convs[0], convs[1], exact_gelu)

    inc = double("inc")
    downs = tuple(double(f"down{i}.1") for i in range(1, 5))
    ups = tuple(UpStage(double(f"up{i}.conv"), align_corners) for i in range(1, 5))
    used.update({"out.weight", "out.bias"})
    head = make_conv(sd["out.weight"], sd["out.bias"], padding=0)
    unused = set(sd) - used
    if unused:
        raise KeyError(f"state-dict keys not mapped: {sorted(unused)}")
    return ClassicUNetJax(inc, downs, ups, head, eqx.nn.MaxPool2d(2, 2))


# --- measurements ---------------------------------------------------------------


def run(dtype_name: str) -> None:
    torch_dtype = {"float32": torch.float32, "float64": torch.float64}[dtype_name]
    model = torch_reference(torch_dtype)
    sd = {k: v.detach().cpu().numpy() for k, v in model.state_dict().items()}

    rng = np.random.default_rng(CFG["seed"])
    shape = (
        CFG["input"]["batch"],
        CFG["model"]["in_channels"],
        CFG["input"]["tile_px"],
        CFG["input"]["tile_px"],
    )
    x = rng.uniform(0.0, 1.0, size=shape).astype(dtype_name)
    with torch.no_grad():
        reference = model({"y_context_ls0_0": torch.from_numpy(x)}).numpy()

    # Random weights put every logit on one side of 0, so a threshold at 0 flips
    # nothing. The median logit splits the pixels in half and shows how many
    # decisions an error of this size moves when a threshold cuts through the bulk.
    n_pixels = reference.size
    spread = float(np.ptp(reference))
    cut = float(np.median(reference))
    for label, align, exact in [
        ("faithful", True, True),
        ("half_pixel_upsample", False, True),
        ("tanh_gelu", True, False),
        ("both", False, False),
    ]:
        port = from_state_dict(sd, align_corners=align, exact_gelu=exact)
        logits = np.asarray(jax.vmap(port)(jnp.asarray(x)))
        err = float(np.max(np.abs(logits - reference)))
        flips = int(np.sum((logits > cut) != (reference > cut)))
        record(
            **{
                f"{dtype_name}_{label}_max_abs_logit": err,
                f"{dtype_name}_{label}_relative": err / spread,
                f"{dtype_name}_{label}_median_flips": flips,
            }
        )
        print(
            f"{dtype_name:8s} {label:22s} max|Δlogit| = {err:.2e} ({100 * err / spread:.3f} % of range)   flipped at the median = {flips} / {n_pixels}"
        )
    record(**{f"{dtype_name}_logit_range": spread})
    print(f"{dtype_name:8s} logit range (max − min) = {spread:.2e}")


def shapes() -> None:
    """The encoder sizes for a 200-pixel tile, and where the decoder pads."""
    size = CFG["input"]["tile_px"]
    sizes = [size]
    for _ in range(4):
        sizes.append(sizes[-1] // 2)
    pads = [sizes[i] - 2 * sizes[i + 1] for i in reversed(range(4))]
    record(encoder_sizes=sizes, decoder_pads=pads)
    print(f"encoder sizes {sizes}; decoder pad rows/cols per up stage {pads}")


def parameters() -> None:
    model = torch_reference(torch.float32)
    n = sum(p.numel() for p in model.parameters())
    n_folded = n - sum(
        m.weight.numel() + m.bias.numel()
        for m in model.modules()
        if isinstance(m, torch.nn.BatchNorm2d)
    )
    record(
        n_parameters=n,
        n_parameters_folded=n_folded,
        float32_megabytes=round(4 * n_folded / 1e6, 1),
    )
    print(
        f"parameters {n:,} (PyTorch), {n_folded:,} after folding BatchNorm, {4 * n_folded / 1e6:.1f} MB as float32"
    )


if __name__ == "__main__":
    shapes()
    parameters()
    run("float64")
    run("float32")
    if len(sys.argv) > 1:
        Path(sys.argv[1]).write_text(json.dumps(METRICS, indent=2) + "\n")
