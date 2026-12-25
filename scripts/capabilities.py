"""Generate, or check, the capability index: every public name we build on.

``docs/api/capabilities.md`` lists each public object of the project package
(when there is one) and of every ``UPSTREAM`` library once, under the shortest
module path that exports it, with the first sentence of its docstring. Agents
and people search it before writing a loader, a model, a training step or a
helper in a script or a notebook ("Reuse before you write" in ``AGENTS.md``).

The libraries sit in four layers (``LAYERS``), one submodule folder and one
index page each: GeoStack in ``docs/api/capabilities.md`` (the hub page),
GeoNumerics, GeoML and GeoModels in ``docs/api/capabilities_<layer>.md``. Each
layer is installed by its own pixi environment, so each index is generated
there.

Usage::

    pixi run capabilities                               # every layer
    pixi run -e geoml python scripts/capabilities.py --layer geoml
    python scripts/capabilities.py --layer geostack --check   # fail if stale

``tests/test_capabilities.py`` runs the check. The script is generic: it
walks every non-private module of ``PACKAGE`` (``None`` when the project
has no package of its own, so only ``UPSTREAM`` is listed). A module's public names are
its ``__all__`` when it defines one, otherwise the classes and functions it
defines itself (imports are skipped; list constants in ``__all__``).

``--check`` also fails when two modules (of the package or of ``UPSTREAM``)
export the same name for different objects, unless ``ALLOWED_SHARED_NAMES``
gives the reason. The tests also fail when a library has a public module whose
names its index leaves out (``unlisted``).
"""

from __future__ import annotations

import argparse
import importlib
import importlib.metadata
import inspect
import pkgutil
import re
import sys
import types
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "docs" / "api" / "capabilities.md"

# The import name of the project's own package (src/<PACKAGE>/), or None:
# geostack has no package of its own, it builds on the UPSTREAM libraries.
PACKAGE: str | None = None

# The reference libraries geostack builds on (git submodules in
# references/<layer>/, installed from there by pixi), as
# {distribution: [public modules]}, with a one-line blurb each. UPSTREAM is the
# GeoStack layer; NUMERICS, GEOML and GEOMODELS are the layers above it.
UPSTREAM: dict[str, list[str]] = {
    "pipekit-ops": ["pipekit_ops"],
    # the umbrella installs the seven workspace packages and holds no code
    "pipekit": [],
    "pipekit-array": ["pipekit_array"],
    "pipekit-cycle": ["pipekit_cycle"],
    "pipekit-evaluate": ["pipekit_evaluate"],
    "pipekit-experiment": ["pipekit_experiment"],
    "pipekit-jax": ["pipekit_jax"],
    "pipekit-train": ["pipekit_train"],
    "georeader-spaceml": [
        "georeader.geotensor",
        "georeader.read",
        "georeader.save",
        "georeader.rasterio_reader",
        "georeader.mosaic",
    ],
    "geotoolz-ops": ["geoops"],
    "geotoolz-array": ["geoarray"],
    "geotoolz-catalog": ["geocatalog"],
    "geotoolz-cloud": ["geocloud"],
    "geotoolz-patcher": ["geopatcher"],
    # a subpackage per sensor
    "geotoolz-products": [
        "geoproducts",
        *(
            f"geoproducts.{sub}"
            for sub in (
                "carbonmapper",
                "carbonmapper.api_queries",
                "carbonmapper.rasters",
                "emit",
                "goes",
                "goes.aws",
                "goes.constants",
                "goes.l2",
                "goes.presets",
                "goes.recipes",
                "himawari",
                "himawari.aws",
                "himawari.constants",
                "himawari.l2",
                "himawari.presets",
                "himawari.recipes",
                "sentinel1",
                "toy_sensor",
                "toy_sensor.constants",
            )
        ),
    ],
    # the root exports only the core; each family is a subpackage
    "xrtoolz-ops": [
        "xrops",
        *(
            f"xrops.{sub}"
            for sub in (
                "anomaly",
                "atm",
                "atm.gas.ch4",
                "budgets",
                "cf",
                "geom",
                "grad",
                "inference",
                "interpolate",
                "learn",
                "mask",
                "mask.regimes",
                "metrics",
                "metrics.object",
                "ocn",
                "transforms",
                "transforms.encoders",
                "utils",
                "viz",
                "viz.validation",
                "wavelets",
            )
        ),
    ],
    "xrtoolz-products": ["xrproducts", "xrproducts.types"],
}
UPSTREAM_BLURB: dict[str, str] = {
    "pipekit-ops": "The core: Operator, Graph and the ready-made operators.",
    "pipekit": "The pipekit workspace in one install; an umbrella that holds no code.",
    "pipekit-array": "Array API operators (NumPy, JAX, CuPy, PyTorch).",
    "pipekit-cycle": "Time-stepping, data assimilation and observation operators.",
    "pipekit-evaluate": "Multidimensional evaluation (Unit x Lens x Stage).",
    "pipekit-experiment": "Experiment tracking adapters and a model registry.",
    "pipekit-jax": "JAX / Equinox carrier integration for pipekit.",
    "pipekit-train": "Training pipelines for emulators and amortized inference.",
    "georeader-spaceml": "Raster reading and the GeoTensor carrier.",
    "geotoolz-ops": "Composable remote-sensing operators on GeoTensor.",
    "geotoolz-array": "The GeoArray carrier: an array with its grid (transform, CRS).",
    "geotoolz-catalog": "Spatiotemporal catalog over geospatial files.",
    "geotoolz-cloud": "Cloud object storage and batched async COG reads.",
    "geotoolz-patcher": "Four-axis patcher: split, run per patch, stitch.",
    "geotoolz-products": "Readers for Earth-observation data products.",
    "xrtoolz-ops": "Composable operators for Earth System Data Cubes (xrops).",
    "xrtoolz-products": "Archive readers (CMEMS, CDS, AEMET) and the CF registry.",
    # GeoNumerics
    "gaussx-sketch": "Randomized sketches and low-rank factorisations.",
    "gaussx-linalg": "Structured linear operators, solves and strategies on lineax.",
    "gaussx-infer": "Gaussian inference: densities, GPs, state space, ensembles.",
    "gridax": "Structured grids, masks and the finite-volume operators on them.",
    "meshax": "Triangle meshes and the finite-volume operators on them.",
    "spectraldiffx": "Pseudospectral differentiation, filters and PDE solvers.",
    "functax": "Function approximation: bases, quadrature rules, interpolation.",
    "argminax": "Optimisation with uncertainty at the minimum: solvers, curvature.",
    "integrix": "Integration: rules, cumulative scans, time marching, expectations.",
    "geophysix": "Physical constants, the Earth's shape, its air and its sea water.",
    "radiomax": "Observation geometry and radiometry, on any array library.",
    "tracerax": "Lagrangian particles: advection, deposits, footprints, analysis.",
    "diagnostix": "Physical and statistical diagnostics of geophysical fields.",
    # GeoML
    "geonnax": "Basis functions, neural layers and coordinate transforms in Equinox.",
    "kernellib": "Covariance kernels and scalable kernel methods on gaussx.",
    "filterax": "Differentiable ensemble Kalman filters and smoothers.",
    "vardax": "Variational data assimilation: BLUE/OI, 3D-Var, 4D-Var and kin.",
    "gauss-flows-maps": "Invertible and conditioned maps: bijections, surjections.",
    "gauss-flows-models": "Gaussianization (RBIG) and normalizing flows, filters.",
    "pyrox": "Equinox modules with NumPyro sample and param sites.",
    "pyrox-gp": "Gaussian processes for pyrox.",
    "pyrox-lgm": "Latent Gaussian models for pyrox.",
    "pyrox-nn": "Bayesian neural networks for pyrox.",
    "pyrox-ssm": "State-space models for pyrox.",
    "pyrox-gauss": "Gaussian NumPyro distributions on gaussx operators.",
    "pyrox-xtreme": "Extreme-value and point-process models in NumPyro.",
    "manipy-jax": "Manifold learning and alignment, and hyperspectral workflows.",
    "rbig": "Rotation-based iterative Gaussianization on NumPy and scikit-learn.",
    # GeoModels
    "plumax": "Plume transport: Gaussian plume and puff, Lagrangian and LES.",
    "radtrax": "Differentiable radiative transfer for methane remote sensing.",
    "sesmax": "The sesmax workspace in one install; an umbrella that holds no code.",
    "sesmax-core": "Simple Earth-system models: state, terms, steppers, forcing.",
    "sesmax-param": "The parametric part of a model: forcing, bases and priors.",
    "sesmax-ocean": "Simple ocean models: shallow water and quasi-geostrophic.",
    "sesmax-experiment": "What is done with a model: runs, monitors, checkpoints.",
}

NUMERICS: dict[str, list[str]] = {
    # gaussx is a workspace of three packages; the thin `gaussx` re-exports them
    "gaussx-sketch": ["gaussx_sketch"],
    "gaussx-linalg": ["gaussx_linalg"],
    "gaussx-infer": ["gaussx_infer"],
    "gridax": [
        "gridax",
        *(
            f"gridax.{sub}"
            for sub in (
                "advection",
                "analysis",
                "fields",
                "pipekit",
                "schemes",
                "solvers",
                "stencils",
            )
        ),
    ],
    "meshax": ["meshax", "meshax.build", "meshax.solvers"],
    "spectraldiffx": ["spectraldiffx"],
    # functax, argminax and integrix export only their errors at the top
    # level, so their public submodules are listed
    "functax": [
        "functax",
        *(
            f"functax.{sub}"
            for sub in (
                "basis",
                "diffops",
                "filter",
                "geometry",
                "interp",
                "project",
                "quad",
                "transfer",
                "transform",
            )
        ),
    ],
    "argminax": [
        "argminax",
        *(f"argminax.{sub}" for sub in ("adjoint", "curvature", "diagnose", "solve")),
    ],
    "integrix": [
        "integrix",
        *(
            f"integrix.{sub}"
            for sub in (
                "adapt",
                "adjoint",
                "expect",
                "green",
                "march",
                "operator",
                "rule",
                "scan",
            )
        ),
    ],
    # geophysix and radiomax export only their errors at the top level too
    "geophysix": [
        "geophysix",
        *(
            f"geophysix.{sub}"
            for sub in (
                "columns",
                "constants",
                "earth",
                "rotation",
                "seawater",
                "thermo",
                "wind",
            )
        ),
    ],
    "radiomax": [
        "radiomax",
        *(
            f"radiomax.{sub}"
            for sub in (
                "altimetry",
                "geometry",
                "radiometry",
                "retrievals",
                "sar",
                "thermal",
            )
        ),
    ],
    # and so do diagnostix and tracerax
    "diagnostix": [
        "diagnostix",
        *(
            f"diagnostix.{sub}"
            for sub in (
                "budgets",
                "climate",
                "columns",
                "eofs",
                "kinematics",
                "skill",
                "spectra",
                "trajectories",
            )
        ),
    ],
    "tracerax": [
        "tracerax",
        *(
            f"tracerax.{sub}"
            for sub in (
                "advect",
                "analysis",
                "bin",
                "footprint",
                "particles",
                "velocity",
            )
        ),
    ],
}
GEOML: dict[str, list[str]] = {
    "geonnax": ["geonnax"],
    "kernellib": ["kernellib"],
    # filterax, pyrox and pyrox-xtreme export little at the top level, so their
    # public subpackages are listed (as georeader's modules are above)
    "filterax": [
        "filterax",
        "filterax.filters",
        "filterax.smoothers",
        "filterax.processes",
        "filterax.differentiable",
        "filterax.optax",
        "filterax.pipekit",
    ],
    "vardax": ["vardax"],
    # gauss_flows reaches every name through a public module
    "gauss-flows-maps": [
        "gauss_flows_maps.bijections",
        "gauss_flows_maps.surjections",
        "gauss_flows_maps.conditioning",
        "gauss_flows_maps.sphere",
    ],
    "gauss-flows-models": [
        "gauss_flows_models.flows",
        "gauss_flows_models.filters",
        "gauss_flows_models.distributions",
        "gauss_flows_models.inference",
        "gauss_flows_models.info_theory",
    ],
    "pyrox": ["pyrox", "pyrox.inference"],
    "pyrox-gp": ["pyrox_gp"],
    "pyrox-lgm": ["pyrox_lgm"],
    "pyrox-nn": ["pyrox_nn"],
    "pyrox-ssm": ["pyrox_ssm"],
    "pyrox-gauss": ["pyrox_gauss"],
    "pyrox-xtreme": [
        "pyrox_xtreme",
        "pyrox_xtreme.distributions",
        "pyrox_xtreme.extraction",
        "pyrox_xtreme.point_processes",
        "pyrox_xtreme.point_processes.operators",
        "pyrox_xtreme.point_processes.primitives",
        "pyrox_xtreme.primitives",
        "pyrox_xtreme.simulations",
    ],
    # manipy.sklearn needs scikit-learn (manipy's sklearn extra), which no
    # environment installs
    "manipy-jax": ["manipy", "manipy.datasets", "manipy.hsi", "manipy.metrics"],
    "rbig": ["rbig"],
}
# The GeoModels export their APIs from subpackages, which are listed one by one.
GEOMODELS: dict[str, list[str]] = {
    "plumax": [
        "plumax",
        *(
            f"plumax.{sub}"
            for sub in (
                "gauss_plume",
                "gauss_puff",
                "lagrangian",
                "les_fvm",
                "met",
                "population",
                "coupled",
                "operators",
                "adapters",
                "radtran",
                "hapi_lut",
                "assimilation",
                "matched_filter",
            )
        ),
    ],
    "radtrax": [
        "radtrax",
        *(
            f"radtrax.{sub}"
            for sub in (
                "atmosphere",
                "spectroscopy",
                "solvers",
                "surface",
                "instrument",
                "slab",
                "retrieval",
                "geo",
            )
        ),
    ],
    # the umbrella installs the workspace packages and holds no code
    "sesmax": [],
    "sesmax-core": [
        "sesmax_core",
        *(
            f"sesmax_core.{sub}"
            for sub in (
                "component",
                "da",
                "domain",
                "fields",
                "flows",
                "forcing",
                "gfd",
                "guards",
                "io",
                "operators",
                "scales",
                "solvers",
                "terms",
                "train",
                "validation",
                "vertical",
            )
        ),
    ],
    "sesmax-param": [
        "sesmax_param",
        *(
            f"sesmax_param.{sub}"
            for sub in (
                "basis",
                "da",
                "error",
                "forcing",
                "multiscale",
                "parameterizations",
                "priors",
            )
        ),
    ],
    "sesmax-ocean": [
        "sesmax_ocean",
        *(
            f"sesmax_ocean.{sub}"
            for sub in (
                "basins",
                "checks",
                "errors",
                "eval",
                "forcing",
                "initial_conditions",
                "observables",
                "priors",
                "qg",
                "resolution",
                "scenarios",
                "spherical",
                "swm",
                "terms",
            )
        ),
    ],
    "sesmax-experiment": [
        "sesmax_experiment",
        *(
            f"sesmax_experiment.{sub}"
            for sub in ("checkpoint", "components", "monitor", "problem", "run", "sim")
        ),
    ],
}

# The four layers as {layer: (title, libraries, index page, layers it is checked
# with)}, in the order of the environments: GeoStack is in every one, and each
# later layer adds one. Edges between layers point down: GeoModels may import
# GeoML, GeoStack and GeoNumerics; GeoML may import GeoStack and GeoNumerics;
# GeoStack may import GeoNumerics, which imports none of the others. Of
# GeoNumerics, GeoStack's environment holds only geophysix, radiomax and gridax, so
# GeoStack's names are not checked with it.
LAYERS: dict[str, tuple[str, dict[str, list[str]], Path, tuple[str, ...]]] = {
    "geostack": ("GeoStack", UPSTREAM, INDEX, ()),
    "numerics": (
        "GeoNumerics",
        NUMERICS,
        ROOT / "docs" / "api" / "capabilities_numerics.md",
        (),
    ),
    "geoml": (
        "GeoML",
        GEOML,
        ROOT / "docs" / "api" / "capabilities_geoml.md",
        ("numerics", "geostack"),
    ),
    "geomodels": (
        "GeoModels",
        GEOMODELS,
        ROOT / "docs" / "api" / "capabilities_geomodels.md",
        ("geoml", "numerics", "geostack"),
    ),
}

# Layers a layer may import though it is not checked with them.
ALSO_MAY_IMPORT: dict[str, tuple[str, ...]] = {"geostack": ("numerics",)}

_RBIG = (
    "rbig's on NumPy, for its own rotation-based model, beside gauss_flows_models' in"
    " JAX; no library imports rbig"
)
_RBIG_LAW = "rbig's samples of a known law, for its tests and tutorials, beside "
_DIAGNOSTIX_SCORE = (
    "sesmax_ocean.eval's reads the model's grid and mask, then calls"
    " diagnostix.skill's on arrays"
)

# Names two homes may share on purpose, and why: {name: reason}.
_GP_LIKELIHOOD = (
    "pyrox-gp's observation model builds the gaussx likelihood of the same name"
    " (pyrox#375); the numerics are gaussx's"
)
_GP_KERNEL = (
    "pyrox-gp's kernel is kernellib's with priors and guides on its"
    " hyperparameters, and freezes into the kernellib kernel of the same name"
)
_NN_LAYER = (
    "pyrox_nn's layer is a PyroxModule around geonnax's layer of the same name,"
    " with priors on its weights"
)
_MESH_TWIN = (
    "meshax's on a triangle mesh beside gridax's on a C-grid: the same operation,"
    " named alike because the two libraries are twins"
)
_XROPS = (
    "xrops' on labelled xarray data beside another library's on arrays, a GeoArray"
    " or a C-grid: the same quantity or operation, one name per carrier"
)
_XROPS_OPERATOR = (
    "xrops' operator on labelled xarray data beside the record diagnostix returns the"
    " same calculation in"
)
_XROPS_FOURIER = (
    "xrops' deterministic features of a DataArray, 2ᵏ·scale·x with the sines first,"
    " beside functax's and pyrox_nn's, 2π·2ᵈ·x with the cosines first"
)
_XROPS_SCALE = (
    "xrops' in units of the sampling step x0, on arrays and DataArrays, beside"
    " functax's in units of the scale, which it calls"
)
_SENSOR_PRESET = (
    "a geoops operator beside its preset for one sensor in each sensor's"
    " subpackage of geoproducts"
)
_SENSOR = (
    "each sensor's subpackage of geoproducts names its parallel objects alike, so"
    " the module says which sensor (geotoolz's AGENTS.md)"
)
ALLOWED_SHARED_NAMES: dict[str, str] = {
    "Centred": _MESH_TWIN,
    "Dirichlet": _MESH_TWIN,
    "Outflow": _MESH_TWIN,
    "Upwind": _MESH_TWIN,
    "Wall": _MESH_TWIN,
    "advect": _MESH_TWIN,
    "area_mean": _MESH_TWIN,
    "area_sum": _MESH_TWIN,
    "curl": (
        "meshax's on a triangle mesh, gridax's on a C-grid and kernellib's on a kernel"
    ),
    "diffuse": _MESH_TWIN,
    "helmholtz_operator": _MESH_TWIN,
    "LeastSquares": (
        "meshax's rule for a gradient at a vertex beside sesmax_experiment.problem's"
        " least-squares method"
    ),
    "GeometryError": (
        "functax, meshax and sesmax_ocean each raise their own GeometryError, a"
        " subclass of the library's base error"
    ),
    "icosphere": (
        "meshax's wraps the arrays of functax.geometry's icosphere in a TriMesh"
    ),
    "effective_sample_size": (
        "diagnostix.skill's of a correlated series beside integrix.expect's of"
        " importance weights"
    ),
    "project": (
        "diagnostix.eofs' of a field on its EOFs beside gaussx_linalg's on a subspace"
    ),
    "reconstruct": (
        "diagnostix.eofs' of a field from its EOFs beside gridax's of face values"
    ),
    "Distance": (
        "diagnostix.trajectories' type for the choice of a distance beside"
        " kernellib's kernel"
    ),
    "Tanh": "rbig's bijector beside kernellib's kernel",
    "WaveletTransform": (
        "diagnostix.spectra's result of a wavelet transform beside rbig's image"
        " transform"
    ),
    "beta": _RBIG_LAW + "geophysix.rotation's gradient of the Coriolis parameter",
    "entropy_reduction": _RBIG,
    "information_reduction": _RBIG,
    "negative_log_likelihood": _RBIG,
    "negentropy": _RBIG,
    "total_correlation": _RBIG,
    "uniform": _RBIG_LAW + "tracerax.velocity's uniform velocity",
    "bias": "diagnostix.skill's score beside sesmax_param's model-error term",
    "geostrophic_imbalance": _DIAGNOSTIX_SCORE,
    "lognormal": _RBIG_LAW + "sesmax_param's lognormal prior",
    "qg_balance_residual": _DIAGNOSTIX_SCORE,
    "rms_divergence": _DIAGNOSTIX_SCORE,
    "DenseRank1": _NN_LAYER,
    "LayerNormEnsemble": _NN_LAYER,
    "MCSigmoidDenseFA": _NN_LAYER,
    "MCSoftmaxDenseFA": _NN_LAYER,
    "MultiHeadAttentionBE": _NN_LAYER,
    "RandomFeatureGaussianProcess": _NN_LAYER,
    "BernoulliLikelihood": _GP_LIKELIHOOD,
    "GaussianLikelihood": _GP_LIKELIHOOD,
    "HeteroscedasticGaussianLikelihood": _GP_LIKELIHOOD,
    "PoissonLikelihood": _GP_LIKELIHOOD,
    "SoftmaxLikelihood": _GP_LIKELIHOOD,
    "StudentTLikelihood": _GP_LIKELIHOOD,
    "Constant": _GP_KERNEL,
    "Cosine": _GP_KERNEL,
    "DerivativeIndexed": _GP_KERNEL,
    "Matern": _GP_KERNEL,
    "Periodic": _GP_KERNEL,
    "Polynomial": _GP_KERNEL,
    "RationalQuadratic": _GP_KERNEL,
    "White": _GP_KERNEL,
    "Operator": (
        "pipekit_ops.Operator is the base (geotoolz re-exports it); xrops.Operator"
        " subclasses it with xarray DataTree dispatch for the xrops operators."
    ),
    "stack": (
        "pipekit_array.stack adds a leading dim on any named carrier and never"
        " aligns; geoarray.stack stacks GeoArrays on one grid."
    ),
    "Reduce": (
        "pipekit_ops.Reduce is a left fold of an operator over a sequence;"
        " pipekit_array.Reduce reduces a named array over named dims."
    ),
    "Rename": (
        "pipekit_ops.Rename renames the keys of a dict carrier;"
        " pipekit_array.Rename renames the dims of a named array."
    ),
    "pad": (
        "pipekit_array.pad pads named dims of any named carrier;"
        " geoarray.pad pads a GeoArray's spatial axes and moves its transform."
    ),
    "CallableObs": (
        "vardax.CallableObs subclasses pipekit_cycle.CallableObs as an Equinox"
        " module, so vardax's solvers and pipekit-cycle share one family."
    ),
    "Shift": (
        "pipekit_array.Shift shifts data along named dims; kernellib.Shift is"
        " the input warp x - offset of a kernel."
    ),
    "Squeeze": (
        "pipekit_array.Squeeze drops named length-1 dims;"
        " gauss_flows_maps.bijections.Squeeze is a volume-preserving bijection"
        " that trades spatial extent for channels."
    ),
    "compose": (
        "pipekit_ops.compose composes operators right to left;"
        " functax.interp.compose composes two interpolation stencils into one."
    ),
    "window": (
        "pipekit_array.window makes sliding windows along a named dim;"
        " functax.geometry.window selects a window of an affine grid."
    ),
    "ForwardModel": (
        "pipekit_cycle.ForwardModel (re-exported by vardax) is the protocol for"
        " advancing a state by dt; radtrax.ForwardModel is the radiative-transfer"
        " chain from state to band values."
    ),
    "GaussianNoise": (
        "geoops.GaussianNoise adds sensor noise to imagery;"
        " plumax.gauss_plume.GaussianNoise is a homoscedastic likelihood."
    ),
    "Instrument": (
        "radtrax.instrument.Instrument is the spectral-response protocol;"
        " plumax.coupled.Instrument is one satellite's geometry and error budget."
    ),
    "GridError": (
        "radtrax and vardax each raise their own GridError, as with"
        " ValidationError, so a caller can catch one library's failures."
    ),
    "ShapeError": (
        "radtrax and vardax each raise their own ShapeError, as with"
        " ValidationError, so a caller can catch one library's failures."
    ),
    "Composite": (
        "geoops.Composite builds a band composite; pipekit_train.Composite is"
        " a weighted sum of losses."
    ),
    "register": (
        "pipekit_ops.register marks a class as loadable by loads_sandboxed;"
        " xrproducts.register adds a Variable to the CF variable registry."
    ),
    "integrate": (
        "integrix.rule.integrate weighs values by a rule;"
        " tracerax.advect.integrate runs a particle step over a duration."
    ),
    "Estimator": (
        "pipekit_array.Estimator is the scikit-learn operator on a named"
        " carrier; pipekit_evaluate.Estimator is the benchmark protocol for a"
        " rung that maps observations to an Estimate."
    ),
    "Stage": (
        "geonnax.Stage is one encoder/decoder stage of a U-Net;"
        " pipekit_evaluate.Stage is the enum of where in a model's life a score"
        " may run."
    ),
    "ValidationError": (
        "functax, argminax, integrix, radiomax and tracerax each raise their own"
        " ValidationError, a subclass of the library's base error, so a caller can"
        " catch one library's failures without the others'."
    ),
    "MissingExtraError": (
        "functax, argminax and meshax each raise their own MissingExtraError, naming"
        " the extra of that library to install."
    ),
    "GaussianRegressionHead": (
        "geonnax.GaussianRegressionHead is the mean plus log-scale head;"
        " pyrox_nn.GaussianRegressionHead wraps it and samples its four weight"
        " arrays under Gaussian priors."
    ),
    "SphericalHarmonicFeatures": (
        "kernellib.SphericalHarmonicFeatures is the deterministic feature map"
        " of a zonal kernel truncated at degree L;"
        " pyrox_nn.SphericalHarmonicFeatures is the weight-space GP on the same"
        " harmonics and Funk-Hecke coefficients, with a standard normal prior"
        " on the weights."
    ),
    "ApplyMask": (
        "geoops' on a GeoArray, xrops' on a Dataset and gridax's on a C-grid field:"
        " one name per carrier"
    ),
    "BBox": (
        "xrproducts' class of a lon/lat box beside geoproducts.carbonmapper's aliases"
        " of the (west, south, east, north) tuple its API takes, one per module"
    ),
    "Bias": "xrops' mean-error score beside gridax.stencils' upwind side of a stencil",
    "Correlation": "xrops' Pearson score beside functax.filter's linear filter",
    "Gas": (
        "geophysix.constants' record of a gas's constants beside geoproducts' enum of"
        " the species in the Carbon Mapper catalog"
    ),
    "Grid": (
        "geoarray's transform, CRS and shape beside xrops' pair of 1-D lon/lat"
        " coordinates to bin onto"
    ),
    "JaxModelOp": (
        "xrops' calls a JAX model on a feature dimension of a DataArray;"
        " pipekit_jax's wraps an eqx.Module and saves its weights"
    ),
    "LocalFrame": (
        "xrops' projected CRS with an origin beside plumax.met's UTM metres from the"
        " origin of the analysis grid"
    ),
    "MSE": "xrops' score of a Dataset beside pipekit_train's training loss",
    "ModelOp": (
        "geoops' of a callable on a GeoArray, xrops' of a trained model on a"
        " DataArray and sesmax_core's of a forward model"
    ),
    "MaskClouds": _SENSOR_PRESET,
    "NDVI": _SENSOR_PRESET,
    "TrueColor": _SENSOR_PRESET,
    "divergence": (
        "xrops.grad's of any vector field and dims, xrops.ocn's of the velocity (u,"
        " v), beside gridax's, functax's and kernellib's on their own objects"
    ),
    "kinetic_energy": (
        "gridax's field on a C-grid, xrops.ocn's on a Dataset and"
        " sesmax_ocean.eval's integral over the domain"
    ),
    "BANDS": _SENSOR,
    "CHANNELS": _SENSOR,
    "DAY_CLOUD_PHASE": _SENSOR,
    "DayCloudPhase": _SENSOR,
    "EMISSIVE_CHANNELS": _SENSOR,
    "FIRE_TEMPERATURE": _SENSOR,
    "FireTemperature": _SENSOR,
    "L2Reader": _SENSOR,
    "L2_DEFAULT_VARIABLES": _SENSOR,
    "NATURAL_COLOR": _SENSOR,
    "NaturalColor": _SENSOR,
    "ParallaxCorrect": _SENSOR,
    "RECIPES": _SENSOR,
    "REFLECTIVE_CHANNELS": _SENSOR,
    "Reader": _SENSOR,
    "Recipe": (
        "geoproducts' record of a colour recipe (recipes) beside the function that"
        " turns it into a geoops operator for one sensor (presets)"
    ),
    "SATELLITE_HEIGHT_M": _SENSOR,
    "TRUE_COLOR": _SENSOR,
    "bucket": _SENSOR,
    "download": _SENSOR,
    "parse_key": _SENSOR,
    "product_code": _SENSOR,
    "url": _SENSOR,
    "CleanMask": _XROPS,
    "Coarsen": _XROPS,
    "Coherence": _XROPS_OPERATOR,
    "CrossSpectrum": _XROPS_OPERATOR,
    "DieboldMariano": _XROPS_OPERATOR,
    "Divergence": _XROPS,
    "Enstrophy": _XROPS,
    "FourierFeatures": _XROPS_FOURIER,
    "KineticEnergy": _XROPS,
    "OkuboWeiss": _XROPS,
    "PSDScore": _XROPS_OPERATOR,
    "RandomFourierFeatures": _XROPS,
    "Rasterize": _XROPS,
    "RelativeVorticity": _XROPS,
    "RotarySpectrum": _XROPS_OPERATOR,
    "Vectorize": _XROPS,
    "WaveletPSDScore": _XROPS_OPERATOR,
    "add_climatology": _XROPS,
    "advection": _XROPS,
    "apply_mask": _XROPS,
    "boundary_flux": _XROPS,
    "coarsen": _XROPS,
    "coherence": _XROPS,
    "column_integral": _XROPS,
    "column_mass_to_delta_vmr": _XROPS,
    "correlation": _XROPS,
    "cross_spectrum": _XROPS,
    "curvature_vorticity": _XROPS,
    "cwt": _XROPS,
    "dct": _XROPS,
    "density_inversion_fraction": _XROPS,
    "dry_air_column": _XROPS,
    "dst": _XROPS,
    "energy_distance": (
        "xrops' NumPy copy on DataArrays, unbiased by default, beside kernellib's,"
        " its home, in JAX and biased by default"
    ),
    "enstrophy": _XROPS,
    "footprint": _XROPS,
    "fourier_features": _XROPS_FOURIER,
    "frontogenesis": _XROPS,
    "gradient_difference": _XROPS,
    "hypsometric_height": _XROPS,
    "idct": _XROPS,
    "idst": _XROPS,
    "integral_scale": _XROPS,
    "lapse_rate": _XROPS,
    "mae": _XROPS,
    "mixed_layer_depth": _XROPS,
    "nrmse_score": _XROPS,
    "okubo_weiss": _XROPS,
    "overlap_weights_1d": (
        "a duplicate: xrops' NumPy original beside functax.interp's, which computes"
        " the same matrix; it goes when xrops calls functax's"
    ),
    "pbl_height_bulk_richardson": _XROPS,
    "phase_shift_error": _XROPS,
    "power_spectrum": _XROPS,
    "psd_score": _XROPS,
    "r2_score": _XROPS,
    "rank_histogram": _XROPS,
    "remap_axis": _XROPS,
    "resolved_scale": _XROPS,
    "rmse": _XROPS,
    "rotary_spectrum": _XROPS,
    "scale_to_wavenumber": _XROPS_SCALE,
    "shear_strain": _XROPS,
    "shear_vorticity": _XROPS,
    "spatial_mosaic": _XROPS,
    "tensor_strain": _XROPS,
    "wavelet_psd_score": _XROPS,
    "wavelet_significance": (
        "xrops' mask of the wavelet power above the noise beside diagnostix.spectra's"
        " threshold that the noise exceeds"
    ),
    "wavenumber_to_scale": _XROPS_SCALE,
    "wind_components": _XROPS,
    "wind_direction": _XROPS,
    "wind_speed": _XROPS,
}

# Name clashes the layers above GeoStack ship today, as {layer: {name: why}}.
# Unlike ALLOWED_SHARED_NAMES these are not endorsed: most are duplicate
# implementations. The check fails on a clash missing from this list and on an
# entry that no longer clashes, so the list can only shrink.
_PORTED = "ported from plumax to radtrax; leaves plumax with plumax#133"
_FX_KERNELS = "functax.interp's RBF kernels beside kernellib's covariance kernels"
_GRIDAX = "gridax's function on a C-grid beside another library's on something else"
_DIFFOPS = (
    "gridax's on a C-grid, functax.diffops' on a function and kernellib's on a kernel"
)
_TRANSFORMS = (
    "moved from spectraldiffx to functax.transform (spectraldiffx#166);"
    " spectraldiffx keeps its own copy"
)
_SESMAX_ERRORS = (
    "sesmax_ocean.errors' own exception beside another library's (sesmax#433)"
)
_SAME_NAME = "different objects under one name in several GeoML and GeoStack libraries"
_NUMERICS = "the same solver in several GeoNumerics libraries"
_VARDAX = "vardax's own copy of a pipekit-cycle name"
_PLUME_PUFF = "the same name in plumax's plume and puff models"
_DIVERGENCES = "Gaussian divergences in both gauss_flows_models and gaussx"

KNOWN_CLASHES: dict[str, dict[str, str]] = {
    "numerics": {
        "Box": (
            "integrix.expect's uniform probability measure on a box beside"
            " tracerax.advect's half-open spatial box (tracerax#89)"
        ),
        "CapacitanceSolver": _NUMERICS,
        "MultigridSolver": _NUMERICS,
        "Scheme": "functax.interp's interpolation scheme, gridax.schemes' stencil one",
        "ChebyshevTransform1D": _TRANSFORMS,
        "ChebyshevTransform2D": _TRANSFORMS,
        "SphericalHarmonicTransform": _TRANSFORMS,
        "build_capacitance_solver": _NUMERICS,
        "push_forward": (
            "argminax.curvature's map out of whitened coordinates beside"
            " argminax.solve's linearisation through a reparametrisation"
            " (argminax#119)"
        ),
        "cell_area": (
            "functax.quad's quadrature rule of a grid beside geophysix.earth's areas"
            " on the ellipsoid"
        ),
        "coriolis": (
            "gridax's tendencies (f v, -f u) beside geophysix's Coriolis parameter f"
        ),
        "difference": "gridax's on a C-grid beside gridax.analysis' on bare arrays",
        "gradient": _DIFFOPS,
        "interior": (
            "gridax's field without its ghost ring beside gridax.stencils' padding"
        ),
        "laplacian": _DIFFOPS,
        "sqrt": "gaussx's matrix square root beside gridax.fields' element-wise one",
        "vertical_velocity": (
            "gridax's, from a divergence, beside geophysix.thermo's, from ω"
        ),
    },
    "geoml": {
        "Augment": "different objects in gauss_flows_maps and xrtoolz",
        "Axis": "functax.geometry.Axis beside pipekit-evaluate's evaluation Axis",
        "Cubic": _FX_KERNELS,
        "Difference": _GRIDAX,
        "Graph": "kernellib's Graph beside pipekit's operator Graph",
        "Identity": "functax.interp.Identity beside geoops' Identity operator",
        "ImplicitAdjoint": _VARDAX,
        "Kernel": "functax.interp's RBF kernel protocol beside pyrox-gp's Kernel",
        "Kronecker": "Kronecker structures in both gaussx and pyrox-lgm",
        "Linear": _FX_KERNELS,
        "LinearBasis": "functax.interp.LinearBasis beside vardax's LinearBasis",
        "LinearObs": _VARDAX,
        "OrthogonalRandomFeatures": "random features in geonnax, kernellib, pyrox-nn",
        "Pick": "pipekit_ops' on a dict of outputs beside gridax.pipekit's on a tuple",
        "Prior": "different objects in pipekit-evaluate and vardax",
        "RBF": _FX_KERNELS,
        "RecursiveCheckpointAdjoint": _VARDAX,
        "ReducedBasis": _VARDAX,
        "SphericalHarmonicTransform": "spherical harmonics, geonnax and spectraldiffx",
        "Wendland": _FX_KERNELS,
        "combine": "gridax's on fields beside pipekit_array's on named carriers",
        "funk_hecke_coefficients": (
            "pyrox-gp's deprecated copy forwards to kernellib's; it goes when pyrox"
            " removes it"
        ),
        "gaussian_entropy": _DIVERGENCES,
        "kl_divergence": _DIVERGENCES,
        "to_dimarray": "geoarray's and gridax's, each of its own carrier",
        "to_optimistix_adjoint": (
            "moved from vardax to argminax.adjoint (vardax#278); the vardax pin"
            " predates it"
        ),
        "where": "gridax.fields' on fields beside pipekit_array's on named carriers",
    },
    "geomodels": {
        "ConfigurationError": _SESMAX_ERRORS,
        "Constants": (
            "geophysix.constants' physical constants beside"
            " sesmax_ocean.scenarios' constants of a basin (sesmax#433)"
        ),
        "Diagnostics": _SAME_NAME,
        "Domain": _SAME_NAME,
        "Gaussian": (
            "pyrox_lgm's Gaussian likelihood beside sesmax_param.priors'"
            " diagonal Gaussian prior of a leaf (sesmax#433)"
        ),
        "InstrumentSpec": _PORTED,
        "PosteriorCovariance": (
            "functax.interp's kriging covariance beside plumax.les_fvm's"
        ),
        "Scaled": _SAME_NAME,
        "Sum": _SAME_NAME,
        "infer_emission_rate": _PLUME_PUFF,
        "number_density": (
            "radtrax's in atm and cm⁻³, around geophysix.thermo's in Pa and m⁻³"
        ),
    },
}

# The public modules whose names the index still leaves out, by layer; an entry
# covers all of a module's names and the modules below it. The check fails on a
# module missing from this list and on an entry that has no gap left, so the
# list can only shrink: to close one, add the module to its library's list above.
KNOWN_UNLISTED: dict[str, tuple[str, ...]] = {
    "geostack": (
        "geoarray.coords",
        "geoarray.interop.georeader",
        "geoarray.interop.xarray",
        "geoarray.types",
        "geocatalog.backends",
        "geocatalog.build",
        "geocatalog.grid",
        "geocatalog.load",
        "geocatalog.matchup",
        "geocatalog.patch",
        "geocatalog.sources",
        "geocatalog.staging",
        "geocatalog.states",
        "geocatalog.storage",
        "geocatalog.utils",
        "geocloud.cache",
        "geocloud.cog",
        "geocloud.credentials",
        "geocloud.files",
        "geocloud.fs",
        "geocloud.hdf",
        "geocloud.icechunk",
        "geocloud.store",
        "geoops.augment",
        "geoops.carrier",
        "geoops.compositing",
        "geoops.einx",
        "geoops.feature",
        "geoops.geom",
        "geoops.indices",
        "geoops.io",
        "geoops.mask",
        "geoops.measure",
        "geoops.normalize",
        "geoops.patch_ops",
        "geoops.qa",
        "geoops.radiometry",
        "geoops.restore",
        "geoops.segment",
        "geoops.spectral",
        "geoops.testing",
        "geoops.viz",
        "geopatcher.config",
        "geopatcher.fields",
        "geopatcher.integrations.pipekit",
        "geopatcher.integrations.train",
        "geopatcher.matched",
        "geopatcher.observe",
        "geopatcher.run",
        "geopatcher.spatial.aggregation",
        "geopatcher.spatial.geometry",
        "geopatcher.spatial.sampler",
        "geopatcher.spatial.window",
        "geopatcher.temporal.aggregation",
        "geopatcher.temporal.geometry",
        "geopatcher.temporal.sampler",
        "geopatcher.temporal.stencils",
        "geopatcher.temporal.window",
        "georeader.readers.carbonmapper",
        "pipekit_array.arrays",
        "pipekit_array.bridges.einx",
        "pipekit_array.bridges.sklearn",
        "pipekit_array.bridges.xarray",
        "pipekit_array.kernels",
        "pipekit_array.named",
        "pipekit_array.testing",
        "pipekit_evaluate.benchmark",
        "pipekit_evaluate.scoring",
        "pipekit_experiment.bridges.mlflow",
        "pipekit_ops.core",
        "pipekit_ops.saving",
        "pipekit_ops.testing",
        "pipekit_train.backends.blackjax",
        "pipekit_train.backends.equinox",
        "pipekit_train.backends.keras",
        "pipekit_train.backends.numpyro",
        "pipekit_train.data",
        "pipekit_train.losses",
    ),
    "numerics": (
        "argminax.bayesopt",
        "argminax.blr",
        "functax.basis.eigen",
        "functax.basis.features",
        "functax.basis.fourier",
        "functax.basis.local",
        "functax.basis.polynomial",
        "functax.basis.slepian",
        "functax.basis.sphere",
        "functax.basis.vector",
        "gridax.advection.kernels",
        "gridax.pipekit.testing",
    ),
    "geoml": (
        "gauss_flows_maps.monotone",
        "gauss_flows_maps.reparam",
        "geonnax.backbones",
        "geonnax.encoders",
        "geonnax.layers",
        "geonnax.operators",
        "kernellib.functional",
        "kernellib.sklearn",
        "manipy.sklearn",
        "pyrox.likelihoods",
        "pyrox_nn.api",
        "pyrox_nn.preprocessing",
        "pyrox_ssm.ensemble",
        "pyrox_ssm.flows",
        "pyrox_ssm.particle",
        "pyrox_xtreme.point_processes.distributions",
        "vardax.adapters.pipekit_train",
        "vardax.adjoints",
        "vardax.examples",
    ),
    "geomodels": (
        "plumax.coupled.forward",
        "plumax.coupled.inversion",
        "plumax.coupled.quality",
        "plumax.coupled.rtm",
        "plumax.errors",
        "plumax.gauss_plume.mo_dispersion",
        "plumax.gauss_plume.plume_rise",
        "plumax.geo",
        "plumax.les_fvm.boundary",
        "plumax.les_fvm.diffusion",
        "plumax.les_fvm.grid",
        "plumax.met.era5",
        "plumax.met.field",
        "plumax.met.frames",
        "plumax.met.surface_layer",
        "plumax.met.time",
        "plumax.obs",
        "plumax.pipelines",
        "plumax.population.fitting",
        "plumax.population.importance",
        "plumax.population.pod",
        "plumax.population.processes",
        "plumax.population.validation",
        "plumax.priors",
        "plumax.vetting",
        "radtrax.instrument.srf",
        "radtrax.optics",
        "radtrax.radiometry",
        "radtrax.retrieval.absorption",
        "radtrax.retrieval.band_table",
        "radtrax.retrieval.matched_filter",
        "radtrax.retrieval.mbmp",
        "radtrax.retrieval.var3d",
        "radtrax.spectroscopy.hitran",
        "radtrax.spectroscopy.solar",
        "radtrax.spectroscopy.synthetic",
        "radtrax.spectroscopy.table_cache",
    ),
}


_AUTOREF = re.compile(r"\[([^\]]+)\]\[[^\]]*\]")
# A full stop that ends a sentence (not "e.g." / "i.e." / "etc.").
_SENTENCE_END = re.compile(r"(?<!e\.g)(?<!i\.e)(?<!etc)\.\s+(?=[A-Z])")
UPSTREAM_MARKER = "<!-- upstream -->"


def _first_line(text: str) -> str:
    """The docstring's summary: its first sentence, on one line."""
    paragraph = text.strip().split("\n\n")[0]
    line = " ".join(part.strip() for part in paragraph.splitlines())
    line = _AUTOREF.sub(r"\1", line)
    sentence = _SENTENCE_END.split(line, maxsplit=1)[0]
    if sentence != line:
        line = sentence + "."
    if len(line) > 160:
        line = line[:157].rstrip() + "..."
    return line.replace("|", "\\|")


def _kind(obj: object) -> str:
    if inspect.isclass(obj):
        return "class"
    if callable(obj):
        return "function"
    return "constant"


def _origin(obj: object) -> str:
    module = getattr(obj, "__module__", None)
    if not isinstance(module, str) or not (callable(obj) or inspect.isclass(obj)):
        module = type(obj).__module__
    return module


def _repr(obj: object) -> str:
    """``repr(obj)``, with a set's members sorted and no memory addresses.

    A set's order follows string hashing, which Python salts per process, and
    the functions of a dict carry their addresses, so a plain ``repr`` would
    change the index from one run to the next.
    """
    if not isinstance(obj, set | frozenset) or not obj:
        return re.sub(r" at 0x[0-9a-f]+", "", repr(obj))
    members = "{" + ", ".join(sorted(repr(m) for m in obj)) + "}"
    return members if type(obj) is set else f"{type(obj).__name__}({members})"


def _summary(obj: object, *, home: str) -> str:
    origin = _origin(obj).split(".")[0]
    if origin != home and (callable(obj) or inspect.isclass(obj)):
        return f"Re-exported from `{origin}`."
    if not callable(obj):
        value = _repr(obj)
        return f"`{value if len(value) <= 60 else value[:57] + '...'}`".replace(
            "|", "\\|"
        )
    return _first_line(inspect.getdoc(obj) or "")


class _NeedsExtra:
    """Stands in for a lazily exported name whose optional dependency is absent."""

    def __init__(self, err: ImportError) -> None:
        self.missing = err.name


def _get(module: types.ModuleType, name: str) -> object:
    """``getattr``, tolerating a lazy export whose optional dependency is absent."""
    try:
        return getattr(module, name)
    except ImportError as err:
        return _NeedsExtra(err)


def _row(name: str, obj: object, *, home: str) -> tuple[str, str, str]:
    if isinstance(obj, _NeedsExtra):
        dep = f"`{obj.missing}`" if obj.missing else "an optional dependency"
        return (name, "lazy", f"Needs {dep}.")
    return (name, _kind(obj), _summary(obj, home=home))


def _public(module: types.ModuleType) -> list[str]:
    """``__all__``, else the classes and functions the module defines."""
    names = getattr(module, "__all__", None)
    if names is None:
        names = [
            n
            for n, obj in vars(module).items()
            if not n.startswith("_")
            and (inspect.isclass(obj) or inspect.isfunction(obj))
            and obj.__module__ == module.__name__
        ]
    return [
        n
        for n in names
        if not n.startswith("__") and not isinstance(_get(module, n), types.ModuleType)
    ]


def modules() -> list[str]:
    """``PACKAGE`` and every submodule with no ``_``-prefixed component."""
    package = PACKAGE
    if package is None:
        return []
    root = importlib.import_module(package)
    found = [package]
    for info in pkgutil.walk_packages(root.__path__, prefix=f"{package}."):
        if any(part.startswith("_") for part in info.name.split(".")):
            continue
        found.append(info.name)
    return sorted(found)


def _libraries(layer: str) -> dict[str, list[str]]:
    """The layer's libraries and those of every layer it may import."""
    _, own, _, below = LAYERS[layer]
    out = dict(own)
    for lower in below:
        out.update(LAYERS[lower][1])
    return out


def collect(layer: str = "geostack") -> tuple[dict[str, list[tuple]], list[str]]:
    """``{module: [(name, kind, summary)]}`` and the list of name clashes.

    Each object is listed once, at the first module (in sorted order, so the
    shortest public path) that exports it. Clashes are checked across the
    layer and the layers it may import.
    """
    index: dict[str, list[tuple]] = defaultdict(list)
    owners: dict[str, dict[str, object]] = defaultdict(dict)
    seen: set[int] = set()
    for module_name in modules():
        module = importlib.import_module(module_name)
        for name in _public(module):
            obj = getattr(module, name)
            owners[name][f"{module_name}.{name}"] = obj
            if id(obj) in seen and not isinstance(obj, int | float | str):
                continue
            seen.add(id(obj))
            index[module_name].append(
                (name, _kind(obj), _summary(obj, home=str(PACKAGE)))
            )
    for upstream_modules in _libraries(layer).values():
        for module_name in upstream_modules:
            try:
                upstream = importlib.import_module(module_name)
            except ImportError:
                continue
            for name in _public(upstream):
                owners[name][f"{module_name}.{name}"] = _get(upstream, name)
    clashes = []
    for name, homes in sorted(owners.items()):
        if name in ALLOWED_SHARED_NAMES:
            continue
        if len({id(o) for o in homes.values()}) > 1:
            clashes.append(f"{name}: {', '.join(sorted(homes))}")
    return index, clashes


def _keyed(module: types.ModuleType) -> dict[str, tuple[int | str, object]]:
    """``{public name: (key, object)}``, the key the same wherever it is exported.

    The key is the object's ``id``, or the name of a lazy export whose optional
    dependency is absent. Holding the object keeps its ``id`` from being reused.
    """
    out: dict[str, tuple[int | str, object]] = {}
    for name in _public(module):
        obj = _get(module, name)
        out[name] = (name if isinstance(obj, _NeedsExtra) else id(obj), obj)
    return out


def unlisted(layer: str) -> dict[str, list[str]]:
    """The layer's public modules that hold names its index leaves out.

    A public module is one below a listed package with no ``_``-prefixed
    component and an ``__all__``. One that needs an absent optional dependency
    is skipped.
    """
    out: dict[str, list[str]] = {}
    for listed in LAYERS[layer][1].values():
        seen: dict[int | str, object] = {}
        for name in listed:
            try:
                module = importlib.import_module(name)
            except ImportError:
                continue
            seen.update(_keyed(module).values())
        for package in sorted({name.split(".")[0] for name in listed}):
            root = importlib.import_module(package)
            for info in pkgutil.walk_packages(
                root.__path__, prefix=f"{package}.", onerror=lambda _: None
            ):
                if any(part.startswith("_") for part in info.name.split(".")):
                    continue
                try:
                    module = importlib.import_module(info.name)
                except ImportError:
                    continue
                if getattr(module, "__all__", None) is None:
                    continue
                missing = [
                    n for n, (key, _) in _keyed(module).items() if key not in seen
                ]
                if missing:
                    out[info.name] = missing
    return out


def check_unlisted(layer: str) -> tuple[dict[str, list[str]], list[str]]:
    """Gaps missing from ``KNOWN_UNLISTED``, and known ones that are gone."""
    gaps = unlisted(layer)
    known = KNOWN_UNLISTED.get(layer, ())

    def covers(entry: str, module: str) -> bool:
        return module == entry or module.startswith(f"{entry}.")

    new = {m: n for m, n in gaps.items() if not any(covers(k, m) for k in known)}
    gone = [k for k in known if not any(covers(k, m) for m in gaps)]
    return new, gone


def known_clashes(layer: str) -> dict[str, str]:
    """``KNOWN_CLASHES`` for the layer and every layer it may import."""
    _, _, _, below = LAYERS[layer]
    out: dict[str, str] = {}
    for name in (*below, layer):
        out.update(KNOWN_CLASHES.get(name, {}))
    return out


def check_clashes(layer: str) -> tuple[list[str], list[str]]:
    """Clashes missing from ``KNOWN_CLASHES``, and known ones that are gone."""
    _, clashes = collect(layer)
    known = known_clashes(layer)
    names = {c.split(":", 1)[0] for c in clashes}
    new = [c for c in clashes if c.split(":", 1)[0] not in known]
    gone = sorted(set(known) - names)
    return new, gone


def _table(rows: list[tuple]) -> list[str]:
    out = ["| Name | Kind | What it does |", "|---|---|---|"]
    out += [f"| `{r[0]}` | {r[1]} | {r[2]} |" for r in rows]
    return [*out, ""]


def _package_part() -> tuple[list[str], int]:
    index, _ = collect()
    out: list[str] = []
    total = 0
    for module_name in modules():
        rows = index.get(module_name, [])
        if not rows:
            continue
        total += len(rows)
        title = _first_line(importlib.import_module(module_name).__doc__ or "")
        out += [f"## `{module_name}`", "", title, "", *_table(sorted(rows))]
    return out, total


def _upstream_part(libraries: dict[str, list[str]]) -> list[str]:
    """Each upstream object once, at the first module (in ``libraries`` order)."""
    out: list[str] = []
    seen: set[int] = set()
    for package, upstream_modules in libraries.items():
        out += [f"## Upstream: `{package}`", "", UPSTREAM_BLURB[package], ""]
        for module_name in upstream_modules:
            try:
                module = importlib.import_module(module_name)
            except ImportError:
                continue
            home = module_name.split(".")[0]
            rows = []
            for name in sorted(_public(module)):
                obj = _get(module, name)
                if id(obj) in seen and not isinstance(obj, int | float | str):
                    continue
                seen.add(id(obj))
                rows.append(_row(name, obj, home=home))
            if rows:
                out += [f"### `{module_name}`", "", *_table(rows)]
    return out


def _versions(libraries: dict[str, list[str]]) -> str:
    return ", ".join(f"{p} {importlib.metadata.version(p)}" for p in libraries)


def _layer_links(layer: str) -> list[str]:
    """One line linking every layer's index page, this one in bold."""
    parts = []
    for name, (title, _, page, _) in LAYERS.items():
        parts.append(f"**{title}**" if name == layer else f"[{title}]({page.name})")
    return ["Layers: " + " · ".join(parts) + ".", ""]


def render(layer: str = "geostack") -> str:
    title, libraries, _, checked = LAYERS[layer]
    below = (*checked, *ALSO_MAY_IMPORT.get(layer, ()))
    package_part, total = _package_part() if layer == "geostack" else ([], 0)
    imports = (
        "It may import " + ", ".join(LAYERS[b][0] for b in below) + "."
        if below
        else "It imports no other layer."
    )
    out = [
        f"# Capability index: {title}",
        "",
        "<!-- Generated by scripts/capabilities.py — do not edit by hand. -->",
        "",
        *_layer_links(layer),
        (
            f"Every public name in `{PACKAGE}` ({total} of them), each listed once"
            if PACKAGE
            else "Every public name in the libraries geostack builds on, each listed"
        ),
        "once under the shortest module path that exports it, with the first",
        "sentence of its docstring. Search this page before writing a",
        "loader, a model, a training step or a helper in a script or a",
        "notebook: if what you need is here, use it; if it is almost here,",
        "extend it where it lives. Regenerate with `pixi run capabilities` after",
        "changing a public API (`tests/test_capabilities.py` checks it is",
        "current).",
        "",
        f"This page is the {title} layer. {imports}",
        "",
        *package_part,
    ]
    if libraries:
        out += [
            UPSTREAM_MARKER,
            "",
            f"Listed at {_versions(libraries)}.",
            "",
            *_upstream_part(libraries),
        ]
    return "\n".join(out).rstrip() + "\n"


def stale(current: str, text: str) -> bool:
    """Whether ``current`` differs from ``text``.

    The upstream libraries are pinned by the submodules in ``references/``
    and ``pixi.lock``, so the whole page, versions included, must match:
    moving a submodule without ``pixi run capabilities`` fails the check.
    """
    return current != text


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="fail if stale")
    parser.add_argument(
        "--layer", choices=list(LAYERS), default="geostack", help="which index"
    )
    args = parser.parse_args()
    index = LAYERS[args.layer][2]
    text = render(args.layer)
    status = 0
    clashes, gone = check_clashes(args.layer)
    if clashes:
        print("Names bound to different objects in two homes:")
        print("\n".join(f"  {c}" for c in clashes))
        print("Rename one, or add it to ALLOWED_SHARED_NAMES with a reason.")
        status = 1
    if gone:
        print("No longer clash; remove them from KNOWN_CLASHES:", ", ".join(gone))
        status = 1
    if args.check:
        current = index.read_text(encoding="utf-8") if index.exists() else ""
        if stale(current, text):
            print(f"{index.relative_to(ROOT)} is stale; run `pixi run capabilities`")
            status = 1
    else:
        index.write_text(text, encoding="utf-8")
        print(f"wrote {index.relative_to(ROOT)}")
    return status


if __name__ == "__main__":
    sys.exit(main())
