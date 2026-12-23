"""Stage 16: score every calibration and test text with every detector.

One CSV per detector (doc_id, label, condition, score) in results/cache/essays.
No thresholds are chosen here; stage 17 sets them from the calibration rows.

Usage: python scripts/16_score_essays.py [--only perplexity ...]
"""

import argparse
import time
from pathlib import Path

import numpy as np
import pandas as pd

from stress_test.data import load_manifest
from stress_test.data.sources import load_jsonl
from stress_test.detectors import StylometricDetector, TfidfLogReg

CONDITIONS = ("grammar_correct", "pro_edit", "annotator_edit", "gpt4_polish")
FINETUNE_SEEDS = (0, 1, 2)


def build_detectors(models_dir: Path) -> list:
    from stress_test.detectors.transformer import DesklibDetector, TransformerDetector
    from stress_test.detectors.zero_shot import BinocularsLite, FastDetectGPT, PerplexityDetector

    detectors = [
        TfidfLogReg(), StylometricDetector(), PerplexityDetector(), FastDetectGPT(),
        BinocularsLite(), TransformerDetector(), DesklibDetector(),
        # base/instruct pair, the arrangement the Binoculars paper uses
        BinocularsLite(observer="Qwen/Qwen2.5-0.5B-Instruct", performer="Qwen/Qwen2.5-0.5B",
                       name="binoculars_qwen"),
    ]
    for seed in FINETUNE_SEEDS:
        path = models_dir / f"deberta_essay_study_s{seed}"
        if path.exists():
            detectors.append(TransformerDetector(
                model_name=str(path), machine_label="machine", name=f"deberta_hc3_s{seed}"))
    return detectors


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="data/processed/essay_study")
    parser.add_argument("--out", default="results/cache/essays")
    parser.add_argument("--models", default="models")
    parser.add_argument("--only", nargs="*", default=None)
    args = parser.parse_args()

    data, out = Path(args.data), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    split = load_manifest(data / "split_manifest.json")
    clean = list(load_jsonl(data / "clean.jsonl"))
    train = [r for r in clean if split[r.doc_id] == "train"]
    rows = [("clean", r) for r in clean if split[r.doc_id] in ("calib", "test")]
    for name in CONDITIONS:
        rows += [(name, r) for r in load_jsonl(data / "conditions" / f"{name}.jsonl")]

    # identical texts (e.g. essays the tool left unchanged) are scored once
    # longest first, so later texts reuse the GPU memory already set aside
    texts = sorted({r.text for _, r in rows}, key=len, reverse=True)
    index = {t: i for i, t in enumerate(texts)}
    print(f"{len(rows)} rows, {len(texts)} distinct texts", flush=True)

    for detector in build_detectors(Path(args.models)):
        if args.only and detector.name not in args.only:
            continue
        start = time.time()
        detector.fit([r.text for r in train], np.array([r.label for r in train]))
        scores = detector.score(texts)
        pd.DataFrame({
            "doc_id": [r.doc_id for _, r in rows], "label": [r.label for _, r in rows],
            "condition": [c for c, _ in rows], "score": [scores[index[r.text]] for _, r in rows],
        }).to_csv(out / f"{detector.name}.csv", index=False)
        print(f"{detector.name}: {time.time() - start:.0f}s", flush=True)


if __name__ == "__main__":
    main()
