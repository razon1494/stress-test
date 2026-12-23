# Hardness-Aware Evaluation

*393 test examples with paraphrase-similarity signal (others lack semantic_consistency and are excluded). Hardness weights fit once per detector on `paraphrase_t5`, then frozen and reused below.*

| Detector | Condition | HCI | Acc by hardness quintile (easy -> hard) |
|---|---|---|---|
| binoculars_lite | clean | 0.000 | 99% -> 97% -> 100% -> 100% -> 99% |
| binoculars_lite | paraphrase_t5 | 0.077 | 99% -> 94% -> 96% -> 99% -> 91% |
| deberta_hc3_ft | clean | -0.013 | 99% -> 100% -> 100% -> 100% -> 100% |
| deberta_hc3_ft | paraphrase_t5 | -0.013 | 97% -> 100% -> 100% -> 100% -> 99% |
| fast_detect_gpt | clean | -0.026 | 97% -> 100% -> 99% -> 100% -> 100% |
| fast_detect_gpt | paraphrase_t5 | 0.000 | 95% -> 97% -> 92% -> 95% -> 95% |
| perplexity | clean | -0.013 | 99% -> 100% -> 99% -> 100% -> 100% |
| perplexity | paraphrase_t5 | 0.025 | 100% -> 100% -> 99% -> 100% -> 97% |
| roberta_openai | clean | 0.000 | 100% -> 100% -> 100% -> 100% -> 100% |
| roberta_openai | paraphrase_t5 | -0.029 | 87% -> 96% -> 87% -> 91% -> 90% |
| stylometric_gbm | clean | 0.000 | 100% -> 99% -> 100% -> 100% -> 100% |
| stylometric_gbm | paraphrase_t5 | 0.000 | 100% -> 100% -> 100% -> 100% -> 100% |
| tfidf_logreg | clean | 0.000 | 100% -> 100% -> 100% -> 100% -> 100% |
| tfidf_logreg | paraphrase_t5 | -0.026 | 97% -> 96% -> 99% -> 100% -> 100% |
