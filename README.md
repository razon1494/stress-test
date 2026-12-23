# STRESS-Test

[![tests](https://github.com/razon1494/stress-test/actions/workflows/ci.yml/badge.svg)](https://github.com/razon1494/stress-test/actions/workflows/ci.yml)
[![paper](https://github.com/razon1494/stress-test/actions/workflows/paper.yml/badge.svg)](https://github.com/razon1494/stress-test/actions/workflows/paper.yml)
[![license](https://img.shields.io/badge/license-MIT-5b8c85.svg)](LICENSE)

Do AI-text detectors accuse people whose writing was only proofread?

STRESS-Test scores the same human essays before and after editing and counts how
many each detector flags as AI-written. The essays come from learners of English
and native speakers, and were written before ChatGPT. The edits come from professional editors,
trained annotators and a grammar-correction tool.

[Paper draft](paper/main.tex) · [Full results](results/EDITING.md) ·
[Reproduce it](docs/reproducibility.md) ·
[Where each number comes from](docs/result_provenance.md)

> **Correction, December 2026.** Earlier versions of this page said that native
> writers were flagged most in two corpora. That was wrong. One set of native
> essays had been counted twice, and the data had other errors. Those results are withdrawn. The files and a list
> of what was wrong are in [`results/v0_superseded/`](results/v0_superseded/README.md).

## Main result

Each detector's threshold is set to flag 1% of unedited essays by other
learners. The table shows the share of 656 honest learner essays flagged before
and after editing, and the share of 192 AI essays on the same prompts that the
detector catches. An asterisk marks a change that is significant after
correction for all 36 main tests.

<!-- results:start -->
| Detector | Professional edit | Grammar tool | AI essays caught |
|---|---:|---:|---:|
| TF-IDF + LR | 1.2% → 1.5% | 1.2% → 1.4% | 16.1% |
| Stylometric GBM | 0.6% → 0.5% | 0.6% → 0.3% | 0.0% |
| GPT-2 perplexity | 0.6% → 10.1%* | 0.6% → 4.7%* | 59.4% |
| Fast-DetectGPT | 1.1% → 5.0%* | 1.1% → 3.5%* | 75.0% |
| Binoculars (GPT-2 pair) | 0.9% → 11.7%* | 0.9% → 4.9%* | 70.8% |
| Binoculars (Qwen2.5 pair) | 1.1% → 3.7%* | 1.1% → 2.3% | 44.8% |
| RoBERTa (OpenAI) | 1.1% → 6.6%* | 1.1% → 5.2%* | 13.5% |
| DeBERTa (HC3) | 0.3% → 7.2%* | 0.3% → 1.8%* | 74.5% |
| Desklib v1.01 | 0.3% → 3.5%* | 0.3% → 1.5% | 100.0% |
<!-- results:end -->

- **Editing raises false accusations** for most detectors, whether a person or
  software did it. The two simple classifiers that barely change also catch few
  AI essays.
- **AUROC can hide it.** Desklib separates unedited essays from AI essays almost
  perfectly, yet still flags several times more essays once they are edited.
- **Natives and learners:** which group is flagged more depends on the corpus,
  so these data do not support a general claim in either direction.
- **A partial fix:** setting the threshold on grammar-corrected essays brings the
  rate back to about 1 to 2%. Most detectors then catch fewer AI essays.

## Limits

- All detectors are open models. No commercial product was tested, and several
  detectors use smaller language models than their original papers.
- One grammar tool (CoEdIT-large) and one professional editing project were tested.
- AI essays come from four open models with 4 to 8 billion parameters.
- The effect was first seen in an exploratory analysis of mostly the same
  essays, so it needs a replication on new ones.

## Try it

The tests need no model downloads and no corpora:

```bash
git clone https://github.com/razon1494/stress-test.git
cd stress-test
python -m pip install -e ".[dev]"
python -m pytest -q
```

The full study needs a GPU with 6 GB of memory and corpora that you must request
from their owners. The [reproducibility guide](docs/reproducibility.md) lists the
steps.

## What is where

| Path | Contents |
|---|---|
| [`src/stress_test/`](src/stress_test/) | Data loading, detectors, statistics |
| [`scripts/`](scripts/) | Numbered stages. The current study is 13 to 18, plus 08 for training |
| [`tests/`](tests/) | Tests, including checks that the paper and this page match the results file |
| [`results/`](results/) | Current results, and the withdrawn earlier ones |
| [`data/generated/`](data/generated/) | The AI-written essays. Licensed corpora are not included |
| [`paper/`](paper/) | Manuscript, tables and figure |
| [`docs/`](docs/) | Reproduction steps, provenance and related work |

The name stands for *Semantic-preserving Transformations for Robust Evaluation of
Synthetic-text Screening*. The project began as a broader benchmark of text
transformations, and that code is still here (stages 01 to 12).

## Citation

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
