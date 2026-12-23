# STRESS-Test Reliability Summary

> **Interpretation note.** Thresholds are calibrated at 1% FPR on a held-out `calib` split that shares no document with the evaluation records (see `stress_test/data/splits.py`, rule 5). Remaining caveats: machine text comes from a single generator family (HC3), TPR is measured on a small machine-text pool, and automated semantic similarity has not yet been validated with human annotations.

| Detector | Clean TPR | RS | WCP | FAR (worst) | HCI |
|---|---|---|---|---|---|
| deberta_hc3_ft | 83.3% | 0.666 | 62.9% | 7.6% | -0.013 |
| perplexity | 95.7% | 0.509 | 38.1% | 5.3% | 0.025 |
| binoculars_lite | 99.0% | 0.576 | 35.1% | 4.3% | 0.077 |
| fast_detect_gpt | 94.7% | 0.622 | 29.9% | 5.1% | 0.000 |
| tfidf_logreg | 54.5% | 0.903 | 24.7% | 1.5% | -0.026 |
| roberta_openai | 66.0% | 0.410 | 23.7% | 9.6% | -0.029 |
| stylometric_gbm | 25.8% | 0.872 | 20.6% | 1.1% | 0.000 |

## Reliability Card — tfidf_logreg

*Operating point: threshold calibrated once at 1% FPR on clean human text (never re-tuned).*

| Axis | Value | Meaning |
|---|---|---|
| Clean TPR @ 1% FPR | 54.5% | sensitivity on the clean evaluation records |
| Robustness Score (RS) | 0.903 | mean retained performance across transforms |
| Transformation Stability (TS) | 0.756 | 1 = uniform across transforms, low = fragile |
| Worst-Case Perf (WCP) | 24.7% | minimum observed TPR, on `launder_lite` |
| False-Accusation Rate, clean | 1.0% | FPR on clean human text |
| False-Accusation Rate, worst | 1.5% | maximum observed human-text FPR, on `paraphrase_t5` |
| Hardness Collapse (HCI) | -0.026 | larger = stronger collapse; negative = higher hard-bin accuracy |
| ECE clean → shifted | n/a → n/a | is confidence still meaningful under shift? |
| Quality-Adjusted Evasion | 58.5% | evasion among transforms passing the automated similarity filter |

## Reliability Card — stylometric_gbm

*Operating point: threshold calibrated once at 1% FPR on clean human text (never re-tuned).*

| Axis | Value | Meaning |
|---|---|---|
| Clean TPR @ 1% FPR | 25.8% | sensitivity on the clean evaluation records |
| Robustness Score (RS) | 0.872 | mean retained performance across transforms |
| Transformation Stability (TS) | 0.719 | 1 = uniform across transforms, low = fragile |
| Worst-Case Perf (WCP) | 20.6% | minimum observed TPR, on `launder_lite` |
| False-Accusation Rate, clean | 1.2% | FPR on clean human text |
| False-Accusation Rate, worst | 1.1% | maximum observed human-text FPR, on `human_edit` |
| Hardness Collapse (HCI) | 0.000 | larger = stronger collapse; negative = higher hard-bin accuracy |
| ECE clean → shifted | n/a → n/a | is confidence still meaningful under shift? |
| Quality-Adjusted Evasion | 76.4% | evasion among transforms passing the automated similarity filter |

## Reliability Card — perplexity

*Operating point: threshold calibrated once at 1% FPR on clean human text (never re-tuned).*

| Axis | Value | Meaning |
|---|---|---|
| Clean TPR @ 1% FPR | 95.7% | sensitivity on the clean evaluation records |
| Robustness Score (RS) | 0.509 | mean retained performance across transforms |
| Transformation Stability (TS) | 0.253 | 1 = uniform across transforms, low = fragile |
| Worst-Case Perf (WCP) | 38.1% | minimum observed TPR, on `launder_lite` |
| False-Accusation Rate, clean | 1.1% | FPR on clean human text |
| False-Accusation Rate, worst | 5.3% | maximum observed human-text FPR, on `human_edit` |
| Hardness Collapse (HCI) | 0.025 | larger = stronger collapse; negative = higher hard-bin accuracy |
| ECE clean → shifted | n/a → n/a | is confidence still meaningful under shift? |
| Quality-Adjusted Evasion | 30.7% | evasion among transforms passing the automated similarity filter |

## Reliability Card — fast_detect_gpt

*Operating point: threshold calibrated once at 1% FPR on clean human text (never re-tuned).*

| Axis | Value | Meaning |
|---|---|---|
| Clean TPR @ 1% FPR | 94.7% | sensitivity on the clean evaluation records |
| Robustness Score (RS) | 0.622 | mean retained performance across transforms |
| Transformation Stability (TS) | 0.549 | 1 = uniform across transforms, low = fragile |
| Worst-Case Perf (WCP) | 29.9% | minimum observed TPR, on `launder_lite` |
| False-Accusation Rate, clean | 1.0% | FPR on clean human text |
| False-Accusation Rate, worst | 5.1% | maximum observed human-text FPR, on `paraphrase_t5` |
| Hardness Collapse (HCI) | 0.000 | larger = stronger collapse; negative = higher hard-bin accuracy |
| ECE clean → shifted | n/a → n/a | is confidence still meaningful under shift? |
| Quality-Adjusted Evasion | 31.8% | evasion among transforms passing the automated similarity filter |

## Reliability Card — binoculars_lite

*Operating point: threshold calibrated once at 1% FPR on clean human text (never re-tuned).*

| Axis | Value | Meaning |
|---|---|---|
| Clean TPR @ 1% FPR | 99.0% | sensitivity on the clean evaluation records |
| Robustness Score (RS) | 0.576 | mean retained performance across transforms |
| Transformation Stability (TS) | 0.436 | 1 = uniform across transforms, low = fragile |
| Worst-Case Perf (WCP) | 35.1% | minimum observed TPR, on `launder_lite` |
| False-Accusation Rate, clean | 1.2% | FPR on clean human text |
| False-Accusation Rate, worst | 4.3% | maximum observed human-text FPR, on `paraphrase_t5` |
| Hardness Collapse (HCI) | 0.077 | larger = stronger collapse; negative = higher hard-bin accuracy |
| ECE clean → shifted | n/a → n/a | is confidence still meaningful under shift? |
| Quality-Adjusted Evasion | 28.8% | evasion among transforms passing the automated similarity filter |

## Reliability Card — roberta_openai

*Operating point: threshold calibrated once at 1% FPR on clean human text (never re-tuned).*

| Axis | Value | Meaning |
|---|---|---|
| Clean TPR @ 1% FPR | 66.0% | sensitivity on the clean evaluation records |
| Robustness Score (RS) | 0.410 | mean retained performance across transforms |
| Transformation Stability (TS) | 0.152 | 1 = uniform across transforms, low = fragile |
| Worst-Case Perf (WCP) | 23.7% | minimum observed TPR, on `launder_lite` |
| False-Accusation Rate, clean | 0.8% | FPR on clean human text |
| False-Accusation Rate, worst | 9.6% | maximum observed human-text FPR, on `paraphrase_t5` |
| Hardness Collapse (HCI) | -0.029 | larger = stronger collapse; negative = higher hard-bin accuracy |
| ECE clean → shifted | n/a → n/a | is confidence still meaningful under shift? |
| Quality-Adjusted Evasion | 60.4% | evasion among transforms passing the automated similarity filter |

## Reliability Card — deberta_hc3_ft

*Operating point: threshold calibrated once at 1% FPR on clean human text (never re-tuned).*

| Axis | Value | Meaning |
|---|---|---|
| Clean TPR @ 1% FPR | 83.3% | sensitivity on the clean evaluation records |
| Robustness Score (RS) | 0.666 | mean retained performance across transforms |
| Transformation Stability (TS) | 0.370 | 1 = uniform across transforms, low = fragile |
| Worst-Case Perf (WCP) | 62.9% | minimum observed TPR, on `launder_lite` |
| False-Accusation Rate, clean | 0.9% | FPR on clean human text |
| False-Accusation Rate, worst | 7.6% | maximum observed human-text FPR, on `human_edit` |
| Hardness Collapse (HCI) | -0.013 | larger = stronger collapse; negative = higher hard-bin accuracy |
| ECE clean → shifted | n/a → n/a | is confidence still meaningful under shift? |
| Quality-Adjusted Evasion | 20.9% | evasion among transforms passing the automated similarity filter |

## Quality-Adjusted Evasion (machine class, semsim >= 0.85)

| Detector | Condition | Raw evasion | QAES | Valid fraction | n |
|---|---|---|---|---|---|
| tfidf_logreg | esl_student | 53.6% | 53.8% | 93.8% | 97 |
| tfidf_logreg | grammar_correct | 44.5% | 44.5% | 100.0% | 173 |
| tfidf_logreg | launder_lite | 75.3% | 73.4% | 81.4% | 97 |
| tfidf_logreg | light_human_edit | 47.4% | 47.4% | 100.0% | 97 |
| tfidf_logreg | paraphrase_t5 | 77.5% | 78.2% | 95.4% | 173 |
| tfidf_logreg | roundtrip_fr | 52.6% | 53.8% | 93.8% | 97 |
| stylometric_gbm | esl_student | 74.2% | 75.8% | 93.8% | 97 |
| stylometric_gbm | grammar_correct | 68.8% | 68.8% | 100.0% | 173 |
| stylometric_gbm | launder_lite | 79.4% | 79.7% | 81.4% | 97 |
| stylometric_gbm | light_human_edit | 72.2% | 72.2% | 100.0% | 97 |
| stylometric_gbm | paraphrase_t5 | 82.1% | 81.8% | 95.4% | 173 |
| stylometric_gbm | roundtrip_fr | 78.4% | 80.2% | 93.8% | 97 |
| perplexity | esl_student | 28.9% | 29.7% | 93.8% | 97 |
| perplexity | grammar_correct | 5.8% | 5.8% | 100.0% | 173 |
| perplexity | launder_lite | 61.9% | 59.5% | 81.4% | 97 |
| perplexity | light_human_edit | 7.2% | 7.2% | 100.0% | 97 |
| perplexity | paraphrase_t5 | 51.4% | 51.5% | 95.4% | 173 |
| perplexity | roundtrip_fr | 30.9% | 30.8% | 93.8% | 97 |
| fast_detect_gpt | esl_student | 32.0% | 31.9% | 93.8% | 97 |
| fast_detect_gpt | grammar_correct | 7.5% | 7.5% | 100.0% | 173 |
| fast_detect_gpt | launder_lite | 70.1% | 68.4% | 81.4% | 97 |
| fast_detect_gpt | light_human_edit | 7.2% | 7.2% | 100.0% | 97 |
| fast_detect_gpt | paraphrase_t5 | 45.1% | 46.1% | 95.4% | 173 |
| fast_detect_gpt | roundtrip_fr | 29.9% | 29.7% | 93.8% | 97 |
| binoculars_lite | esl_student | 27.8% | 27.5% | 93.8% | 97 |
| binoculars_lite | grammar_correct | 2.9% | 2.9% | 100.0% | 173 |
| binoculars_lite | launder_lite | 64.9% | 64.6% | 81.4% | 97 |
| binoculars_lite | light_human_edit | 2.1% | 2.1% | 100.0% | 97 |
| binoculars_lite | paraphrase_t5 | 46.8% | 47.3% | 95.4% | 173 |
| binoculars_lite | roundtrip_fr | 28.9% | 28.6% | 93.8% | 97 |
| roberta_openai | esl_student | 60.8% | 60.4% | 93.8% | 97 |
| roberta_openai | grammar_correct | 43.9% | 43.9% | 100.0% | 173 |
| roberta_openai | launder_lite | 76.3% | 75.9% | 81.4% | 97 |
| roberta_openai | light_human_edit | 45.4% | 45.4% | 100.0% | 97 |
| roberta_openai | paraphrase_t5 | 67.6% | 68.5% | 95.4% | 173 |
| roberta_openai | roundtrip_fr | 68.0% | 68.1% | 93.8% | 97 |
| deberta_hc3_ft | esl_student | 18.6% | 18.7% | 93.8% | 97 |
| deberta_hc3_ft | grammar_correct | 17.9% | 17.9% | 100.0% | 173 |
| deberta_hc3_ft | launder_lite | 37.1% | 32.9% | 81.4% | 97 |
| deberta_hc3_ft | light_human_edit | 15.5% | 15.5% | 100.0% | 97 |
| deberta_hc3_ft | paraphrase_t5 | 18.5% | 18.2% | 95.4% | 173 |
| deberta_hc3_ft | roundtrip_fr | 21.6% | 22.0% | 93.8% | 97 |
