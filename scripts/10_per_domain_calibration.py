"""Stage 10: per-domain calibration reanalysis (RAID-style), from cached scores.

The pooled 1%-FPR threshold is dominated by whichever human register fills the
calibration pool (Sec. 'Calibration-pool sensitivity' in the paper). Here each
detector gets one threshold PER DOMAIN, calibrated on that domain's HELD-OUT
calib-split human scores (results/cache/{detector}__calib.csv — disjoint from
every evaluation record; see stress_test/data/splits.py rule 5), falling back
to the pooled threshold when a domain has too few calibration docs. Every
cached TEST condition is then re-evaluated at each record's own domain
threshold. No model forwards — everything comes from results/cache/*.csv.

Usage: python scripts/10_per_domain_calibration.py
"""

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

from stress_test.data.sources import load_jsonl
from stress_test.metrics import robustness_score, worst_case_performance
from stress_test.transforms.compose import NAMED_PIPELINES


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cache", default="results/cache")
    parser.add_argument("--data", default="data/processed")
    parser.add_argument("--out", default="results")
    parser.add_argument("--target-fpr", type=float, default=0.01)
    parser.add_argument("--min-human-docs", type=int, default=30)
    args = parser.parse_args()

    cache = Path(args.cache)
    summary = json.loads((cache / "summary.json").read_text())
    records = list(load_jsonl(Path(args.data) / "clean.jsonl"))
    doc_domain = {r.doc_id: r.domain for r in records}

    conditions = sorted(
        {p.stem.split("__", 1)[1] for p in cache.glob("*__*.csv")} - {"calib"}
    )
    lines = ["# Per-Domain Calibration Analysis", "",
             "> **Held-out protocol.** Each domain's threshold is calibrated on the "
             "`calib` split and evaluated on the disjoint `test` split — no document "
             "is ever used for both (see `stress_test/data/splits.py`, rule 5). "
             "Domains with too few calibration documents fall back to the pooled "
             "threshold (also calib-derived); n_calib is reported per domain in "
             "`per_domain.json`.", "",
             f"*One threshold per (detector, domain), calibrated at {args.target_fpr:.0%} FPR "
             f"on that domain's held-out calibration split; domains with <{args.min_human_docs} "
             "calibration docs fall back to the pooled threshold.*",
             "", "## Headline (per-domain calibrated)", "",
             "| Detector | Clean TPR | Clean FPR | RS | WCP (worst pipeline) | FAR grammar | FAR human-edit |",
             "|---|---|---|---|---|---|---|"]
    payload = {}

    for detector in sorted(summary):
        calib_df = pd.read_csv(cache / f"{detector}__calib.csv").drop_duplicates(subset=["doc_id", "label"])
        calib_df["domain"] = calib_df["doc_id"].map(doc_domain)
        pooled_threshold = summary[detector]["threshold"]

        thresholds, n_calib = {}, {}
        for domain, group in calib_df[calib_df["label"] == 0].groupby("domain"):
            n_calib[domain] = int(len(group))
            if len(group) >= args.min_human_docs:
                thresholds[domain] = float(
                    np.quantile(group["score"], 1 - args.target_fpr, method="higher")
                )

        def evaluate(df: pd.DataFrame) -> dict:
            df = df.copy()
            df["domain"] = df["doc_id"].map(doc_domain)
            df["thr"] = df["domain"].map(thresholds).fillna(pooled_threshold)
            flagged = df["score"] > df["thr"]
            machine, human = df["label"] == 1, df["label"] == 0
            return {
                "tpr": float(flagged[machine].mean()) if machine.any() else float("nan"),
                "fpr": float(flagged[human].mean()) if human.any() else float("nan"),
                "n": int(len(df)),
            }

        results = {}
        for condition in conditions:
            path = cache / f"{detector}__{condition}.csv"
            if path.exists():
                results[condition] = evaluate(pd.read_csv(path).drop_duplicates(subset=["doc_id", "label"]))

        clean = results["clean"]
        transformed_tpr = {
            c: r["tpr"] for c, r in results.items()
            if c != "clean" and not np.isnan(r["tpr"])
        }
        rs = robustness_score(clean["tpr"], transformed_tpr)["rs"] if clean["tpr"] > 0 else float("nan")
        pipelines = {c: v for c, v in transformed_tpr.items() if c in NAMED_PIPELINES}
        wcp = worst_case_performance(pipelines or transformed_tpr)
        far_grammar = results.get("grammar_correct", {}).get("fpr", float("nan"))
        far_edit = results.get("human_edit", {}).get("fpr", float("nan"))

        payload[detector] = {"thresholds": thresholds, "n_calib": n_calib,
                             "pooled_threshold": pooled_threshold,
                             "conditions": results, "rs": rs, "wcp": wcp}
        lines.append(
            f"| {detector} | {clean['tpr']:.1%} | {clean['fpr']:.1%} | {rs:.3f} "
            f"| {wcp['wcp']:.1%} ({wcp['worst_pipeline']}) | {far_grammar:.1%} | {far_edit:.1%} |"
        )

    lines += ["", "## Per-condition TPR/FPR (per-domain calibrated)", "",
              "| Detector | Condition | TPR | FPR |", "|---|---|---|---|"]
    for detector, p in payload.items():
        for condition, r in p["conditions"].items():
            lines.append(f"| {detector} | {condition} | {r['tpr']:.1%} | {r['fpr']:.1%} |")

    out = Path(args.out)
    (out / "PER_DOMAIN.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (out / "per_domain.json").write_text(json.dumps(payload, indent=2, default=float), encoding="utf-8")
    print(f"wrote {out / 'PER_DOMAIN.md'}")


if __name__ == "__main__":
    main()
