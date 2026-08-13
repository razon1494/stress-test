import numpy as np

from stress_test.data import Record, build_manifest, make_doc_id
from stress_test.hardness import (
    HardnessScorer,
    committee_margin,
    fit_weights,
    grouped_zscore,
    mtld,
)


def _records():
    out = []
    for i in range(300):
        doc_id = make_doc_id(f"source text {i}", "test")
        domain = ["news", "essay", "wiki"][i % 3]
        generator = ["gpt4", "llama", "human"][i % 3]
        out.append(Record(f"human {i}", 0, doc_id, domain, "human", "test"))
        out.append(Record(f"machine {i}", 1, doc_id, domain, generator, "test"))
    return out


def test_paired_records_never_straddle_splits():
    records = _records()
    manifest = build_manifest(records)
    for record in records:
        assert record.doc_id in manifest  # every doc assigned exactly one split


def test_manifest_is_deterministic():
    records = _records()
    assert build_manifest(records) == build_manifest(records)


def test_ood_holdouts_go_to_dedicated_slices():
    records = _records()
    manifest = build_manifest(records, holdout_generators=("llama",), holdout_domains=("wiki",))
    llama_docs = {r.doc_id for r in records if r.generator == "llama"}
    assert all(
        manifest[d] in ("test_ood_generator", "calib_ood_generator") for d in llama_docs
    )


def test_split_proportions_roughly_correct():
    manifest = build_manifest(_records())
    values = list(manifest.values())
    train_frac = values.count("train") / len(values)
    assert 0.6 < train_frac < 0.8


def test_calib_and_test_are_disjoint_and_both_populated():
    """The core held-out-calibration property: no doc_id used for both."""
    manifest = build_manifest(_records())
    calib_docs = {d for d, s in manifest.items() if s.startswith("calib")}
    test_docs = {d for d, s in manifest.items() if s.startswith("test")}
    assert calib_docs.isdisjoint(test_docs)
    assert len(calib_docs) > 0 and len(test_docs) > 0


def test_ood_calib_and_test_are_disjoint():
    records = _records()
    manifest = build_manifest(records, holdout_generators=("llama",), holdout_domains=("wiki",))
    llama_docs = {r.doc_id for r in records if r.generator == "llama"}
    calib = {d for d in llama_docs if manifest[d] == "calib_ood_generator"}
    test = {d for d in llama_docs if manifest[d] == "test_ood_generator"}
    assert calib.isdisjoint(test)
    assert calib | test == llama_docs  # every llama doc lands in exactly one


def test_calib_carve_out_does_not_move_train_val_docs():
    """Changing calib_of_test must not perturb which docs are train/val —
    only the old 'test' bucket is subdivided (see splits.py rule 5)."""
    records = _records()
    baseline = build_manifest(records, calib_of_test=0.35)
    narrower = build_manifest(records, calib_of_test=0.1)
    for doc_id in {r.doc_id for r in records}:
        base_split, other_split = baseline[doc_id], narrower[doc_id]
        if base_split in ("train", "val"):
            assert other_split == base_split


def test_calib_of_test_fraction_is_roughly_honored():
    manifest = build_manifest(_records(), calib_of_test=0.4)
    test_pool = [s for s in manifest.values() if s in ("calib", "test")]
    calib_frac = test_pool.count("calib") / len(test_pool)
    assert 0.25 < calib_frac < 0.55


def test_subsample_keeps_pairs_and_is_deterministic():
    from stress_test.data import subsample_doc_pairs

    records = _records()
    sample = subsample_doc_pairs(records, limit=50)
    assert len(sample) == 100  # 50 docs x (human + machine)
    doc_ids = [r.doc_id for r in sample]
    assert all(doc_ids.count(d) == 2 for d in set(doc_ids))
    assert [r.doc_id for r in subsample_doc_pairs(records, 50)] == doc_ids


def test_grouped_zscore_centers_within_group():
    values = np.array([1.0, 2.0, 3.0, 10.0, 20.0, 30.0])
    groups = np.array(["a", "a", "a", "b", "b", "b"])
    z = grouped_zscore(values, groups)
    assert abs(z[:3].mean()) < 1e-9 and abs(z[3:].mean()) < 1e-9


def test_committee_margin_peaks_at_uncertainty():
    margins = committee_margin(np.array([0.0, 0.5, 1.0]))
    assert margins[1] == 1.0 and margins[0] == 0.0 and margins[2] == 0.0


def test_mtld_repetitive_text_scores_lower():
    diverse = "the quick brown fox jumps over a lazy dog near riverbanks daily".split() * 3
    repetitive = ["word"] * 36
    assert mtld(diverse) > mtld(repetitive)


def test_hardness_scorer_uniform_weights_average_signals():
    signals = {name: np.array([0.0, 1.0]) for name in HardnessScorer().weights}
    scores = HardnessScorer().score(signals)
    assert scores[0] == 0.0 and abs(scores[1] - 1.0) < 1e-9


def test_fit_weights_finds_predictive_signal():
    rng = np.random.default_rng(0)
    n = 500
    predictive = rng.random(n)
    committee_error = (predictive > 0.5).astype(int)
    signals = {name: rng.random(n) for name in HardnessScorer().weights}
    signals["committee_margin"] = predictive
    weights = fit_weights(signals, committee_error)
    assert weights["committee_margin"] == max(weights.values())
    assert abs(sum(weights.values()) - 1.0) < 1e-9


def test_fit_weights_falls_back_to_uniform_on_single_class():
    n = 50
    signals = {name: np.random.default_rng(0).random(n) for name in HardnessScorer().weights}
    weights = fit_weights(signals, committee_error=np.zeros(n, dtype=int))
    assert weights == HardnessScorer().weights
