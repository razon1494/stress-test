"""Tests for the paired editing statistics."""

import numpy as np
import pytest

from stress_test.stats.editing import (
    bootstrap_thresholds,
    flag_rate,
    paired_editing_effect,
    threshold_at,
    writer_sign_flip_p,
)


def test_threshold_flags_at_most_alpha_of_calibration_scores():
    scores = np.random.default_rng(0).normal(size=997)
    for alpha in (0.005, 0.01, 0.05):
        assert (scores > threshold_at(scores, alpha)).mean() <= alpha


def test_bootstrap_thresholds_match_plain_quantile_when_each_writer_has_one_text():
    scores = np.random.default_rng(0).normal(size=400)
    draws = bootstrap_thresholds(scores, np.arange(400), 0.05, n_boot=400)
    assert abs(np.median(draws) - threshold_at(scores, 0.05)) < 0.1
    assert set(draws) <= set(scores)


def test_null_effect_has_interval_covering_zero_and_large_p():
    rng = np.random.default_rng(1)
    before, after = rng.normal(size=600), rng.normal(size=600)
    writers = np.repeat(np.arange(300), 2)
    calib = rng.normal(size=1000)
    draws = bootstrap_thresholds(calib, np.arange(1000), 0.05, n_boot=500)
    out = paired_editing_effect(before, after, writers, threshold_at(calib, 0.05), draws)
    assert out["diff_ci"][0] < 0 < out["diff_ci"][1]
    assert out["p"] > 0.05


def test_real_shift_is_detected_and_counts_add_up():
    rng = np.random.default_rng(2)
    before = rng.normal(size=600)
    writers = np.repeat(np.arange(300), 2)
    calib = rng.normal(size=1000)
    draws = bootstrap_thresholds(calib, np.arange(1000), 0.05, n_boot=500)
    out = paired_editing_effect(before, before + 1, writers, threshold_at(calib, 0.05), draws)
    assert out["diff_ci"][0] > 0 and out["p"] < 0.001
    assert out["cleared"] == 0
    assert out["newly_flagged"] / out["n"] == pytest.approx(out["diff"])


def test_sign_flip_treats_a_writer_as_one_unit():
    change = np.ones(10)
    assert writer_sign_flip_p(change, np.zeros(10), n_perm=5000) == pytest.approx(1.0)
    assert writer_sign_flip_p(change, np.arange(10), n_perm=20000) < 0.01
    assert writer_sign_flip_p(np.zeros(10), np.arange(10)) == 1.0


def test_calibration_uncertainty_widens_the_interval():
    rng = np.random.default_rng(3)
    scores, writers = rng.normal(size=2000), np.arange(2000)
    calib = rng.normal(size=100)
    t = threshold_at(calib, 0.05)
    fixed = flag_rate(scores, writers, t, np.full(500, t))["ci"]
    full = flag_rate(scores, writers, t, bootstrap_thresholds(calib, np.arange(100), 0.05, 500))["ci"]
    assert full[1] - full[0] > fixed[1] - fixed[0]


def test_mismatched_essays_are_rejected():
    with pytest.raises(ValueError):
        paired_editing_effect([1.0], [1.0, 2.0], [0], 0.0, np.zeros(2))
