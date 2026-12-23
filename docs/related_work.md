# Related-work notes

Working notes for the manuscript. Facts were checked against the papers in
December 2026. Check them again before submission.

## What is new here

Each learner essay is compared with its own edited version, at a threshold set
on separate unedited essays to flag 1% of honest writers, with human editors and
grammar software applied to the same essays.

These points are **not** new and must not be claimed:

- Judging detectors at a fixed low false-positive rate (RAID, DIPPER, SHIELD).
- Finding that some detectors flag professionally edited text more (Park et al.).
- Finding that LLM-polished human text is flagged (Saha and Feizi).

## Closest papers

| Work | What it does | How this study differs |
|---|---|---|
| **Park, Jeong and Kim, "Style as a Confound" (arXiv:2608.26710, EMNLP 2026)** | 135,389 documents, mostly research manuscripts by non-native authors, before and after professional editing. 13 open detectors at a cutoff of 0.5. The false-positive rate rises for 4, falls for 4 and barely moves for 5. | **Closest work.** We use learner essays, calibrated thresholds, grammar software on the same essays, native writers, and a test of a remedy. |
| Saha and Feizi, "Almost AI, Almost Human" (ACL Findings 2025) | Human text polished to different degrees by language models | The editor is a language model, so authorship is debatable. Our editors are people or a grammar tool. |
| Stowe et al. (arXiv:2512.09292) | 16 detectors on US school essays. English-language learners are flagged more, with small effects. | Compares different students. We compare an essay with itself. |
| Al Ali, Helcl and Libovický (EACL SRW 2026) | No systematic bias against non-native writers of Czech | Same difference |
| Liang et al. (Patterns 2023) | Detectors flag most TOEFL essays | We reuse their essays as a small extra test. |
| Basu, Zhang and Raheja, BAID (arXiv:2512.11505) | Bias benchmark over many subgroups. Desklib is one of its four detectors. | Does not edit human text |
| Janga and Zhan (arXiv:2611.10901) | Thresholds set on long text fail on short text | Same kind of failure, caused by length instead of editing |
| SHIELD (Ayoobi, Shahriar and Mukherjee, arXiv:2507.15286) | Argues for fixed thresholds and stability; makes machine text look human | Does not transform human text |
| DetectRL (Wu et al., NeurIPS 2024) | Perturbs human text too, reports AUROC and F1 | We report false accusations at a fixed threshold. |
