# Experiment Log — Serendib Sense

## Research questions

1. How much does contextual transfer learning improve rating-derived sentiment prediction over lexical baselines?
2. Does character-level feature engineering improve macro F1 over word features alone?
3. How do measured inference latency and interpretability differ among the selected models?

## Protocol

Use one stratified split (seed 42): training 11,303, validation 2,422, test 2,423. Select hyperparameters and checkpoints on validation macro F1. Report the common held-out test results separately. The target is rating-derived and the data is imbalanced.

## E01 — Classical validation benchmark

| Model | Accuracy | Macro F1 |
|---|---:|---:|
| Majority Dummy | 0.7952 | 0.2953 |
| Multinomial Naive Bayes | 0.7989 | 0.3293 |
| Logistic Regression | 0.8200 | **0.6587** |
| Calibrated Linear SVM | 0.8443 | 0.5816 |

Decision: select Logistic Regression by macro F1 rather than accuracy. SVM's higher accuracy does not compensate for its weak minority-class results. Source: [model_benchmark.json](../reports/model_benchmark.json).

## E02 — Lexical feature optimization (validation)

| Experiment | Accuracy | Macro F1 |
|---|---:|---:|
| Baseline | 0.8200 | 0.6587 |
| Word trigrams | 0.8142 | 0.6517 |
| Word + character | 0.8216 | **0.6653** |
| Regularized hybrid | 0.8105 | 0.6608 |

Decision: select EXP-03. Validation macro F1 improves by 0.0066 absolute over the baseline. Source: [optimization_results.json](../reports/optimization_results.json).

## E03 — DistilBERT fine-tuning (validation)

Base model: distilbert/distilbert-base-uncased. Training was performed on Kaggle with GPUs; the recorded environment is Transformers 5.20.0 / PyTorch 2.11.0+cu130. The exported training data excludes all test records.

| Epoch | Accuracy | Macro F1 |
|---|---:|---:|
| 1 | 0.8699 | 0.6708 |
| 2 | 0.8757 | 0.7151 |
| 3 | 0.8704 | **0.7307** |

Decision: retain the highest validation macro-F1 checkpoint. Accuracy alone would have chosen epoch 2. Source: [transformer_results.json](../reports/transformer_results.json).

## E04 — Final held-out comparison

| Model | Accuracy | Macro F1 | Weighted F1 | Balanced accuracy |
|---|---:|---:|---:|---:|
| Logistic Regression | 0.8106 | 0.6419 | 0.8196 | 0.6601 |
| Optimized Hybrid | 0.8114 | 0.6540 | 0.8218 | 0.6780 |
| DistilBERT | 0.8675 | 0.7203 | 0.8649 | 0.7088 |

DistilBERT performs best on the selected aggregate metrics. It also has the best class-specific F1 for all three classes. The hybrid improves test macro F1 by 0.0121 absolute over the baseline. Source: [final_research_results.json](../reports/final_research_results.json).

## E05 — CPU inference latency

| Model | First request ms | Warm mean ms | Warm median ms | Warm p95 ms |
|---|---:|---:|---:|---:|
| Logistic Regression | 1025.824 | 12.644 | 12.452 | 14.742 |
| Optimized Hybrid | 893.951 | 34.922 | 31.531 | 70.021 |
| DistilBERT | 101605.916 | 78.433 | 73.630 | 131.560 |

Protocol: Windows CPU, Python 3.13.15, in-process TestClient, five example reviews repeated twice per model, sequential requests, network overhead excluded. Logistic Regression is fastest in this workload; DistilBERT takes approximately 6.2 times its warm mean latency but has a higher macro F1. Cold initialization is substantial. A one-run, ten-sample p95 is an exploratory estimate, not a service-level objective. Source: [inference_benchmark.json](../reports/inference_benchmark.json).

## Conclusions and open questions

Evidence supports an observed accuracy/latency trade-off, not universal superiority. The positive-heavy rating labels and lack of independent human validation constrain interpretation. The next research priorities are manually annotated external evaluation, repeated seeds and confidence intervals, grouped/time-based splits, probability calibration, and larger latency experiments with independent cold starts, varying input lengths and concurrency. Do not tune further against the already examined test set; use a fresh held-out evaluation for future selection.
