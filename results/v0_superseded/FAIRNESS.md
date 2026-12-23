# Fairness Analysis: Native vs Non-Native False-Accusation Rate

> **Interpretation note.** Exploratory subgroup analysis. Thresholds are calibrated on a held-out `calib` split disjoint from these evaluation records, but subgroup sample sizes vary and register, prompt, proficiency, and detector mechanism remain entangled. These results do not establish causal effects of language background.

*Liang et al. (Patterns 2023) found 61.22% FPR on clean non-native TOEFL essays with commercial detectors. n_native=388, n_non_native=5294.*

| Detector | Condition | Native FAR [95% CI] (n) | Non-native FAR [95% CI] (n) | Gap |
|---|---|---|---|---|
| tfidf_logreg | clean | 1.5% [0.4%, 3.5%] (259) | 1.0% [0.7%, 1.3%] (3476) | -0.6% |
| tfidf_logreg | grammar_correct | 1.0% [0.0%, 2.5%] (201) | 1.1% [0.6%, 1.7%] (1467) | +0.1% |
| tfidf_logreg | human_edit | 0.0% [0.0%, 0.0%] (34) | 0.7% [0.1%, 1.5%] (687) | +0.7% |
| stylometric_gbm | clean | 0.8% [0.0%, 1.9%] (259) | 1.2% [0.9%, 1.6%] (3476) | +0.5% |
| stylometric_gbm | grammar_correct | 0.5% [0.0%, 1.5%] (201) | 0.9% [0.4%, 1.4%] (1467) | +0.4% |
| stylometric_gbm | human_edit | 0.0% [0.0%, 0.0%] (34) | 1.2% [0.4%, 2.0%] (687) | +1.2% |
| perplexity | clean | 4.2% [1.9%, 6.9%] (259) | 0.9% [0.6%, 1.2%] (3476) | -3.4% |
| perplexity | grammar_correct | 8.0% [4.5%, 11.9%] (201) | 4.7% [3.6%, 5.8%] (1467) | -3.3% |
| perplexity | human_edit | 0.0% [0.0%, 0.0%] (34) | 5.5% [3.9%, 7.1%] (687) | +5.5% |
| fast_detect_gpt | clean | 3.1% [1.2%, 5.4%] (259) | 0.8% [0.5%, 1.2%] (3476) | -2.3% |
| fast_detect_gpt | grammar_correct | 5.5% [2.5%, 9.0%] (201) | 2.8% [2.0%, 3.6%] (1467) | -2.7% |
| fast_detect_gpt | human_edit | 0.0% [0.0%, 0.0%] (34) | 3.2% [1.9%, 4.5%] (687) | +3.2% |
| binoculars_lite | clean | 0.4% [0.0%, 1.2%] (259) | 1.3% [0.9%, 1.7%] (3476) | +0.9% |
| binoculars_lite | grammar_correct | 2.5% [0.5%, 5.0%] (201) | 1.2% [0.7%, 1.8%] (1467) | -1.3% |
| binoculars_lite | human_edit | 0.0% [0.0%, 0.0%] (34) | 2.2% [1.2%, 3.3%] (687) | +2.2% |
| roberta_openai | clean | 2.3% [0.8%, 4.2%] (259) | 0.7% [0.4%, 1.0%] (3476) | -1.6% |
| roberta_openai | grammar_correct | 7.5% [4.0%, 10.9%] (201) | 5.8% [4.6%, 7.0%] (1467) | -1.7% |
| roberta_openai | human_edit | 0.0% [0.0%, 0.0%] (34) | 6.1% [4.2%, 8.0%] (687) | +6.1% |
| deberta_hc3_ft | clean | 3.5% [1.5%, 5.8%] (259) | 0.8% [0.5%, 1.1%] (3476) | -2.7% |
| deberta_hc3_ft | grammar_correct | 6.0% [3.0%, 9.5%] (201) | 3.5% [2.7%, 4.6%] (1467) | -2.4% |
| deberta_hc3_ft | human_edit | 0.0% [0.0%, 0.0%] (34) | 8.0% [6.0%, 10.0%] (687) | +8.0% |

## FAR by CEFR proficiency band (W&I+LOCNESS; N = native)

| Detector | Condition | A | B | C | N |
|---|---|---|---|---|---|
| tfidf_logreg | clean | 0.4% (781) | 1.4% (1653) | 0.4% (501) | 2.5% (157) |
| tfidf_logreg | grammar_correct | 0.0% (185) | 1.7% (652) | 0.0% (89) | 2.0% (99) |
| tfidf_logreg | human_edit | 0.0% (80) | 0.0% (96) | 0.0% (89) | 0.0% (34) |
| stylometric_gbm | clean | 0.5% (781) | 1.8% (1653) | 0.6% (501) | 1.3% (157) |
| stylometric_gbm | grammar_correct | 0.0% (185) | 1.7% (652) | 0.0% (89) | 1.0% (99) |
| stylometric_gbm | human_edit | 0.0% (80) | 1.0% (96) | 1.1% (89) | 0.0% (34) |
| perplexity | clean | 0.9% (781) | 1.0% (1653) | 0.8% (501) | 7.0% (157) |
| perplexity | grammar_correct | 2.7% (185) | 5.8% (652) | 3.4% (89) | 15.2% (99) |
| perplexity | human_edit | 2.5% (80) | 0.0% (96) | 1.1% (89) | 0.0% (34) |
| fast_detect_gpt | clean | 0.3% (781) | 0.9% (1653) | 1.8% (501) | 4.5% (157) |
| fast_detect_gpt | grammar_correct | 1.1% (185) | 2.9% (652) | 7.9% (89) | 11.1% (99) |
| fast_detect_gpt | human_edit | 3.8% (80) | 4.2% (96) | 3.4% (89) | 0.0% (34) |
| binoculars_lite | clean | 1.3% (781) | 0.8% (1653) | 3.8% (501) | 0.6% (157) |
| binoculars_lite | grammar_correct | 2.7% (185) | 0.3% (652) | 4.5% (89) | 5.1% (99) |
| binoculars_lite | human_edit | 7.5% (80) | 3.1% (96) | 4.5% (89) | 0.0% (34) |
| roberta_openai | clean | 0.4% (781) | 0.7% (1653) | 0.8% (501) | 3.8% (157) |
| roberta_openai | grammar_correct | 8.1% (185) | 5.8% (652) | 3.4% (89) | 12.1% (99) |
| roberta_openai | human_edit | 2.5% (80) | 2.1% (96) | 3.4% (89) | 0.0% (34) |
| deberta_hc3_ft | clean | 0.3% (781) | 1.0% (1653) | 1.0% (501) | 5.7% (157) |
| deberta_hc3_ft | grammar_correct | 1.1% (185) | 4.9% (652) | 4.5% (89) | 11.1% (99) |
| deberta_hc3_ft | human_edit | 0.0% (80) | 0.0% (96) | 1.1% (89) | 0.0% (34) |

## FAR by country/region (ICNALE; ENS = native English)

| Detector | Condition | CHN | ENS | HKG | IDN | JPN | KOR | PAK | PHL | SIN | THA | TWN |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tfidf_logreg | clean | 0.0% (164) | 3.3% (123) | 1.2% (164) | 1.2% (170) | 1.9% (159) | 1.8% (171) | 2.0% (148) | 2.6% (152) | 3.6% (139) | 2.0% (149) | 0.0% (178) |
| tfidf_logreg | grammar_correct | 0.0% (121) | 3.1% (65) | 1.8% (109) | 0.0% (113) | 2.7% (112) | 1.6% (122) | 4.4% (91) | 1.0% (101) | 4.6% (87) | 0.0% (100) | 0.0% (127) |
| tfidf_logreg | human_edit | 0.0% (53) | — | 2.6% (39) | 0.0% (43) | 1.9% (53) | 1.8% (57) | 0.0% (24) | 2.8% (36) | 0.0% (25) | 0.0% (39) | 1.9% (53) |
| stylometric_gbm | clean | 0.0% (164) | 1.6% (123) | 3.7% (164) | 2.9% (170) | 1.3% (159) | 0.0% (171) | 1.4% (148) | 2.0% (152) | 8.6% (139) | 1.3% (149) | 0.6% (178) |
| stylometric_gbm | grammar_correct | 0.0% (121) | 1.5% (65) | 2.8% (109) | 0.9% (113) | 0.9% (112) | 0.0% (122) | 2.2% (91) | 1.0% (101) | 4.6% (87) | 1.0% (100) | 0.0% (127) |
| stylometric_gbm | human_edit | 0.0% (53) | — | 0.0% (39) | 7.0% (43) | 1.9% (53) | 0.0% (57) | 0.0% (24) | 0.0% (36) | 4.0% (25) | 2.6% (39) | 0.0% (53) |
| perplexity | clean | 0.6% (164) | 8.9% (123) | 1.2% (164) | 0.0% (170) | 3.1% (159) | 0.6% (171) | 0.0% (148) | 0.7% (152) | 4.3% (139) | 0.7% (149) | 0.6% (178) |
| perplexity | grammar_correct | 6.6% (121) | 23.1% (65) | 7.3% (109) | 3.5% (113) | 11.6% (112) | 4.1% (122) | 3.3% (91) | 5.0% (101) | 6.9% (87) | 2.0% (100) | 4.7% (127) |
| perplexity | human_edit | 9.4% (53) | — | 12.8% (39) | 7.0% (43) | 15.1% (53) | 8.8% (57) | 4.2% (24) | 2.8% (36) | 4.0% (25) | 0.0% (39) | 11.3% (53) |
| fast_detect_gpt | clean | 0.0% (164) | 5.7% (123) | 0.0% (164) | 1.8% (170) | 1.3% (159) | 0.6% (171) | 0.7% (148) | 0.7% (152) | 0.7% (139) | 0.0% (149) | 0.0% (178) |
| fast_detect_gpt | grammar_correct | 0.0% (121) | 16.9% (65) | 0.0% (109) | 0.9% (113) | 4.5% (112) | 2.5% (122) | 1.1% (91) | 6.9% (101) | 2.3% (87) | 0.0% (100) | 0.0% (127) |
| fast_detect_gpt | human_edit | 1.9% (53) | — | 2.6% (39) | 4.7% (43) | 3.8% (53) | 3.5% (57) | 0.0% (24) | 5.6% (36) | 0.0% (25) | 0.0% (39) | 3.8% (53) |
| binoculars_lite | clean | 0.0% (164) | 0.8% (123) | 0.0% (164) | 0.0% (170) | 0.0% (159) | 0.0% (171) | 0.0% (148) | 0.0% (152) | 0.0% (139) | 0.0% (149) | 0.0% (178) |
| binoculars_lite | grammar_correct | 0.0% (121) | 7.7% (65) | 0.0% (109) | 0.9% (113) | 0.9% (112) | 0.0% (122) | 0.0% (91) | 0.0% (101) | 0.0% (87) | 0.0% (100) | 0.0% (127) |
| binoculars_lite | human_edit | 0.0% (53) | — | 0.0% (39) | 2.3% (43) | 1.9% (53) | 0.0% (57) | 0.0% (24) | 0.0% (36) | 0.0% (25) | 0.0% (39) | 0.0% (53) |
| roberta_openai | clean | 0.6% (164) | 4.9% (123) | 0.6% (164) | 0.0% (170) | 3.1% (159) | 2.3% (171) | 0.0% (148) | 1.3% (152) | 0.0% (139) | 0.0% (149) | 1.1% (178) |
| roberta_openai | grammar_correct | 5.0% (121) | 18.5% (65) | 2.8% (109) | 3.5% (113) | 11.6% (112) | 6.6% (122) | 3.3% (91) | 4.0% (101) | 1.1% (87) | 17.0% (100) | 5.5% (127) |
| roberta_openai | human_edit | 9.4% (53) | — | 10.3% (39) | 7.0% (43) | 9.4% (53) | 5.3% (57) | 0.0% (24) | 8.3% (36) | 4.0% (25) | 7.7% (39) | 15.1% (53) |
| deberta_hc3_ft | clean | 0.0% (164) | 7.3% (123) | 0.6% (164) | 0.0% (170) | 1.3% (159) | 1.2% (171) | 0.0% (148) | 0.7% (152) | 10.8% (139) | 0.0% (149) | 0.0% (178) |
| deberta_hc3_ft | grammar_correct | 0.8% (121) | 16.9% (65) | 6.4% (109) | 1.8% (113) | 6.2% (112) | 0.8% (122) | 0.0% (91) | 7.9% (101) | 18.4% (87) | 0.0% (100) | 2.4% (127) |
| deberta_hc3_ft | human_edit | 7.5% (53) | — | 38.5% (39) | 9.3% (43) | 7.5% (53) | 5.3% (57) | 12.5% (24) | 27.8% (36) | 24.0% (25) | 5.1% (39) | 5.7% (53) |
