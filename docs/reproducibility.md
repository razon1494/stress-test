# Reproducibility guide

This covers the current study, on editing and false accusations. The earlier
transformation benchmark used stages 01 to 12. Its results were withdrawn, for
the reasons given in
[`results/v0_superseded/README.md`](../results/v0_superseded/README.md).

## 1. Check the code

Use Python 3.10 or newer:

```bash
python -m venv .venv
source .venv/bin/activate        # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
python -m pytest -q
```

The tests need no model downloads and no corpora. They cover the errors that
invalidated the earlier results: writers or texts on both sides of a split,
edited essays loaded as separate documents, and corrections applied at the
wrong place.

## 2. Install the full environment

```bash
python -m pip install -e ".[models,data,dev]"
```

The study was run on Windows 11 with Python 3.11, PyTorch 2.6 and an RTX 4050
laptop GPU with 6 GB of memory. All models are open. Their licenses and the
corpora's terms apply separately from this repository's MIT license.

## 3. Get the data

Put the corpora under `data/external/`, which Git ignores. The exact paths are
at the top of [`essays.py`](../src/stress_test/data/essays.py).

| Source | Used for | Access |
|---|---|---|
| ICNALE Written Essays 2.6 and Edited Essays 3.1 | Learner and native essays, professional edits | Registration required; may not be redistributed |
| W&I+LOCNESS v2.1 | Learner essays with annotator corrections, native essays | Non-commercial license |
| Liang et al. detector-bias release | TOEFL and US student essays, GPT-4 rewrites | Authors' public repository |
| HC3 | Training two-class detectors, general-text threshold | Hugging Face Datasets |

The machine-written essays are in
[`data/generated/machine_essays.jsonl`](../data/generated/machine_essays.jsonl).
They contain no corpus text, so they are included. To regenerate them, install
[Ollama](https://ollama.com) with the four models named in stage 13.

## 4. Run the study

```bash
python scripts/13_generate_machine_essays.py      # optional, needs Ollama
python scripts/14_build_essay_study.py            # corpus, splits, human edits
python scripts/15_grammar_correct_essays.py       # grammar tool, GPU
for s in 0 1 2; do
  python scripts/08_finetune_deberta.py --data data/processed/essay_study \
    --out models/deberta_essay_study_s$s --seed $s
done
python scripts/16_score_essays.py                 # every detector, GPU
python scripts/17_editing_analysis.py             # results/editing.json, EDITING.md
python scripts/18_paper_artifacts.py              # paper tables, figure, numbers, README table
cd paper && latexmk -pdf main.tex
```

Stage 14 stops if a writer or a text appears on both sides of the split. Stage
17 stops if any expected score is missing. Stage 15 can be interrupted and
resumed, and redoes an essay if its original text has changed.

Splits come from hashes of writer IDs, so they do not depend on file order.
Model scores can differ in the last digits across GPUs and library versions.
