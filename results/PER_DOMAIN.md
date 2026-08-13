# Per-Domain Calibration Analysis

> **Held-out protocol.** Each domain's threshold is calibrated on the `calib` split and evaluated on the disjoint `test` split — no document is ever used for both (see `stress_test/data/splits.py`, rule 5). Domains with too few calibration documents fall back to the pooled threshold (also calib-derived); n_calib is reported per domain in `per_domain.json`.

*One threshold per (detector, domain), calibrated at 1% FPR on that domain's held-out calibration split; domains with <20 calibration docs fall back to the pooled threshold.*

## Headline (per-domain calibrated)

| Detector | Clean TPR | Clean FPR | RS | WCP (worst pipeline) | FAR grammar | FAR human-edit |
|---|---|---|---|---|---|---|
| binoculars_lite | 99.5% | 1.1% | 0.771 | 68.0% (launder_lite) | 4.4% | 6.2% |
| deberta_hc3_ft | 97.6% | 1.4% | 0.882 | 90.7% (launder_lite) | 5.4% | 9.4% |
| fast_detect_gpt | 98.1% | 1.1% | 0.763 | 52.6% (launder_lite) | 3.6% | 4.6% |
| perplexity | 98.6% | 1.4% | 0.698 | 75.3% (launder_lite) | 6.7% | 6.8% |
| roberta_openai | 85.2% | 1.0% | 0.527 | 46.4% (launder_lite) | 5.7% | 5.8% |
| stylometric_gbm | 69.4% | 1.1% | 0.916 | 61.9% (esl_student) | 0.8% | 0.8% |
| tfidf_logreg | 84.7% | 1.2% | 0.956 | 69.1% (launder_lite) | 2.4% | 0.7% |

## Per-condition TPR/FPR (per-domain calibrated)

| Detector | Condition | TPR | FPR |
|---|---|---|---|
| binoculars_lite | case_noise | 25.4% | 0.6% |
| binoculars_lite | clean | 99.5% | 1.1% |
| binoculars_lite | contraction_expand | 99.4% | 3.5% |
| binoculars_lite | esl_student | 89.7% | 5.2% |
| binoculars_lite | grammar_correct | 99.4% | 4.4% |
| binoculars_lite | homoglyph | 63.6% | 1.2% |
| binoculars_lite | human_edit | nan% | 6.2% |
| binoculars_lite | launder_lite | 68.0% | 5.2% |
| binoculars_lite | light_human_edit | 99.0% | 12.4% |
| binoculars_lite | paraphrase_t5 | 79.8% | 10.7% |
| binoculars_lite | roundtrip_fr | 89.7% | 2.1% |
| binoculars_lite | typo | 63.6% | 0.6% |
| binoculars_lite | whitespace_noise | 90.2% | 1.2% |
| binoculars_lite | zero_width | 52.6% | 0.6% |
| deberta_hc3_ft | case_noise | 75.7% | 0.6% |
| deberta_hc3_ft | clean | 97.6% | 1.4% |
| deberta_hc3_ft | contraction_expand | 97.1% | 6.4% |
| deberta_hc3_ft | esl_student | 94.8% | 9.3% |
| deberta_hc3_ft | grammar_correct | 97.7% | 5.4% |
| deberta_hc3_ft | homoglyph | 91.9% | 2.9% |
| deberta_hc3_ft | human_edit | nan% | 9.4% |
| deberta_hc3_ft | launder_lite | 90.7% | 12.4% |
| deberta_hc3_ft | light_human_edit | 96.9% | 11.3% |
| deberta_hc3_ft | paraphrase_t5 | 94.8% | 14.5% |
| deberta_hc3_ft | roundtrip_fr | 94.8% | 6.2% |
| deberta_hc3_ft | typo | 91.9% | 2.9% |
| deberta_hc3_ft | whitespace_noise | 97.1% | 6.9% |
| deberta_hc3_ft | zero_width | 9.2% | 0.0% |
| fast_detect_gpt | case_noise | 43.4% | 0.6% |
| fast_detect_gpt | clean | 98.1% | 1.1% |
| fast_detect_gpt | contraction_expand | 97.7% | 2.9% |
| fast_detect_gpt | esl_student | 80.4% | 3.1% |
| fast_detect_gpt | grammar_correct | 97.1% | 3.6% |
| fast_detect_gpt | homoglyph | 76.9% | 1.2% |
| fast_detect_gpt | human_edit | nan% | 4.6% |
| fast_detect_gpt | launder_lite | 52.6% | 3.1% |
| fast_detect_gpt | light_human_edit | 96.9% | 4.1% |
| fast_detect_gpt | paraphrase_t5 | 78.6% | 6.6% |
| fast_detect_gpt | roundtrip_fr | 83.5% | 2.1% |
| fast_detect_gpt | typo | 68.2% | 0.0% |
| fast_detect_gpt | whitespace_noise | 87.3% | 0.0% |
| fast_detect_gpt | zero_width | 35.3% | 0.0% |
| perplexity | case_noise | 0.6% | 0.0% |
| perplexity | clean | 98.6% | 1.4% |
| perplexity | contraction_expand | 98.3% | 7.5% |
| perplexity | esl_student | 89.7% | 12.4% |
| perplexity | grammar_correct | 98.3% | 6.7% |
| perplexity | homoglyph | 27.2% | 0.0% |
| perplexity | human_edit | nan% | 6.8% |
| perplexity | launder_lite | 75.3% | 8.2% |
| perplexity | light_human_edit | 97.9% | 10.3% |
| perplexity | paraphrase_t5 | 87.3% | 8.4% |
| perplexity | roundtrip_fr | 88.7% | 8.2% |
| perplexity | typo | 61.8% | 0.0% |
| perplexity | whitespace_noise | 89.6% | 1.2% |
| perplexity | zero_width | 11.6% | 0.0% |
| roberta_openai | case_noise | 0.0% | 0.6% |
| roberta_openai | clean | 85.2% | 1.0% |
| roberta_openai | contraction_expand | 86.1% | 0.6% |
| roberta_openai | esl_student | 73.2% | 13.4% |
| roberta_openai | grammar_correct | 81.5% | 5.7% |
| roberta_openai | homoglyph | 0.6% | 0.0% |
| roberta_openai | human_edit | nan% | 5.8% |
| roberta_openai | launder_lite | 46.4% | 29.9% |
| roberta_openai | light_human_edit | 78.4% | 2.1% |
| roberta_openai | paraphrase_t5 | 61.8% | 26.5% |
| roberta_openai | roundtrip_fr | 54.6% | 10.3% |
| roberta_openai | typo | 2.3% | 1.2% |
| roberta_openai | whitespace_noise | 53.2% | 0.0% |
| roberta_openai | zero_width | 0.0% | 0.0% |
| stylometric_gbm | case_noise | 69.4% | 1.2% |
| stylometric_gbm | clean | 69.4% | 1.1% |
| stylometric_gbm | contraction_expand | 69.4% | 1.2% |
| stylometric_gbm | esl_student | 61.9% | 1.0% |
| stylometric_gbm | grammar_correct | 68.8% | 0.8% |
| stylometric_gbm | homoglyph | 59.5% | 0.6% |
| stylometric_gbm | human_edit | nan% | 0.8% |
| stylometric_gbm | launder_lite | 62.9% | 1.0% |
| stylometric_gbm | light_human_edit | 66.0% | 1.0% |
| stylometric_gbm | paraphrase_t5 | 57.8% | 0.8% |
| stylometric_gbm | roundtrip_fr | 61.9% | 1.0% |
| stylometric_gbm | typo | 65.9% | 0.6% |
| stylometric_gbm | whitespace_noise | 69.4% | 1.2% |
| stylometric_gbm | zero_width | 49.7% | 0.6% |
| tfidf_logreg | case_noise | 85.0% | 2.3% |
| tfidf_logreg | clean | 84.7% | 1.2% |
| tfidf_logreg | contraction_expand | 85.0% | 2.3% |
| tfidf_logreg | esl_student | 78.4% | 14.4% |
| tfidf_logreg | grammar_correct | 84.4% | 2.4% |
| tfidf_logreg | homoglyph | 85.5% | 2.3% |
| tfidf_logreg | human_edit | nan% | 0.7% |
| tfidf_logreg | launder_lite | 69.1% | 21.6% |
| tfidf_logreg | light_human_edit | 83.5% | 12.4% |
| tfidf_logreg | paraphrase_t5 | 65.9% | 17.3% |
| tfidf_logreg | roundtrip_fr | 79.4% | 14.4% |
| tfidf_logreg | typo | 85.5% | 2.3% |
| tfidf_logreg | whitespace_noise | 85.0% | 2.3% |
| tfidf_logreg | zero_width | 85.0% | 2.9% |
