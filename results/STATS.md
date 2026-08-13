# STRESS-Test Statistics

> **Interpretation note.** Thresholds are calibrated at 1% FPR on a held-out `calib` split disjoint from every evaluation record. Confidence intervals below reflect evaluation-pool sampling only; they do not propagate uncertainty in the calibrated threshold itself.

*95% document-clustered bootstrap confidence intervals.*

## Rates with confidence intervals

| Detector | Condition | TPR [95% CI] | FPR [95% CI] |
|---|---|---|---|
| binoculars_lite | calib | 97.3% [93.8%, 100.0%] | 1.0% [0.5%, 1.4%] |
| binoculars_lite | case_noise | 2.9% [0.6%, 5.8%] | 0.0% [0.0%, 0.0%] |
| binoculars_lite | clean | 99.0% [97.6%, 100.0%] | 1.2% [0.9%, 1.6%] |
| binoculars_lite | contraction_expand | 98.8% [97.1%, 100.0%] | 0.6% [0.0%, 1.7%] |
| binoculars_lite | esl_student | 72.2% [63.9%, 80.4%] | 1.0% [0.0%, 3.1%] |
| binoculars_lite | grammar_correct | 97.1% [94.2%, 99.4%] | 1.4% [0.9%, 1.9%] |
| binoculars_lite | homoglyph | 33.5% [26.6%, 40.5%] | 0.0% [0.0%, 0.0%] |
| binoculars_lite | human_edit | nan% [nan%, nan%] | 2.1% [1.2%, 3.2%] |
| binoculars_lite | launder_lite | 35.1% [25.8%, 44.4%] | 0.0% [0.0%, 0.0%] |
| binoculars_lite | light_human_edit | 97.9% [94.8%, 100.0%] | 1.0% [0.0%, 3.1%] |
| binoculars_lite | paraphrase_t5 | 53.2% [46.2%, 60.7%] | 4.3% [2.5%, 6.3%] |
| binoculars_lite | roundtrip_fr | 71.1% [61.9%, 80.4%] | 1.0% [0.0%, 3.1%] |
| binoculars_lite | typo | 27.7% [22.0%, 34.7%] | 0.0% [0.0%, 0.0%] |
| binoculars_lite | whitespace_noise | 78.6% [72.3%, 84.4%] | 0.0% [0.0%, 0.0%] |
| binoculars_lite | zero_width | 16.2% [11.0%, 22.0%] | 0.0% [0.0%, 0.0%] |
| deberta_hc3_ft | calib | 82.1% [74.1%, 89.3%] | 1.0% [0.6%, 1.4%] |
| deberta_hc3_ft | case_noise | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| deberta_hc3_ft | clean | 83.3% [78.5%, 88.0%] | 0.9% [0.6%, 1.2%] |
| deberta_hc3_ft | contraction_expand | 82.7% [76.9%, 87.9%] | 0.0% [0.0%, 0.0%] |
| deberta_hc3_ft | esl_student | 81.4% [73.2%, 88.7%] | 1.0% [0.0%, 3.1%] |
| deberta_hc3_ft | grammar_correct | 82.1% [76.3%, 87.3%] | 3.5% [2.8%, 4.5%] |
| deberta_hc3_ft | homoglyph | 6.4% [2.9%, 10.4%] | 0.0% [0.0%, 0.0%] |
| deberta_hc3_ft | human_edit | nan% [nan%, nan%] | 7.6% [5.8%, 9.6%] |
| deberta_hc3_ft | launder_lite | 62.9% [53.6%, 72.2%] | 0.0% [0.0%, 0.0%] |
| deberta_hc3_ft | light_human_edit | 84.5% [76.3%, 91.8%] | 1.0% [0.0%, 3.1%] |
| deberta_hc3_ft | paraphrase_t5 | 81.5% [75.1%, 87.3%] | 0.8% [0.0%, 1.8%] |
| deberta_hc3_ft | roundtrip_fr | 78.4% [70.1%, 85.6%] | 0.0% [0.0%, 0.0%] |
| deberta_hc3_ft | typo | 22.5% [16.2%, 28.9%] | 0.0% [0.0%, 0.0%] |
| deberta_hc3_ft | whitespace_noise | 82.7% [76.9%, 87.9%] | 0.0% [0.0%, 0.0%] |
| deberta_hc3_ft | zero_width | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| fast_detect_gpt | calib | 93.8% [88.4%, 98.2%] | 1.0% [0.6%, 1.4%] |
| fast_detect_gpt | case_noise | 19.1% [13.3%, 25.4%] | 0.0% [0.0%, 0.0%] |
| fast_detect_gpt | clean | 94.7% [91.4%, 97.6%] | 1.0% [0.7%, 1.3%] |
| fast_detect_gpt | contraction_expand | 95.4% [91.9%, 98.3%] | 0.6% [0.0%, 1.7%] |
| fast_detect_gpt | esl_student | 68.0% [58.8%, 77.3%] | 0.0% [0.0%, 0.0%] |
| fast_detect_gpt | grammar_correct | 92.5% [88.4%, 96.0%] | 2.9% [2.2%, 3.6%] |
| fast_detect_gpt | homoglyph | 50.3% [42.8%, 57.2%] | 0.0% [0.0%, 0.0%] |
| fast_detect_gpt | human_edit | nan% [nan%, nan%] | 3.1% [1.8%, 4.4%] |
| fast_detect_gpt | launder_lite | 29.9% [20.6%, 39.2%] | 0.0% [0.0%, 0.0%] |
| fast_detect_gpt | light_human_edit | 92.8% [87.6%, 96.9%] | 0.0% [0.0%, 0.0%] |
| fast_detect_gpt | paraphrase_t5 | 54.9% [47.4%, 61.8%] | 5.1% [3.0%, 7.3%] |
| fast_detect_gpt | roundtrip_fr | 70.1% [61.9%, 78.4%] | 0.0% [0.0%, 0.0%] |
| fast_detect_gpt | typo | 47.4% [39.3%, 54.9%] | 0.0% [0.0%, 0.0%] |
| fast_detect_gpt | whitespace_noise | 71.7% [64.7%, 78.6%] | 0.0% [0.0%, 0.0%] |
| fast_detect_gpt | zero_width | 15.6% [10.4%, 20.8%] | 0.0% [0.0%, 0.0%] |
| perplexity | calib | 90.2% [83.9%, 95.5%] | 1.0% [0.6%, 1.4%] |
| perplexity | case_noise | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| perplexity | clean | 95.7% [92.8%, 98.1%] | 1.1% [0.8%, 1.4%] |
| perplexity | contraction_expand | 94.8% [91.3%, 97.7%] | 0.6% [0.0%, 1.7%] |
| perplexity | esl_student | 71.1% [61.9%, 79.4%] | 2.1% [0.0%, 5.2%] |
| perplexity | grammar_correct | 94.2% [90.8%, 97.1%] | 4.7% [3.8%, 5.7%] |
| perplexity | homoglyph | 1.2% [0.0%, 2.9%] | 0.0% [0.0%, 0.0%] |
| perplexity | human_edit | nan% [nan%, nan%] | 5.3% [3.7%, 7.1%] |
| perplexity | launder_lite | 38.1% [28.9%, 47.4%] | 0.0% [0.0%, 0.0%] |
| perplexity | light_human_edit | 92.8% [86.6%, 96.9%] | 1.0% [0.0%, 3.1%] |
| perplexity | paraphrase_t5 | 48.6% [41.0%, 56.1%] | 0.8% [0.0%, 1.8%] |
| perplexity | roundtrip_fr | 69.1% [59.8%, 78.4%] | 1.0% [0.0%, 3.1%] |
| perplexity | typo | 10.4% [6.4%, 15.0%] | 0.0% [0.0%, 0.0%] |
| perplexity | whitespace_noise | 64.2% [56.6%, 71.1%] | 0.0% [0.0%, 0.0%] |
| perplexity | zero_width | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| roberta_openai | calib | 63.4% [54.5%, 72.3%] | 1.0% [0.6%, 1.5%] |
| roberta_openai | case_noise | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| roberta_openai | clean | 66.0% [59.3%, 72.2%] | 0.8% [0.5%, 1.1%] |
| roberta_openai | contraction_expand | 66.5% [59.5%, 73.4%] | 0.0% [0.0%, 0.0%] |
| roberta_openai | esl_student | 39.2% [29.9%, 49.5%] | 1.0% [0.0%, 3.1%] |
| roberta_openai | grammar_correct | 56.1% [48.6%, 63.6%] | 5.4% [4.4%, 6.5%] |
| roberta_openai | homoglyph | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| roberta_openai | human_edit | nan% [nan%, nan%] | 5.8% [4.2%, 7.6%] |
| roberta_openai | launder_lite | 23.7% [15.5%, 32.0%] | 9.3% [4.1%, 15.5%] |
| roberta_openai | light_human_edit | 54.6% [45.4%, 63.9%] | 0.0% [0.0%, 0.0%] |
| roberta_openai | paraphrase_t5 | 32.4% [26.0%, 39.3%] | 9.6% [6.8%, 12.7%] |
| roberta_openai | roundtrip_fr | 32.0% [22.7%, 41.2%] | 0.0% [0.0%, 0.0%] |
| roberta_openai | typo | 0.6% [0.0%, 1.7%] | 0.0% [0.0%, 0.0%] |
| roberta_openai | whitespace_noise | 19.7% [13.9%, 26.0%] | 0.0% [0.0%, 0.0%] |
| roberta_openai | zero_width | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| stylometric_gbm | calib | 19.6% [12.5%, 27.7%] | 1.1% [0.6%, 1.5%] |
| stylometric_gbm | case_noise | 27.2% [20.8%, 33.5%] | 0.6% [0.0%, 1.7%] |
| stylometric_gbm | clean | 25.8% [20.1%, 32.1%] | 1.2% [0.8%, 1.5%] |
| stylometric_gbm | contraction_expand | 27.7% [21.4%, 34.1%] | 0.6% [0.0%, 1.7%] |
| stylometric_gbm | esl_student | 25.8% [17.5%, 35.1%] | 1.0% [0.0%, 3.1%] |
| stylometric_gbm | grammar_correct | 31.2% [24.3%, 38.2%] | 0.8% [0.4%, 1.2%] |
| stylometric_gbm | homoglyph | 16.2% [11.0%, 21.4%] | 0.0% [0.0%, 0.0%] |
| stylometric_gbm | human_edit | nan% [nan%, nan%] | 1.1% [0.4%, 1.9%] |
| stylometric_gbm | launder_lite | 20.6% [13.4%, 28.9%] | 0.0% [0.0%, 0.0%] |
| stylometric_gbm | light_human_edit | 27.8% [18.6%, 37.1%] | 0.0% [0.0%, 0.0%] |
| stylometric_gbm | paraphrase_t5 | 17.9% [12.1%, 23.7%] | 0.0% [0.0%, 0.0%] |
| stylometric_gbm | roundtrip_fr | 21.6% [13.4%, 29.9%] | 1.0% [0.0%, 3.1%] |
| stylometric_gbm | typo | 18.5% [12.7%, 24.3%] | 0.0% [0.0%, 0.0%] |
| stylometric_gbm | whitespace_noise | 27.7% [21.4%, 34.1%] | 0.6% [0.0%, 1.7%] |
| stylometric_gbm | zero_width | 8.1% [4.0%, 12.1%] | 0.0% [0.0%, 0.0%] |
| tfidf_logreg | calib | 62.5% [53.6%, 71.4%] | 1.0% [0.6%, 1.4%] |
| tfidf_logreg | case_noise | 56.6% [49.1%, 64.2%] | 0.0% [0.0%, 0.0%] |
| tfidf_logreg | clean | 54.5% [47.8%, 61.2%] | 1.0% [0.7%, 1.3%] |
| tfidf_logreg | contraction_expand | 56.6% [49.1%, 64.2%] | 0.0% [0.0%, 0.0%] |
| tfidf_logreg | esl_student | 46.4% [36.1%, 56.7%] | 0.0% [0.0%, 0.0%] |
| tfidf_logreg | grammar_correct | 55.5% [48.0%, 63.0%] | 1.0% [0.6%, 1.5%] |
| tfidf_logreg | homoglyph | 58.4% [50.9%, 65.3%] | 0.0% [0.0%, 0.0%] |
| tfidf_logreg | human_edit | nan% [nan%, nan%] | 0.7% [0.1%, 1.4%] |
| tfidf_logreg | launder_lite | 24.7% [16.5%, 34.0%] | 0.0% [0.0%, 0.0%] |
| tfidf_logreg | light_human_edit | 52.6% [42.3%, 61.9%] | 0.0% [0.0%, 0.0%] |
| tfidf_logreg | paraphrase_t5 | 22.5% [16.8%, 28.9%] | 1.5% [0.5%, 2.8%] |
| tfidf_logreg | roundtrip_fr | 47.4% [37.1%, 56.7%] | 0.0% [0.0%, 0.0%] |
| tfidf_logreg | typo | 56.6% [49.1%, 64.2%] | 0.0% [0.0%, 0.0%] |
| tfidf_logreg | whitespace_noise | 56.6% [49.1%, 64.2%] | 0.0% [0.0%, 0.0%] |
| tfidf_logreg | zero_width | 56.6% [49.1%, 64.2%] | 0.0% [0.0%, 0.0%] |

## Paired detector comparisons (per-example accuracy)

### binoculars_lite vs deberta_hc3_ft

| Condition | Δ accuracy | only-A / only-B correct | p (perm) | p (Holm) |
|---|---|---|---|---|
| calib | +0.8% | 39 / 22 | 0.0388 | 0.2716 |
| case_noise | +1.4% | 5 / 0 | 0.0667 | 0.4002 |
| clean | +0.5% | 66 / 46 | 0.0740 | 0.4002 |
| contraction_expand | +7.8% | 28 / 1 | 0.0001 | 0.0015 * |
| esl_student | -4.6% | 12 / 21 | 0.1638 | 0.6551 |
| grammar_correct | +3.3% | 86 / 20 | 0.0001 | 0.0015 * |
| homoglyph | +13.6% | 54 / 7 | 0.0001 | 0.0015 * |
| human_edit | +5.5% | 55 / 15 | 0.0001 | 0.0015 * |
| launder_lite | -13.9% | 12 / 39 | 0.0004 | 0.0036 * |
| light_human_edit | +6.7% | 15 / 2 | 0.0028 | 0.0224 * |
| paraphrase_t5 | -11.1% | 19 / 82 | 0.0001 | 0.0015 * |
| roundtrip_fr | -4.1% | 12 / 20 | 0.2164 | 0.6551 |
| typo | +2.6% | 39 / 30 | 0.3425 | 0.6849 |
| whitespace_noise | -2.0% | 20 / 27 | 0.3822 | 0.6849 |
| zero_width | +8.1% | 28 / 0 | 0.0001 | 0.0015 * |

### binoculars_lite vs fast_detect_gpt

| Condition | Δ accuracy | only-A / only-B correct | p (perm) | p (Holm) |
|---|---|---|---|---|
| calib | +0.2% | 22 / 18 | 0.6318 | 1.0000 |
| case_noise | -8.1% | 3 / 31 | 0.0001 | 0.0015 * |
| clean | -0.0% | 39 / 41 | 0.9115 | 1.0000 |
| contraction_expand | +1.7% | 7 / 1 | 0.0681 | 0.7490 |
| esl_student | +1.5% | 12 / 9 | 0.6590 | 1.0000 |
| grammar_correct | +1.8% | 50 / 14 | 0.0001 | 0.0015 * |
| homoglyph | -8.4% | 24 / 53 | 0.0017 | 0.0204 * |
| human_edit | +1.0% | 16 / 9 | 0.2268 | 1.0000 |
| launder_lite | +2.6% | 17 / 12 | 0.4554 | 1.0000 |
| light_human_edit | +2.1% | 5 / 1 | 0.2173 | 1.0000 |
| paraphrase_t5 | +0.0% | 45 / 45 | 1.0000 | 1.0000 |
| roundtrip_fr | +0.0% | 10 / 10 | 1.0000 | 1.0000 |
| typo | -9.8% | 14 / 48 | 0.0001 | 0.0015 * |
| whitespace_noise | +3.5% | 29 / 17 | 0.1066 | 1.0000 |
| zero_width | +0.3% | 20 / 19 | 1.0000 | 1.0000 |

### binoculars_lite vs perplexity

| Condition | Δ accuracy | only-A / only-B correct | p (perm) | p (Holm) |
|---|---|---|---|---|
| calib | +0.4% | 27 / 19 | 0.2993 | 1.0000 |
| case_noise | +1.4% | 5 / 0 | 0.0667 | 0.5335 |
| clean | +0.0% | 45 / 44 | 1.0000 | 1.0000 |
| contraction_expand | +2.0% | 8 / 1 | 0.0421 | 0.3789 |
| esl_student | +1.0% | 11 / 9 | 0.8278 | 1.0000 |
| grammar_correct | +3.3% | 81 / 14 | 0.0001 | 0.0015 * |
| homoglyph | +16.2% | 56 / 0 | 0.0001 | 0.0015 * |
| human_edit | +3.2% | 36 / 13 | 0.0013 | 0.0130 * |
| launder_lite | -1.5% | 15 / 18 | 0.7336 | 1.0000 |
| light_human_edit | +2.6% | 6 / 1 | 0.1237 | 0.8658 |
| paraphrase_t5 | -1.1% | 32 / 38 | 0.5533 | 1.0000 |
| roundtrip_fr | +1.0% | 13 / 11 | 0.8419 | 1.0000 |
| typo | +8.7% | 37 / 7 | 0.0001 | 0.0015 * |
| whitespace_noise | +7.2% | 37 / 12 | 0.0004 | 0.0044 * |
| zero_width | +8.1% | 28 / 0 | 0.0001 | 0.0015 * |

### binoculars_lite vs roberta_openai

| Condition | Δ accuracy | only-A / only-B correct | p (perm) | p (Holm) |
|---|---|---|---|---|
| calib | +1.8% | 56 / 17 | 0.0001 | 0.0015 * |
| case_noise | +1.4% | 5 / 0 | 0.0667 | 0.0667 |
| clean | +1.2% | 96 / 46 | 0.0001 | 0.0015 * |
| contraction_expand | +15.9% | 56 / 1 | 0.0001 | 0.0015 * |
| esl_student | +16.5% | 36 / 4 | 0.0001 | 0.0015 * |
| grammar_correct | +7.2% | 163 / 17 | 0.0001 | 0.0015 * |
| homoglyph | +16.8% | 58 / 0 | 0.0001 | 0.0015 * |
| human_edit | +3.7% | 40 / 13 | 0.0002 | 0.0015 * |
| launder_lite | +10.3% | 34 / 14 | 0.0063 | 0.0126 * |
| light_human_edit | +21.1% | 42 / 1 | 0.0001 | 0.0015 * |
| paraphrase_t5 | +10.0% | 95 / 38 | 0.0001 | 0.0015 * |
| roundtrip_fr | +19.1% | 39 / 2 | 0.0001 | 0.0015 * |
| typo | +13.6% | 47 / 0 | 0.0001 | 0.0015 * |
| whitespace_noise | +29.5% | 109 / 7 | 0.0001 | 0.0015 * |
| zero_width | +8.1% | 28 / 0 | 0.0001 | 0.0015 * |

### binoculars_lite vs stylometric_gbm

| Condition | Δ accuracy | only-A / only-B correct | p (perm) | p (Holm) |
|---|---|---|---|---|
| calib | +4.1% | 109 / 20 | 0.0001 | 0.0015 * |
| case_noise | -11.8% | 3 / 44 | 0.0001 | 0.0015 * |
| clean | +3.6% | 200 / 50 | 0.0001 | 0.0015 * |
| contraction_expand | +35.5% | 125 / 2 | 0.0001 | 0.0015 * |
| esl_student | +23.2% | 50 / 5 | 0.0001 | 0.0015 * |
| grammar_correct | +5.1% | 131 / 28 | 0.0001 | 0.0015 * |
| homoglyph | +8.7% | 47 / 17 | 0.0004 | 0.0020 * |
| human_edit | -1.0% | 8 / 15 | 0.2191 | 0.2191 |
| launder_lite | +7.2% | 25 / 11 | 0.0277 | 0.0848 |
| light_human_edit | +34.5% | 69 / 2 | 0.0001 | 0.0015 * |
| paraphrase_t5 | +7.7% | 73 / 29 | 0.0001 | 0.0015 * |
| roundtrip_fr | +24.7% | 52 / 4 | 0.0001 | 0.0015 * |
| typo | +4.6% | 39 / 23 | 0.0554 | 0.1108 |
| whitespace_noise | +25.7% | 102 / 13 | 0.0001 | 0.0015 * |
| zero_width | +4.0% | 23 / 9 | 0.0212 | 0.0848 |

### binoculars_lite vs tfidf_logreg

| Condition | Δ accuracy | only-A / only-B correct | p (perm) | p (Holm) |
|---|---|---|---|---|
| calib | +1.8% | 60 / 21 | 0.0001 | 0.0015 * |
| case_noise | -26.9% | 2 / 95 | 0.0001 | 0.0015 * |
| clean | +2.0% | 131 / 49 | 0.0001 | 0.0015 * |
| contraction_expand | +20.8% | 73 / 1 | 0.0001 | 0.0015 * |
| esl_student | +12.4% | 34 / 10 | 0.0003 | 0.0015 * |
| grammar_correct | +3.2% | 91 / 26 | 0.0001 | 0.0015 * |
| homoglyph | -12.4% | 22 / 65 | 0.0001 | 0.0015 * |
| human_edit | -1.4% | 5 / 15 | 0.0417 | 0.0834 |
| launder_lite | +5.2% | 26 / 16 | 0.1603 | 0.1603 |
| light_human_edit | +22.2% | 44 / 1 | 0.0001 | 0.0015 * |
| paraphrase_t5 | +7.4% | 76 / 34 | 0.0004 | 0.0016 * |
| roundtrip_fr | +11.3% | 35 / 13 | 0.0022 | 0.0066 * |
| typo | -14.5% | 17 / 67 | 0.0001 | 0.0015 * |
| whitespace_noise | +11.0% | 55 / 17 | 0.0001 | 0.0015 * |
| zero_width | -20.2% | 12 / 82 | 0.0001 | 0.0015 * |

### deberta_hc3_ft vs fast_detect_gpt

| Condition | Δ accuracy | only-A / only-B correct | p (perm) | p (Holm) |
|---|---|---|---|---|
| calib | -0.6% | 26 / 39 | 0.1357 | 0.2714 |
| case_noise | -9.5% | 0 / 33 | 0.0001 | 0.0015 * |
| clean | -0.5% | 38 / 60 | 0.0387 | 0.1935 |
| contraction_expand | -6.1% | 5 / 26 | 0.0004 | 0.0032 * |
| esl_student | +6.2% | 24 / 12 | 0.0694 | 0.2092 |
| grammar_correct | -1.5% | 48 / 78 | 0.0103 | 0.0618 |
| homoglyph | -22.0% | 3 / 79 | 0.0001 | 0.0015 * |
| human_edit | -4.6% | 16 / 49 | 0.0001 | 0.0015 * |
| launder_lite | +16.5% | 39 / 7 | 0.0001 | 0.0015 * |
| light_human_edit | -4.6% | 4 / 13 | 0.0523 | 0.2092 |
| paraphrase_t5 | +11.1% | 80 / 17 | 0.0001 | 0.0015 * |
| roundtrip_fr | +4.1% | 21 / 13 | 0.2299 | 0.2714 |
| typo | -12.4% | 20 / 63 | 0.0001 | 0.0015 * |
| whitespace_noise | +5.5% | 33 / 14 | 0.0079 | 0.0553 |
| zero_width | -7.8% | 0 / 27 | 0.0001 | 0.0015 * |

### deberta_hc3_ft vs perplexity

| Condition | Δ accuracy | only-A / only-B correct | p (perm) | p (Holm) |
|---|---|---|---|---|
| calib | -0.4% | 20 / 29 | 0.2507 | 1.0000 |
| case_noise | +0.0% | 0 / 0 | 1.0000 | 1.0000 |
| clean | -0.5% | 32 / 51 | 0.0518 | 0.4144 |
| contraction_expand | -5.8% | 5 / 25 | 0.0004 | 0.0048 * |
| esl_student | +5.7% | 20 / 9 | 0.0621 | 0.4144 |
| grammar_correct | +0.0% | 60 / 59 | 1.0000 | 1.0000 |
| homoglyph | +2.6% | 10 / 1 | 0.0107 | 0.1070 |
| human_edit | -2.4% | 20 / 37 | 0.0322 | 0.2898 |
| launder_lite | +12.4% | 29 / 5 | 0.0001 | 0.0015 * |
| light_human_edit | -4.1% | 3 / 11 | 0.0575 | 0.4144 |
| paraphrase_t5 | +10.0% | 68 / 11 | 0.0001 | 0.0015 * |
| roundtrip_fr | +5.2% | 20 / 10 | 0.0994 | 0.4970 |
| typo | +6.1% | 36 / 15 | 0.0054 | 0.0594 |
| whitespace_noise | +9.2% | 43 / 11 | 0.0001 | 0.0015 * |
| zero_width | +0.0% | 0 / 0 | 1.0000 | 1.0000 |

### deberta_hc3_ft vs roberta_openai

| Condition | Δ accuracy | only-A / only-B correct | p (perm) | p (Holm) |
|---|---|---|---|---|
| calib | +1.0% | 50 / 28 | 0.0163 | 0.0652 |
| case_noise | +0.0% | 0 / 0 | 1.0000 | 1.0000 |
| clean | +0.7% | 82 / 52 | 0.0116 | 0.0580 |
| contraction_expand | +8.1% | 44 / 16 | 0.0006 | 0.0042 * |
| esl_student | +21.1% | 46 / 5 | 0.0001 | 0.0015 * |
| grammar_correct | +4.0% | 149 / 69 | 0.0001 | 0.0015 * |
| homoglyph | +3.2% | 11 / 0 | 0.0010 | 0.0060 * |
| human_edit | -1.8% | 28 / 41 | 0.1446 | 0.4338 |
| launder_lite | +24.2% | 54 / 7 | 0.0001 | 0.0015 * |
| light_human_edit | +14.4% | 37 / 9 | 0.0002 | 0.0016 * |
| paraphrase_t5 | +21.1% | 128 / 8 | 0.0001 | 0.0015 * |
| roundtrip_fr | +23.2% | 49 / 4 | 0.0001 | 0.0015 * |
| typo | +11.0% | 39 / 1 | 0.0001 | 0.0015 * |
| whitespace_noise | +31.5% | 111 / 2 | 0.0001 | 0.0015 * |
| zero_width | +0.0% | 0 / 0 | 1.0000 | 1.0000 |

### deberta_hc3_ft vs stylometric_gbm

| Condition | Δ accuracy | only-A / only-B correct | p (perm) | p (Holm) |
|---|---|---|---|---|
| calib | +3.3% | 93 / 21 | 0.0001 | 0.0015 * |
| case_noise | -13.3% | 1 / 47 | 0.0001 | 0.0015 * |
| clean | +3.1% | 172 / 42 | 0.0001 | 0.0015 * |
| contraction_expand | +27.7% | 104 / 8 | 0.0001 | 0.0015 * |
| esl_student | +27.8% | 60 / 6 | 0.0001 | 0.0015 * |
| grammar_correct | +1.8% | 109 / 72 | 0.0073 | 0.0219 * |
| homoglyph | -4.9% | 10 / 27 | 0.0082 | 0.0219 * |
| human_edit | -6.5% | 7 / 54 | 0.0001 | 0.0015 * |
| launder_lite | +21.1% | 47 / 6 | 0.0001 | 0.0015 * |
| light_human_edit | +27.8% | 61 / 7 | 0.0001 | 0.0015 * |
| paraphrase_t5 | +18.8% | 113 / 6 | 0.0001 | 0.0015 * |
| roundtrip_fr | +28.9% | 60 / 4 | 0.0001 | 0.0015 * |
| typo | +2.0% | 33 / 26 | 0.4345 | 0.4345 |
| whitespace_noise | +27.7% | 104 / 8 | 0.0001 | 0.0015 * |
| zero_width | -4.0% | 0 / 14 | 0.0001 | 0.0015 * |

### deberta_hc3_ft vs tfidf_logreg

| Condition | Δ accuracy | only-A / only-B correct | p (perm) | p (Holm) |
|---|---|---|---|---|
| calib | +1.0% | 53 / 31 | 0.0200 | 0.0400 * |
| case_noise | -28.3% | 0 / 98 | 0.0001 | 0.0015 * |
| clean | +1.5% | 114 / 52 | 0.0001 | 0.0015 * |
| contraction_expand | +13.0% | 63 / 18 | 0.0001 | 0.0015 * |
| esl_student | +17.0% | 38 / 5 | 0.0001 | 0.0015 * |
| grammar_correct | -0.0% | 81 / 82 | 1.0000 | 1.0000 |
| homoglyph | -26.0% | 4 / 94 | 0.0001 | 0.0015 * |
| human_edit | -6.9% | 4 / 54 | 0.0001 | 0.0015 * |
| launder_lite | +19.1% | 40 / 3 | 0.0001 | 0.0015 * |
| light_human_edit | +15.5% | 38 / 8 | 0.0001 | 0.0015 * |
| paraphrase_t5 | +18.5% | 108 / 3 | 0.0001 | 0.0015 * |
| roundtrip_fr | +15.5% | 34 / 4 | 0.0001 | 0.0015 * |
| typo | -17.1% | 9 / 68 | 0.0001 | 0.0015 * |
| whitespace_noise | +13.0% | 63 / 18 | 0.0001 | 0.0015 * |
| zero_width | -28.3% | 0 / 98 | 0.0001 | 0.0015 * |

### fast_detect_gpt vs perplexity

| Condition | Δ accuracy | only-A / only-B correct | p (perm) | p (Holm) |
|---|---|---|---|---|
| calib | +0.2% | 27 / 23 | 0.6714 | 1.0000 |
| case_noise | +9.5% | 33 / 0 | 0.0001 | 0.0015 * |
| clean | +0.1% | 38 / 35 | 0.8156 | 1.0000 |
| contraction_expand | +0.3% | 6 / 5 | 1.0000 | 1.0000 |
| esl_student | -0.5% | 17 / 18 | 1.0000 | 1.0000 |
| grammar_correct | +1.5% | 77 / 46 | 0.0071 | 0.0781 |
| homoglyph | +24.6% | 85 / 0 | 0.0001 | 0.0015 * |
| human_edit | +2.2% | 33 / 17 | 0.0323 | 0.3230 |
| launder_lite | -4.1% | 15 / 23 | 0.2561 | 1.0000 |
| light_human_edit | +0.5% | 5 / 4 | 1.0000 | 1.0000 |
| paraphrase_t5 | -1.1% | 44 / 50 | 0.6034 | 1.0000 |
| roundtrip_fr | +1.0% | 19 / 17 | 0.8706 | 1.0000 |
| typo | +18.5% | 72 / 8 | 0.0001 | 0.0015 * |
| whitespace_noise | +3.8% | 35 / 22 | 0.1107 | 0.9962 |
| zero_width | +7.8% | 27 / 0 | 0.0001 | 0.0015 * |

### fast_detect_gpt vs roberta_openai

| Condition | Δ accuracy | only-A / only-B correct | p (perm) | p (Holm) |
|---|---|---|---|---|
| calib | +1.6% | 55 / 20 | 0.0002 | 0.0015 * |
| case_noise | +9.5% | 33 / 0 | 0.0001 | 0.0015 * |
| clean | +1.3% | 89 / 37 | 0.0001 | 0.0015 * |
| contraction_expand | +14.2% | 52 / 3 | 0.0001 | 0.0015 * |
| esl_student | +14.9% | 33 / 4 | 0.0001 | 0.0015 * |
| grammar_correct | +5.5% | 146 / 36 | 0.0001 | 0.0015 * |
| homoglyph | +25.1% | 87 / 0 | 0.0001 | 0.0015 * |
| human_edit | +2.8% | 35 / 15 | 0.0066 | 0.0132 * |
| launder_lite | +7.7% | 28 / 13 | 0.0266 | 0.0266 * |
| light_human_edit | +19.1% | 38 / 1 | 0.0001 | 0.0015 * |
| paraphrase_t5 | +10.0% | 84 / 27 | 0.0001 | 0.0015 * |
| roundtrip_fr | +19.1% | 38 / 1 | 0.0001 | 0.0015 * |
| typo | +23.4% | 81 / 0 | 0.0001 | 0.0015 * |
| whitespace_noise | +26.0% | 93 / 3 | 0.0001 | 0.0015 * |
| zero_width | +7.8% | 27 / 0 | 0.0001 | 0.0015 * |

### fast_detect_gpt vs stylometric_gbm

| Condition | Δ accuracy | only-A / only-B correct | p (perm) | p (Holm) |
|---|---|---|---|---|
| calib | +3.9% | 106 / 21 | 0.0001 | 0.0015 * |
| case_noise | -3.8% | 21 / 34 | 0.1111 | 0.2222 |
| clean | +3.7% | 191 / 39 | 0.0001 | 0.0015 * |
| contraction_expand | +33.8% | 119 / 2 | 0.0001 | 0.0015 * |
| esl_student | +21.6% | 45 / 3 | 0.0001 | 0.0015 * |
| grammar_correct | +3.3% | 123 / 56 | 0.0001 | 0.0015 * |
| homoglyph | +17.1% | 67 / 8 | 0.0001 | 0.0015 * |
| human_edit | -1.9% | 8 / 22 | 0.0195 | 0.0780 |
| launder_lite | +4.6% | 20 / 11 | 0.1484 | 0.2222 |
| light_human_edit | +32.5% | 64 / 1 | 0.0001 | 0.0015 * |
| paraphrase_t5 | +7.7% | 71 / 27 | 0.0002 | 0.0015 * |
| roundtrip_fr | +24.7% | 51 / 3 | 0.0001 | 0.0015 * |
| typo | +14.5% | 64 / 14 | 0.0001 | 0.0015 * |
| whitespace_noise | +22.3% | 88 / 11 | 0.0001 | 0.0015 * |
| zero_width | +3.8% | 25 / 12 | 0.0450 | 0.1350 |

### fast_detect_gpt vs tfidf_logreg

| Condition | Δ accuracy | only-A / only-B correct | p (perm) | p (Holm) |
|---|---|---|---|---|
| calib | +1.6% | 59 / 24 | 0.0003 | 0.0027 * |
| case_noise | -18.8% | 12 / 77 | 0.0001 | 0.0015 * |
| clean | +2.0% | 126 / 42 | 0.0001 | 0.0015 * |
| contraction_expand | +19.1% | 70 / 4 | 0.0001 | 0.0015 * |
| esl_student | +10.8% | 36 / 15 | 0.0042 | 0.0252 * |
| grammar_correct | +1.4% | 89 / 60 | 0.0185 | 0.0740 |
| homoglyph | -4.0% | 36 / 50 | 0.1605 | 0.3210 |
| human_edit | -2.4% | 5 / 22 | 0.0021 | 0.0168 * |
| launder_lite | +2.6% | 19 / 14 | 0.4921 | 0.4921 |
| light_human_edit | +20.1% | 43 / 4 | 0.0001 | 0.0015 * |
| paraphrase_t5 | +7.4% | 83 / 41 | 0.0001 | 0.0015 * |
| roundtrip_fr | +11.3% | 37 / 15 | 0.0027 | 0.0189 * |
| typo | -4.6% | 34 / 50 | 0.0997 | 0.2991 |
| whitespace_noise | +7.5% | 58 / 32 | 0.0082 | 0.0410 * |
| zero_width | -20.5% | 10 / 81 | 0.0001 | 0.0015 * |

### perplexity vs roberta_openai

| Condition | Δ accuracy | only-A / only-B correct | p (perm) | p (Holm) |
|---|---|---|---|---|
| calib | +1.4% | 46 / 15 | 0.0003 | 0.0018 * |
| case_noise | +0.0% | 0 / 0 | 1.0000 | 1.0000 |
| clean | +1.2% | 86 / 37 | 0.0001 | 0.0015 * |
| contraction_expand | +13.9% | 52 / 4 | 0.0001 | 0.0015 * |
| esl_student | +15.5% | 35 / 5 | 0.0001 | 0.0015 * |
| grammar_correct | +3.9% | 144 / 65 | 0.0001 | 0.0015 * |
| homoglyph | +0.6% | 2 / 0 | 0.4991 | 1.0000 |
| human_edit | +0.6% | 34 / 30 | 0.7026 | 1.0000 |
| launder_lite | +11.9% | 33 / 10 | 0.0009 | 0.0045 * |
| light_human_edit | +18.6% | 39 / 3 | 0.0001 | 0.0015 * |
| paraphrase_t5 | +11.1% | 88 / 25 | 0.0001 | 0.0015 * |
| roundtrip_fr | +18.0% | 40 / 5 | 0.0001 | 0.0015 * |
| typo | +4.9% | 18 / 1 | 0.0001 | 0.0015 * |
| whitespace_noise | +22.3% | 81 / 4 | 0.0001 | 0.0015 * |
| zero_width | +0.0% | 0 / 0 | 1.0000 | 1.0000 |

### perplexity vs stylometric_gbm

| Condition | Δ accuracy | only-A / only-B correct | p (perm) | p (Holm) |
|---|---|---|---|---|
| calib | +3.7% | 101 / 20 | 0.0001 | 0.0015 * |
| case_noise | -13.3% | 1 / 47 | 0.0001 | 0.0015 * |
| clean | +3.6% | 193 / 44 | 0.0001 | 0.0015 * |
| contraction_expand | +33.5% | 120 / 4 | 0.0001 | 0.0015 * |
| esl_student | +22.2% | 50 / 7 | 0.0001 | 0.0015 * |
| grammar_correct | +1.8% | 123 / 87 | 0.0157 | 0.0315 * |
| homoglyph | -7.5% | 2 / 28 | 0.0001 | 0.0015 * |
| human_edit | -4.2% | 8 / 38 | 0.0001 | 0.0015 * |
| launder_lite | +8.8% | 28 / 11 | 0.0105 | 0.0315 * |
| light_human_edit | +32.0% | 66 / 4 | 0.0001 | 0.0015 * |
| paraphrase_t5 | +8.8% | 68 / 18 | 0.0001 | 0.0015 * |
| roundtrip_fr | +23.7% | 51 / 5 | 0.0001 | 0.0015 * |
| typo | -4.0% | 13 / 27 | 0.0372 | 0.0372 * |
| whitespace_noise | +18.5% | 81 / 17 | 0.0001 | 0.0015 * |
| zero_width | -4.0% | 0 / 14 | 0.0001 | 0.0015 * |

### perplexity vs tfidf_logreg

| Condition | Δ accuracy | only-A / only-B correct | p (perm) | p (Holm) |
|---|---|---|---|---|
| calib | +1.4% | 54 / 23 | 0.0006 | 0.0036 * |
| case_noise | -28.3% | 0 / 98 | 0.0001 | 0.0015 * |
| clean | +1.9% | 127 / 46 | 0.0001 | 0.0015 * |
| contraction_expand | +18.8% | 69 / 4 | 0.0001 | 0.0015 * |
| esl_student | +11.3% | 34 / 12 | 0.0009 | 0.0045 * |
| grammar_correct | -0.1% | 89 / 91 | 0.9415 | 0.9415 |
| homoglyph | -28.6% | 1 / 100 | 0.0001 | 0.0015 * |
| human_edit | -4.6% | 5 / 38 | 0.0001 | 0.0015 * |
| launder_lite | +6.7% | 32 / 19 | 0.0938 | 0.2814 |
| light_human_edit | +19.6% | 42 / 4 | 0.0001 | 0.0015 * |
| paraphrase_t5 | +8.4% | 70 / 22 | 0.0001 | 0.0015 * |
| roundtrip_fr | +10.3% | 32 / 12 | 0.0046 | 0.0184 * |
| typo | -23.1% | 9 / 89 | 0.0001 | 0.0015 * |
| whitespace_noise | +3.8% | 50 / 37 | 0.2012 | 0.4024 |
| zero_width | -28.3% | 0 / 98 | 0.0001 | 0.0015 * |

### roberta_openai vs stylometric_gbm

| Condition | Δ accuracy | only-A / only-B correct | p (perm) | p (Holm) |
|---|---|---|---|---|
| calib | +2.3% | 79 / 29 | 0.0001 | 0.0015 * |
| case_noise | -13.3% | 1 / 47 | 0.0001 | 0.0015 * |
| clean | +2.4% | 147 / 47 | 0.0001 | 0.0015 * |
| contraction_expand | +19.7% | 84 / 16 | 0.0001 | 0.0015 * |
| esl_student | +6.7% | 24 / 11 | 0.0435 | 0.2175 |
| grammar_correct | -2.1% | 80 / 123 | 0.0025 | 0.0150 * |
| homoglyph | -8.1% | 0 / 28 | 0.0001 | 0.0015 * |
| human_edit | -4.7% | 5 / 39 | 0.0001 | 0.0015 * |
| launder_lite | -3.1% | 15 / 21 | 0.3966 | 0.4568 |
| light_human_edit | +13.4% | 34 / 8 | 0.0001 | 0.0015 * |
| paraphrase_t5 | -2.3% | 43 / 56 | 0.2284 | 0.4568 |
| roundtrip_fr | +5.7% | 22 / 11 | 0.0795 | 0.3180 |
| typo | -9.0% | 1 / 32 | 0.0001 | 0.0015 * |
| whitespace_noise | -3.8% | 24 / 37 | 0.1273 | 0.3819 |
| zero_width | -4.0% | 0 / 14 | 0.0001 | 0.0015 * |

### roberta_openai vs tfidf_logreg

| Condition | Δ accuracy | only-A / only-B correct | p (perm) | p (Holm) |
|---|---|---|---|---|
| calib | +0.0% | 41 / 41 | 1.0000 | 1.0000 |
| case_noise | -28.3% | 0 / 98 | 0.0001 | 0.0015 * |
| clean | +0.8% | 103 / 71 | 0.0195 | 0.1560 |
| contraction_expand | +4.9% | 50 / 33 | 0.0826 | 0.4956 |
| esl_student | -4.1% | 22 / 30 | 0.3326 | 0.9977 |
| grammar_correct | -4.0% | 60 / 141 | 0.0001 | 0.0015 * |
| homoglyph | -29.2% | 0 / 101 | 0.0001 | 0.0015 * |
| human_edit | -5.1% | 5 / 42 | 0.0001 | 0.0015 * |
| launder_lite | -5.2% | 18 / 28 | 0.1825 | 0.7334 |
| light_human_edit | +1.0% | 25 / 23 | 0.8852 | 1.0000 |
| paraphrase_t5 | -2.6% | 40 / 55 | 0.1467 | 0.7334 |
| roundtrip_fr | -7.7% | 21 / 36 | 0.0611 | 0.4277 |
| typo | -28.0% | 0 / 97 | 0.0001 | 0.0015 * |
| whitespace_noise | -18.5% | 18 / 82 | 0.0001 | 0.0015 * |
| zero_width | -28.3% | 0 / 98 | 0.0001 | 0.0015 * |

### stylometric_gbm vs tfidf_logreg

| Condition | Δ accuracy | only-A / only-B correct | p (perm) | p (Holm) |
|---|---|---|---|---|
| calib | -2.3% | 28 / 78 | 0.0001 | 0.0015 * |
| case_noise | -15.0% | 24 / 76 | 0.0001 | 0.0015 * |
| clean | -1.6% | 65 / 133 | 0.0001 | 0.0015 * |
| contraction_expand | -14.7% | 23 / 74 | 0.0001 | 0.0015 * |
| esl_student | -10.8% | 15 / 36 | 0.0056 | 0.0224 * |
| grammar_correct | -1.9% | 49 / 87 | 0.0023 | 0.0138 * |
| homoglyph | -21.1% | 14 / 87 | 0.0001 | 0.0015 * |
| human_edit | -0.4% | 5 / 8 | 0.5868 | 1.0000 |
| launder_lite | -2.1% | 18 / 22 | 0.6326 | 1.0000 |
| light_human_edit | -12.4% | 17 / 41 | 0.0028 | 0.0140 * |
| paraphrase_t5 | -0.4% | 31 / 33 | 0.8980 | 1.0000 |
| roundtrip_fr | -13.4% | 12 / 38 | 0.0003 | 0.0021 * |
| typo | -19.1% | 17 / 83 | 0.0001 | 0.0015 * |
| whitespace_noise | -14.7% | 25 / 76 | 0.0001 | 0.0015 * |
| zero_width | -24.3% | 9 / 93 | 0.0001 | 0.0015 * |

