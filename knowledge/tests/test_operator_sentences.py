"""The sentences taken from the operators course, which follows one methane plume
from the rock to the annual total: each binds the methods a chapter sets against
each other."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, selection, validate


ROOT = Path(__file__).resolve().parent.parent / "kb"
# Each sentence, and the plan selection chooses for it.
PLANS = {
    "whiten_matched_filter_target": ("cholesky_solve",),
    "background_covariance_from_few_pixels": ("shrinkage_covariance",),
    "column_from_a_profile": ("trapezoid_integration",),
    "blur_a_simulated_scene": ("convolution",),
    "radiance_at_instrument_resolution": ("fft_convolution",),
    "conservative_plume_tendency": ("flux_divergence",),
    "advance_a_plume_by_splitting": ("operator_splitting_step",),
    "coarsen_a_plume_to_a_model_grid": ("pyramid_downsample",),
    "plume_from_unit_sources": ("green_function_superposition",),
    "recover_rates_from_pixels": ("tikhonov_regularisation",),
    "footprints_for_a_week_at_a_tower": ("backward_footprint",),
    "footprints_for_a_year_at_four_towers": ("footprint_emulator",),
    "patterns_of_simulated_plumes": ("principal_components",),
    "streamfunction_from_vorticity": ("conjugate_gradient",),
    "oscillating_sst_modes": ("dynamic_mode_decomposition",),
    "swir_on_the_visible_grid": ("reproject_resample",),
}


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def _verdicts(knowledge_base, sentence, clause) -> dict[str, str]:
    judged = selection.select_clause(knowledge_base, sentence, knowledge_base[clause])
    return {verdict.strategy: verdict.verdict for verdict in judged}


def _best(knowledge_base, sentence) -> tuple[str, ...]:
    _, plans = selection.select_sentence(knowledge_base, sentence)
    return plans[0].strategies


@pytest.mark.parametrize("name", sorted(PLANS))
def test_each_sentence_joins_and_selects_its_plan(knowledge_base, name):
    sentence = knowledge_base[name]
    for parse in sentence["parses"]:
        assert validate.check_parse(knowledge_base, sentence, parse) == []
    _, plans = selection.select_sentence(knowledge_base, sentence)
    assert plans[0].feasible
    assert plans[0].strategies == PLANS[name]


def test_the_seeds_these_sentences_bind_left_the_seeds(knowledge_base):
    bound = (
        "cholesky_solve",
        "conjugate_gradient",
        "trapezoid_integration",
        "gauss_quadrature",
        "fast_fourier_transform",
        "convolution",
        "flux_divergence",
        "operator_splitting_step",
        "pyramid_downsample",
        "reproject_resample",
        "green_function_superposition",
        "principal_components",
        "tikhonov_regularisation",
        "truncated_svd_solve",
    )
    assert [name for name in bound if knowledge_base[name].get("status")] == []
    # each keeps the course that teaches it
    assert all(knowledge_base[name].get("courses") for name in bound)


def test_a_small_dense_system_is_factored_and_a_large_one_iterated(knowledge_base):
    small = _verdicts(
        knowledge_base,
        knowledge_base["whiten_matched_filter_target"],
        "whiten_target_against_background",
    )
    large = _verdicts(
        knowledge_base,
        knowledge_base["streamfunction_from_vorticity"],
        "invert_laplacian_for_streamfunction",
    )
    # 85 bands: n³ / 3 against 2 K n² for a dense matrix, both admitted
    assert small["cholesky_solve"] == small["conjugate_gradient"] == "admitted"
    # a million cells: the factor alone is n² numbers
    assert large["cholesky_solve"] == "infeasible"
    assert large["conjugate_gradient"] == "admitted"


def test_gauss_points_need_an_integrand_that_can_be_asked_anywhere(knowledge_base):
    sentence = knowledge_base["column_from_a_profile"]
    found = _verdicts(knowledge_base, sentence, "integrate_profile_to_column")
    assert found["gauss_quadrature"] == "wrong_answer"
    changed = copy.deepcopy(sentence)
    changed["declares"]["evaluable_anywhere"] = True
    # 50 nodes of one evaluation each against 3 n for the trapezoids
    assert _best(knowledge_base, changed) == ("gauss_quadrature",)


def test_the_width_of_the_kernel_decides_between_direct_and_fourier(knowledge_base):
    narrow = _verdicts(
        knowledge_base,
        knowledge_base["blur_a_simulated_scene"],
        "blur_by_point_spread",
    )
    wide = _verdicts(
        knowledge_base,
        knowledge_base["radiance_at_instrument_resolution"],
        "convolve_with_line_shape",
    )
    # both admitted in both: 2 P w against 60 P, with w = 9 taps and then 1001
    assert narrow["convolution"] == narrow["fft_convolution"] == "admitted"
    assert wide["convolution"] == wide["fft_convolution"] == "admitted"


def test_a_tighter_tolerance_needs_the_symmetric_splitting(knowledge_base):
    sentence = knowledge_base["advance_a_plume_by_splitting"]
    _, plans = selection.select_sentence(knowledge_base, sentence)
    by_strategy = {plan.strategies: plan for plan in plans}
    # error h = 0.05 against h² = 0.0025, for a tolerance of 0.01
    assert not by_strategy[("lie_trotter_step",)].feasible
    assert by_strategy[("operator_splitting_step",)].accuracy == pytest.approx(0.0025)
    changed = copy.deepcopy(sentence)
    changed["budgets"]["relative_tolerance"] = 0.1
    # two sub-steps a step instead of three
    assert _best(knowledge_base, changed) == ("lie_trotter_step",)


def test_footprints_by_rows_when_observations_are_few(knowledge_base):
    week = _verdicts(
        knowledge_base,
        knowledge_base["footprints_for_a_week_at_a_tower"],
        "compute_tower_footprints",
    )
    # 10 000 forward runs against 168 backward ones, of 10¹⁰ flops each
    assert week["perturbation_jacobian"] == "infeasible"
    assert week["backward_footprint"] == "admitted"
    assert week["footprint_emulator"] == "wrong_answer"


def test_a_year_of_footprints_needs_the_emulator(knowledge_base):
    sentence = knowledge_base["footprints_for_a_year_at_four_towers"]
    year = _verdicts(knowledge_base, sentence, "compute_tower_footprints")
    assert year["backward_footprint"] == "infeasible"
    assert year["perturbation_jacobian"] == "infeasible"
    _, plans = selection.select_sentence(knowledge_base, sentence)
    assert plans[0].accuracy == pytest.approx(0.05)
    untrained = copy.deepcopy(sentence)
    untrained["declares"]["trained_model_available"] = False
    _, plans = selection.select_sentence(knowledge_base, untrained)
    assert plans == []


def test_superposing_unit_plumes_needs_a_linear_response(knowledge_base):
    sentence = copy.deepcopy(knowledge_base["plume_from_unit_sources"])
    sentence["declares"]["linear_regime"] = False
    found = _verdicts(knowledge_base, sentence, "superpose_unit_plumes")
    assert found["green_function_superposition"] == "wrong_answer"


def test_few_pixels_per_band_need_shrinkage(knowledge_base):
    sentence = knowledge_base["background_covariance_from_few_pixels"]
    found = _verdicts(knowledge_base, sentence, "estimate_background_covariance")
    assert found["sample_mean_covariance"] == "wrong_answer"
    changed = copy.deepcopy(sentence)
    changed["declares"]["samples_per_feature"] = 12
    # with enough pixels the plain covariance does, at half the cost
    assert _best(knowledge_base, changed) == ("sample_mean_covariance",)


def test_restriction_keeps_the_mass_and_interpolation_does_not(knowledge_base):
    sentence = knowledge_base["coarsen_a_plume_to_a_model_grid"]
    found = _verdicts(knowledge_base, sentence, "coarsen_to_model_grid")
    assert found["pyramid_downsample"] == "admitted"
    assert found["reproject_resample"] == "wrong_answer"
    # onto a finer grid a value per cell is asked for, and a block mean cannot give it
    sentence = knowledge_base["swir_on_the_visible_grid"]
    found = _verdicts(knowledge_base, sentence, "put_swir_on_the_visible_grid")
    assert found["reproject_resample"] == "admitted"
    assert found["pyramid_downsample"] == "wrong_answer"


def test_modes_of_most_variance_and_modes_of_one_frequency(knowledge_base):
    plumes = _verdicts(
        knowledge_base,
        knowledge_base["patterns_of_simulated_plumes"],
        "find_plume_patterns",
    )
    sst = _verdicts(
        knowledge_base,
        knowledge_base["oscillating_sst_modes"],
        "find_oscillating_sst_modes",
    )
    assert plumes["dynamic_mode_decomposition"] == "wrong_answer"
    assert sst["principal_components"] == "wrong_answer"


def test_both_regularisations_are_admitted_and_the_penalty_is_cheaper(knowledge_base):
    sentence = knowledge_base["recover_rates_from_pixels"]
    found = _verdicts(knowledge_base, sentence, "recover_source_rates")
    # m n² + n³ / 3 against the full decomposition, 10 m n²
    assert found["tikhonov_regularisation"] == "admitted"
    assert found["truncated_svd_solve"] == "admitted"
    assert found["cholesky_solve"] == "wrong_answer"


def test_the_footprint_clause_serves_both_tower_sentences(knowledge_base):
    clause = "compute_tower_footprints"
    users = [
        sentence["id"]
        for sentence in entries.by_part(knowledge_base, "sentence")
        if clause in [name for name, _ in validate.flatten(sentence["parses"][0])]
    ]
    assert sorted(users) == [
        "footprints_for_a_week_at_a_tower",
        "footprints_for_a_year_at_four_towers",
    ]
