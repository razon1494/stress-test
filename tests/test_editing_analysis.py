"""Tests for the stage 17 analysis script, on synthetic scores."""

import importlib.util
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"


def _load(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


analysis = _load("17_editing_analysis")


def _study(shift: float):
    """300 calibration and 200 test essays; editing adds ``shift`` to a score."""
    rng = np.random.default_rng(0)
    split = ["calib"] * 300 + ["test"] * 200
    ids = [f"d{i}" for i in range(500)]
    meta = pd.DataFrame({"doc_id": ids, "label": 0, "split": split, "group": "icnale_learner",
                         "writer": [f"w{i // 2}" for i in range(500)]})
    base = rng.normal(size=500)
    rows = pd.DataFrame({"doc_id": ids * 2, "label": 0,
                         "condition": ["clean"] * 500 + ["grammar_correct"] * 500,
                         "score": np.r_[base, base + shift]})
    texts = {("grammar_correct", d, 0): "text" for d in ids}
    return meta, rows, texts


def test_planted_editing_effect_is_recovered(tmp_path):
    meta, rows, texts = _study(shift=1.0)
    rows.to_csv(tmp_path / "s.csv", index=False)
    scores = analysis.Scores(tmp_path / "s.csv", meta, analysis.expected_scores(meta, texts))
    effect = scores.effect("icnale_learner", "grammar_correct", "icnale_learner")
    assert effect["n"] == 200 and effect["writers"] == 100
    assert effect["diff_ci"][0] > 0 and effect["cleared"] == 0


def test_native_types_are_reported_separately(tmp_path):
    ids = [f"c{i}" for i in range(200)] + ["s0", "s1", "t0", "t1"]
    kinds = [None] * 200 + ["student", "student", "teacher", "teacher"]
    meta = pd.DataFrame({"doc_id": ids, "label": 0, "split": ["calib"] * 200 + ["test"] * 4,
                         "group": ["icnale_learner"] * 200 + ["icnale_native"] * 4,
                         "writer": ids, "native_type": kinds})
    clean = np.r_[np.arange(200.0), 500, 0, 0, 0]
    rows = pd.DataFrame({"doc_id": ids * 2, "label": 0, "score": np.r_[clean, clean + 1000],
                         "condition": ["clean"] * 204 + ["grammar_correct"] * 204})
    rows.to_csv(tmp_path / "s.csv", index=False)
    texts = {("grammar_correct", d, 0): "text" for d in ids}
    scores = analysis.Scores(tmp_path / "s.csv", meta, analysis.expected_scores(meta, texts))
    out = analysis.native_types(scores)
    assert out["clean"]["student"]["rate"] == 0.5 and out["clean"]["teacher"]["rate"] == 0
    assert out["grammar_correct"]["teacher"]["flagged"] == 2


def test_incomplete_scores_are_rejected_instead_of_shrinking_the_sample(tmp_path):
    meta, rows, texts = _study(shift=0.0)
    rows.iloc[:-1].to_csv(tmp_path / "s.csv", index=False)
    with pytest.raises(ValueError, match="missing"):
        analysis.Scores(tmp_path / "s.csv", meta, analysis.expected_scores(meta, texts))


def test_unfinished_grammar_run_is_rejected():
    meta, _, texts = _study(shift=0.0)
    texts.pop(("grammar_correct", "d0", 0))
    with pytest.raises(ValueError, match="rerun stage 15"):
        analysis.expected_scores(meta, texts)


def test_share_changed_counts_words():
    assert analysis.share_changed("a b c d", "a b c d") == 0
    assert analysis.share_changed("a b c d", "a b c x") == pytest.approx(0.25)
