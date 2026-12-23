"""Stage 17: does editing get honest writers falsely accused?

Reads the per-text scores from stage 16 and writes results/editing.json and
results/EDITING.md. Every number in the paper comes from editing.json.

Thresholds are set on UNEDITED human essays from writers who are not in the
test set, in the same corpus ("own"), or on general web answers ("general").
LOCNESS is too small to calibrate on and uses the W&I threshold. Corpora are
never pooled.

Usage: python scripts/17_editing_analysis.py
"""

import argparse
import difflib
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats as sps
from sklearn.metrics import roc_auc_score

from stress_test.data import load_manifest
from stress_test.data.sources import load_jsonl
from stress_test.stats import holm_bonferroni
from stress_test.stats.editing import (
    bootstrap_thresholds,
    flag_rate,
    paired_editing_effect,
    threshold_at,
)

ALPHA = 0.01
ALPHAS = (0.005, 0.01, 0.02, 0.05)
DETECTORS = {
    "tfidf_logreg": "TF-IDF + LR", "stylometric_gbm": "Stylometric GBM",
    "perplexity": "GPT-2 perplexity", "fast_detect_gpt": "Fast-DetectGPT",
    "binoculars_lite": "Binoculars (GPT-2 pair)", "binoculars_qwen": "Binoculars (Qwen2.5 pair)",
    "roberta_openai": "RoBERTa (OpenAI)", "deberta_hc3_s0": "DeBERTa (HC3)",
    "desklib": "Desklib v1.01",
}
EXTRA_SEEDS = ("deberta_hc3_s1", "deberta_hc3_s2")
# test group -> calibration group drawn from the same corpus
OWN_CALIBRATION = {"icnale_learner": "icnale_learner", "icnale_native": "icnale_learner",
                   "wi_learner": "wi_learner", "locness": "wi_learner"}
PRIMARY = (("icnale_learner", "pro_edit"), ("icnale_learner", "grammar_correct"),
           ("wi_learner", "annotator_edit"), ("wi_learner", "grammar_correct"))
SECONDARY = (("icnale_native", "grammar_correct"), ("locness", "grammar_correct"),
             ("locness", "annotator_edit"))
GENERAL_ONLY = (("toefl", "grammar_correct"), ("toefl", "gpt4_polish"),
                ("student_essay", "grammar_correct"))
GROUP_PAIRS = (("icnale_native", "icnale_learner", "own"), ("locness", "wi_learner", "own"),
               ("student_essay", "toefl", "general"))


class Scores:
    """One detector's scores joined to the corpus metadata."""

    def __init__(self, path: Path, meta: pd.DataFrame, expected: set[tuple[str, str]]):
        frame = pd.read_csv(path)
        scored = set(zip(frame.condition, frame.doc_id))
        if scored != expected:
            raise ValueError(f"{path}: {len(expected - scored)} expected scores are missing and "
                             f"{len(scored - expected)} are unexpected; rerun stage 16")
        self.frame = frame.merge(meta, on=["doc_id", "label"], how="inner", validate="many_to_one")
        if len(self.frame) != len(frame):
            raise ValueError(f"{path}: {len(frame) - len(self.frame)} rows have no metadata")
        self._thresholds: dict = {}

    def rows(self, group: str, split: str, condition: str = "clean") -> pd.DataFrame:
        f = self.frame
        return f[(f.group == group) & (f.split == split) & (f.condition == condition)]

    def threshold(self, calib_group: str, alpha: float = ALPHA,
                  condition: str = "clean") -> tuple[float, np.ndarray]:
        key = (calib_group, alpha, condition)
        if key not in self._thresholds:
            rows = self.rows(calib_group, "calib", condition)
            self._thresholds[key] = (
                threshold_at(rows.score, alpha), bootstrap_thresholds(rows.score, rows.writer, alpha))
        return self._thresholds[key]

    def paired(self, group: str, condition: str, baseline: str = "clean") -> pd.DataFrame:
        before = self.rows(group, "test", baseline)[["doc_id", "writer", "score"]]
        after = self.rows(group, "test", condition)[["doc_id", "score"]]
        return before.merge(after, on="doc_id", suffixes=("_before", "_after"), validate="1:1")

    def effect(self, group: str, condition: str, calib: str, alpha: float = ALPHA,
               calib_condition: str = "clean") -> dict:
        pair = self.paired(group, condition)
        return paired_editing_effect(pair.score_before, pair.score_after, pair.writer,
                                     *self.threshold(calib, alpha, calib_condition))

    def rate(self, group: str, calib: str, condition: str = "clean",
             calib_condition: str = "clean") -> dict:
        rows = self.rows(group, "test", condition)
        return flag_rate(rows.score, rows.writer, *self.threshold(calib, ALPHA, calib_condition))


def load_meta(data: Path) -> tuple[pd.DataFrame, dict]:
    split = load_manifest(data / "split_manifest.json")
    rows, texts = [], {}
    for r in load_jsonl(data / "clean.jsonl"):
        group = "hc3" if r.source_dataset == "hc3" else r.domain
        rows.append({"doc_id": r.doc_id, "label": r.label, "split": split[r.doc_id], "group": group,
                     "writer": r.meta.get("writer_id", r.doc_id), "cefr": r.meta.get("cefr"),
                     "region": r.meta.get("region"), "native_type": r.meta.get("native_type"),
                     "generator": r.generator})
        texts[("clean", r.doc_id, r.label)] = r.text
    for path in sorted((data / "conditions").glob("*.jsonl")):
        for r in load_jsonl(path):
            texts[(path.stem, r.doc_id, r.label)] = r.text
    return pd.DataFrame(rows), texts


def expected_scores(meta: pd.DataFrame, texts: dict) -> set[tuple[str, str]]:
    """Every (condition, essay) a complete run contains. Raises if the grammar
    tool has not covered every calibration and test essay."""
    used = meta[meta.split.isin(["calib", "test"])]
    essays = set(used[used.group != "hc3"].doc_id)
    corrected = {doc for condition, doc, _ in texts if condition == "grammar_correct"}
    if corrected != essays:
        raise ValueError(f"{len(essays ^ corrected)} essays differ between the corpus and "
                         "grammar_correct.jsonl; rerun stage 15")
    edited = {(condition, doc) for condition, doc, _ in texts if condition != "clean"}
    return edited | {("clean", doc) for doc in used.doc_id}


def share_changed(before: str, after: str) -> float:
    """Share of words that differ between two versions of an essay."""
    return 1 - difflib.SequenceMatcher(None, before.split(), after.split(), autojunk=False).ratio()


def edit_sizes(meta: pd.DataFrame, texts: dict) -> dict[tuple[str, str], float]:
    human_test = set(meta[(meta.label == 0) & (meta.split == "test")].doc_id)
    return {(condition, doc): share_changed(texts[("clean", doc, 0)], text)
            for (condition, doc, label), text in texts.items()
            if condition != "clean" and label == 0 and doc in human_test}


def dose_response(scores: Scores, group: str, condition: str, sizes: dict) -> dict:
    """Does a larger edit move the score further toward "machine"?"""
    pair = scores.paired(group, condition)
    shift = pair.score_after - pair.score_before
    size = np.array([sizes[(condition, d)] for d in pair.doc_id])
    # one value per writer, so the p-value does not count a writer twice
    by_writer = pd.DataFrame({"w": pair.writer, "shift": shift, "size": size}).groupby("w").mean()
    rho, p = sps.spearmanr(by_writer["size"], by_writer["shift"])
    spread = scores.rows(OWN_CALIBRATION[group], "calib").score.std()
    return {"rho": float(rho), "p": float(p), "mean_shift_sd": float(shift.mean() / spread),
            "share_moved_toward_machine": float((shift > 0).mean())}


def professional_vs_tool(scores: Scores) -> dict:
    """The same ICNALE essays, corrected by the tool ("before") or edited by a
    professional ("after")."""
    pair = scores.paired("icnale_learner", "pro_edit", baseline="grammar_correct")
    return paired_editing_effect(pair.score_before, pair.score_after, pair.writer,
                                 *scores.threshold("icnale_learner"))


def group_gap(scores: Scores, native: str, learner: str, calib_kind: str) -> dict:
    out = {}
    for condition in ("clean", "grammar_correct"):
        calib = OWN_CALIBRATION[learner] if calib_kind == "own" else "hc3"
        out[condition] = {"native": scores.rate(native, calib, condition),
                          "learner": scores.rate(learner, calib, condition)}
    return out


def native_types(scores: Scores) -> dict:
    """ICNALE's native writers are students, teachers and other adults. Only the
    students are comparable to the learners, who are all students."""
    return {condition: {kind: flag_rate(rows.score, rows.writer, *scores.threshold("icnale_learner"))
                        for kind, rows in
                        scores.rows("icnale_native", "test", condition).groupby("native_type")}
            for condition in ("clean", "grammar_correct")}


def detection(scores: Scores) -> dict:
    """Machine essays on the ICNALE prompts, and what AUROC says about editing."""
    machine = scores.rows("icnale_machine", "test").score
    machine_fixed = scores.rows("icnale_machine", "test", "grammar_correct").score
    out = {"tpr": scores.rate("icnale_machine", "icnale_learner"),
           "tpr_grammar": scores.rate("icnale_machine", "icnale_learner", "grammar_correct"),
           "n_machine_grammar": int(machine_fixed.size), "auroc": {}}
    for condition in ("clean", "grammar_correct", "pro_edit"):
        human = scores.rows("icnale_learner", "test", condition).score
        labels = np.r_[np.zeros(len(human)), np.ones(len(machine))]
        out["auroc"][condition] = float(roc_auc_score(labels, np.r_[human, machine]))
    rows = scores.rows("icnale_machine", "test")
    t = scores.threshold("icnale_learner")[0]
    out["tpr_by_generator"] = {g: float((s > t).mean()) for g, s in rows.groupby("generator").score}
    return out


def remedy(scores: Scores) -> dict:
    """Threshold set on grammar-corrected instead of unedited calibration essays."""
    kwargs = {"calib": "icnale_learner", "calib_condition": "grammar_correct"}
    return {
        "icnale_pro_edit": scores.rate("icnale_learner", condition="pro_edit", **kwargs),
        "icnale_grammar": scores.rate("icnale_learner", condition="grammar_correct", **kwargs),
        "icnale_clean": scores.rate("icnale_learner", **kwargs),
        "tpr": scores.rate("icnale_machine", **kwargs),
        "wi_grammar": scores.rate("wi_learner", "wi_learner", "grammar_correct", "grammar_correct"),
    }


def analyse_detector(scores: Scores, sizes: dict) -> dict:
    out: dict = {"own": {}, "general": {}, "alpha": {}, "dose": {}, "groups": {}, "slices": {}}
    for group, condition in PRIMARY + SECONDARY:
        key = f"{group}|{condition}"
        out["own"][key] = scores.effect(group, condition, OWN_CALIBRATION[group])
        out["general"][key] = scores.effect(group, condition, "hc3")
    for group, condition in GENERAL_ONLY:
        out["general"][f"{group}|{condition}"] = scores.effect(group, condition, "hc3")
    for group, condition in PRIMARY:
        key = f"{group}|{condition}"
        out["alpha"][key] = {
            str(a): {k: v for k, v in scores.effect(group, condition, OWN_CALIBRATION[group], a).items()
                     if k in ("before", "after", "diff", "diff_ci")}
            for a in ALPHAS}
        out["dose"][key] = dose_response(scores, group, condition, sizes)
    for native, learner, kind in GROUP_PAIRS:
        out["groups"][f"{native}|{learner}"] = group_gap(scores, native, learner, kind)
    t = scores.threshold("icnale_learner")[0]
    for condition in ("clean", "grammar_correct", "pro_edit"):
        rows = scores.rows("icnale_learner", "test", condition)
        out["slices"][condition] = {
            by: {k: {"rate": float((s > t).mean()), "n": int(len(s))} for k, s in rows.groupby(by).score}
            for by in ("cefr", "region")}
    out["native_types"] = native_types(scores)
    out["pro_vs_tool"] = professional_vs_tool(scores)
    out["detection"] = detection(scores)
    out["remedy"] = remedy(scores)
    return out


def add_holm(results: dict, detectors: list[str]) -> int:
    """One correction over the whole primary family."""
    raw = {f"{d}|{g}|{c}": results[d]["own"][f"{g}|{c}"]["p"] for d in detectors for g, c in PRIMARY}
    for key, p in holm_bonferroni(raw).items():
        detector, cell = key.split("|", 1)
        results[detector]["own"][cell]["p_holm"] = p
    return len(raw)


def pct(x: float) -> str:
    return f"{100 * x:.1f}%"


def ci(x: list[float]) -> str:
    return f"[{100 * x[0]:.1f}, {100 * x[1]:.1f}]"


def markdown(results: dict, detectors: list[str], n_tests: int) -> str:
    lines = ["# Does editing get honest writers falsely accused?", "",
             "> Generated by `scripts/17_editing_analysis.py`. Each threshold flags 1% of unedited "
             "calibration essays by other writers from the same corpus (LOCNESS uses the W&I "
             "threshold, Liang et al. the HC3 one). Intervals are 95% bootstrap "
             "intervals over writers that also resample the calibration set. "
             f"p-values are writer-level sign-flip tests, Holm-corrected over {n_tests} tests.", ""]
    for group, condition in PRIMARY:
        first = results[detectors[0]]["own"][f"{group}|{condition}"]
        lines += [f"## {group}, {condition} ({first['n']} essays, {first['writers']} writers)", "",
                  "| Detector | Before | After | Change [95% CI], points | Newly flagged / cleared | Holm p |",
                  "|---|---|---|---|---|---|"]
        for d in detectors:
            e = results[d]["own"][f"{group}|{condition}"]
            lines.append(f"| {DETECTORS[d]} | {pct(e['before'])} | {pct(e['after'])} | "
                         f"{100 * e['diff']:+.1f} {ci(e['diff_ci'])} | {e['newly_flagged']} / {e['cleared']} | "
                         f"{e['p_holm']:.2g} |")
        lines.append("")
    lines += ["## Native and learner writers, by corpus (never pooled)", "",
              "| Detector | Corpus | Condition | Native | Learner |", "|---|---|---|---|---|"]
    for d in detectors:
        for pair, conditions in results[d]["groups"].items():
            for condition, g in conditions.items():
                n, m = g["native"], g["learner"]
                lines.append(f"| {DETECTORS[d]} | {pair.replace('|', ' vs ')} | {condition} | "
                             f"{n['flagged']}/{n['n']} ({pct(n['rate'])}) | {m['flagged']}/{m['n']} ({pct(m['rate'])}) |")
    lines += ["", "### ICNALE native writers by type", "",
              "| Detector | Condition | Students | Teachers | Other adults |", "|---|---|---|---|---|"]
    for d in detectors:
        for condition, kinds in results[d]["native_types"].items():
            cells = " | ".join(f"{k['flagged']}/{k['n']} ({pct(k['rate'])})"
                               for k in (kinds["student"], kinds["teacher"], kinds["other"]))
            lines.append(f"| {DETECTORS[d]} | {condition} | {cells} |")
    lines += ["", "## Detection of machine essays, and the remedy", "",
              "| Detector | TPR | AUROC, unedited humans | AUROC, pro-edited humans | "
              "Pro-edited FPR, usual threshold | Pro-edited FPR, edit-aware threshold | TPR, edit-aware |",
              "|---|---|---|---|---|---|---|"]
    for d in detectors:
        det, rem = results[d]["detection"], results[d]["remedy"]
        lines.append(f"| {DETECTORS[d]} | {pct(det['tpr']['rate'])} | {det['auroc']['clean']:.3f} | "
                     f"{det['auroc']['pro_edit']:.3f} | {pct(results[d]['own']['icnale_learner|pro_edit']['after'])} | "
                     f"{pct(rem['icnale_pro_edit']['rate'])} | {pct(rem['tpr']['rate'])} |")
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="data/processed/essay_study")
    parser.add_argument("--scores", default="results/cache/essays")
    parser.add_argument("--out", default="results")
    parser.add_argument("--allow-missing", action="store_true")
    args = parser.parse_args()

    meta, texts = load_meta(Path(args.data))
    sizes = edit_sizes(meta, texts)
    expected = expected_scores(meta, texts)
    names = (*DETECTORS, *EXTRA_SEEDS)
    available = [d for d in names if (Path(args.scores) / f"{d}.csv").exists()]
    if len(available) < len(names) and not args.allow_missing:
        raise SystemExit(f"no scores for {sorted(set(names) - set(available))}; run stage 16 "
                         "or pass --allow-missing for a partial look")
    results = {}
    for name in available:
        results[name] = analyse_detector(Scores(Path(args.scores) / f"{name}.csv", meta, expected), sizes)
        print(name, flush=True)
    main_detectors = [d for d in DETECTORS if d in results]
    n_tests = add_holm(results, main_detectors)

    group_of = dict(zip(meta.doc_id, meta.group))
    changed: dict[str, list[float]] = {}
    for (condition, doc), value in sizes.items():
        changed.setdefault(f"{group_of[doc]}|{condition}", []).append(value)
    counts = meta.groupby(["group", "label", "split"]).agg(
        texts=("doc_id", "size"), writers=("writer", "nunique")).reset_index()
    payload = {"alpha": ALPHA, "n_tests": n_tests, "names": DETECTORS, "counts": counts.to_dict("records"),
               "words_changed": {k: float(np.median(v)) for k, v in sorted(changed.items())},
               "detectors": results}
    out = Path(args.out)
    (out / "editing.json").write_text(json.dumps(payload, indent=1), encoding="utf-8")
    (out / "EDITING.md").write_text(markdown(results, main_detectors, n_tests), encoding="utf-8")
    print(f"wrote {out / 'editing.json'} and EDITING.md")


if __name__ == "__main__":
    main()
