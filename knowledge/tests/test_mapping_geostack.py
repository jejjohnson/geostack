"""The sea level mapping step with kernellib and gaussx in place of NumPy."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pytest

from geokb._src import entries
from geokb._src.bench import mapping


pytest.importorskip("gaussx", reason="needs the geostack extra")
pytest.importorskip("kernellib", reason="needs the geostack extra")

from geokb._src.bench import mapping_geostack


ROOT = Path(__file__).resolve().parent.parent / "kb"


def test_geostack_and_numpy_give_the_same_map():
    # Oracle: the NumPy notation of the same estimate, on the same neighbours.
    rng = np.random.default_rng(0)
    obs_locations = rng.uniform(0.0, 1e5, (300, 2))
    obs_values = rng.standard_normal(300)
    grid_locations = rng.uniform(0.0, 1e5, (50, 2))
    arguments = (obs_values, obs_locations, grid_locations, 3e4, 0.01, 1e-4, 30)
    mean, variance = mapping.local_optimal_interpolation(*arguments)
    code_mean, code_variance = mapping_geostack.local_optimal_interpolation(*arguments)
    np.testing.assert_allclose(code_mean, mean, atol=1e-9)
    np.testing.assert_allclose(code_variance, variance, atol=1e-12)


def test_every_variant_behaves_as_expected_with_geostack():
    knowledge_base = entries.load(ROOT)
    scenario = knowledge_base["gulf_stream_like_field_v1"]
    outcomes = mapping.run_scenario(
        knowledge_base, scenario, mapping_geostack.local_optimal_interpolation
    )
    for outcome in outcomes:
        assert outcome.as_expected, outcome.variant
