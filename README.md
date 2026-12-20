# STRESS-Test

[![tests](https://github.com/razon1494/stress-test/actions/workflows/ci.yml/badge.svg)](https://github.com/razon1494/stress-test/actions/workflows/ci.yml)
[![paper](https://github.com/razon1494/stress-test/actions/workflows/paper.yml/badge.svg)](https://github.com/razon1494/stress-test/actions/workflows/paper.yml)
[![license](https://img.shields.io/badge/license-MIT-5b8c85.svg)](LICENSE)

**S**emantic-preserving **T**ransformations for **R**obust **E**valuation of
**S**ynthetic-text **S**creening

STRESS-Test is a research framework for evaluating whether AI-text detectors
remain reliable after paraphrasing, translation, grammar correction, human
editing, and character-level perturbations. Transformations are evaluated on
both machine and human text at a fixed decision threshold, making evasion and
false-accusation risk part of the same protocol.

**Research status:** manuscript in preparation (not yet submitted). Thresholds are now calibrated
on a **held-out `calib` split that shares no document with any evaluation
record**, so the numbers below are out-of-sample. Remaining limitations:
machine text comes from a single generator family (HC3) and is measured on a
small machine-text pool; transformed conditions cover a subset of the current
test pool; and the semantic-preservation cutoff still requires the planned
human-validation study.

[Paper draft](paper/main.tex) · [Generated results](results/) ·
[Reproducibility guide](docs/reproducibility.md) ·
[Result provenance](docs/result_provenance.md)

## Research questions

1. Do clean-text accuracy and robustness rank detectors differently?
2. How do realistic transformation pipelines affect detection at a frozen
   operating threshold?
3. Do benign edits to human writing increase false-accusation rates for
   particular registers or writer groups?
4. Which conclusions change when results are stratified by text difficulty,
   domain, and detector mechanism?

## Preliminary results

The table below is generated from the per-domain calibration analysis at a
target 1% false-positive rate, with every threshold fitted on the held-out
`calib` split. Robustness Score (RS) is the mean retained TPR across
transformed conditions; worst-case is the minimum TPR among the named
transformation pipelines.

| Detector | Clean TPR | RS | Worst-case pipeline TPR | FAR after human editing |
|---|---:|---:|---:|---:|
| Binoculars-lite | **99.5%** | 0.771 | 68.0% | 6.2% |
| GPT-2 perplexity | 98.6% | 0.698 | 75.3% | 6.8% |
| Fast-DetectGPT | 98.1% | 0.763 | 52.6% | 4.6% |
| DeBERTa-v3, HC3 fine-tune | 97.6% | 0.882 | **90.7%** | 9.4% |
| OpenAI RoBERTa detector | 85.2% | 0.527 | 46.4% | 5.8% |
| TF-IDF + logistic regression | 84.7% | **0.956** | 69.1% | 0.7% |
| Stylometric GBM | 69.4% | 0.916 | 61.9% | 0.8% |

What the current analysis suggests:

- Strong clean performance does not guarantee transformation robustness. The three
  strongest clean detectors (98.1–99.5% TPR) fall to 52.6–75.3% TPR under the
  laundering pipeline.
- The supervised DeBERTa model retains the highest worst-case pipeline TPR, while
  TF-IDF has the highest relative robustness at a lower clean TPR.
- False-accusation rates vary substantially by detector, transformation, and
  writing register — and the direction is the opposite of a simple
  “non-native writers are penalized” account. Under held-out calibration,
  **native writers of standardized prompt essays are the most-flagged group**
  in both fairness corpora: LOCNESS natives reach 15.2% FAR after grammar
  correction (GPT-2 perplexity) against 0.8–5.8% for CEFR A/B/C learners, and
  ICNALE native (ENS) essays reach 23.1% against 2.0–11.6% for the ten learner
  regions. This is consistent with detectors penalizing predictable registers
  rather than writer background; it is not evidence of a causal mechanism.
- Quality-adjusted evasion results are provisional until the semantic-similarity
  cutoff has been checked against human judgments.

Full generated tables are available in
[PER_DOMAIN.md](results/PER_DOMAIN.md), [REPORT.md](results/REPORT.md),
[FAIRNESS.md](results/FAIRNESS.md), [HARDNESS.md](results/HARDNESS.md), and
[STATS.md](results/STATS.md).

## Evaluation design

- **Symmetric transformations:** apply each transformation to human and machine
  text.
- **Clean-only training:** trainable detectors do not see transformed text during
  training.
- **Frozen thresholds:** select a target operating point once and do not retune it
  for each transformation.
- **Document-level grouping:** keep a source document and all of its variants in
  the same split.
- **Reliability metrics:** report RS, worst-case performance, false-accusation
  rate, calibration drift, quality-adjusted evasion, and hardness collapse.
- **Cluster-aware inference:** resample source documents rather than individual
  rows and correct paired comparisons for multiple testing.

The current draft contains both pooled-threshold and per-domain sensitivity
analyses. A separate held-out calibration set is required before the reported
operating-point estimates should be treated as final.

## Quickstart

The lightweight installation runs the metric, statistics, split, detector, and
transformation tests without downloading model weights:

```bash
git clone https://github.com/razon1494/stress-test.git
cd stress-test
python -m pip install -e ".[dev]"
python -m pytest -q
```

For the complete pipeline:

```bash
python -m pip install -e ".[models,data,dev]"
python scripts/01_build_dataset.py --help
python scripts/02_apply_transforms.py --help
python scripts/03_run_detectors.py --help
python scripts/04_make_report.py --help
```

Some fairness corpora require separate downloads and cannot be redistributed in
this repository. See the [reproducibility guide](docs/reproducibility.md) before
attempting a full run.

## Repository map

| Path | Purpose |
|---|---|
| [`src/stress_test/`](src/stress_test/) | Transformations, detectors, metrics, statistics, data utilities, and report generation |
| [`scripts/`](scripts/) | Numbered experiment and analysis stages |
| [`tests/`](tests/) | Unit tests for core research logic |
| [`results/`](results/) | Committed generated summaries and structured outputs |
| [`paper/`](paper/) | LaTeX manuscript draft and generated figure |
| [`docs/`](docs/) | Reproduction instructions, annotation protocol, and related-work notes |

## Current limitations

- The machine-text core currently uses one generator family and one broad source
  dataset (HC3), and TPR is measured on a small machine-text pool, so
  detection-rate confidence intervals are wide.
- Transformed conditions cover a subset of the current test pool because the
  transformation cache predates the most recent corpus expansion; per-condition
  sample sizes are reported in every table.
- Semantic preservation is currently embedding-scored; the planned three-annotator
  validation has not been completed.
- The DeBERTa fine-tune uses one training seed, and Binoculars-lite is not the
  original Falcon-7B model pair.
- Several subgroup estimates have wide uncertainty because the cells are small.
- Raw licensed corpora, model weights, and score caches are intentionally not
  committed.

## Citation

Until a preprint is released, cite the software repository:

```bibtex
@software{rahman2026stresstest,
  author = {Rahman, Mohammad Arifur},
  title  = {STRESS-Test: Semantic-preserving Transformations for Robust
            Evaluation of Synthetic-text Screening},
  year   = {2026},
  url    = {https://github.com/razon1494/stress-test}
}
```

## Author and license

Mohammad Arifur Rahman · rahman.arif.cse@gmail.com ·
[Portfolio](https://ari-fur.com/)

The framework code is released under the [MIT License](LICENSE). External
datasets and pretrained models remain subject to their original licenses and
terms of use.
