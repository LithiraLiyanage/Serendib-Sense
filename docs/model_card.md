# Model Card — Serendib Sense

## Model inventory

| Model ID | Architecture | Artifact |
|---|---|---|
| logistic_regression | Word TF-IDF (1–2 grams) + class-balanced Logistic Regression | models/best_model.joblib |
| optimized_hybrid | Word TF-IDF + weighted character TF-IDF + Logistic Regression | models/optimized_model.joblib |
| distilbert | Fine-tuned distilbert/distilbert-base-uncased | models/transformer/ |

The project selects models using validation macro F1. DistilBERT is the API default and uses CPU float32 inference with a 256-token input limit. Class mapping: negative=0, neutral=1, positive=2.

## Intended use

Research and exploratory review analytics on English text from Sri Lankan tourism attractions. Input: review text. Output: predicted rating-derived sentiment and three class scores. The scores are not guaranteed calibrated confidence estimates.

Not intended for decisions about individuals, personnel assessment, automated enforcement, personalized profiling, or unsupported multilingual prediction.

## Training and selection

The shared stratified split contains 11,303 training, 2,422 validation and 2,423 held-out test records. Sparse classifiers are fitted on training text only; classical feature engineering and transformer checkpoint selection use validation macro F1. The selected hybrid uses word unigrams/bigrams and character 3–5 grams (character feature weight 0.5). The DistilBERT training history documents three epochs and best validation macro F1 of 0.7307. Refer to the original Kaggle notebook for complete training configuration; the aggregate log alone does not establish exact reproducibility.

## Held-out performance

| Model | Accuracy | Macro F1 | Weighted F1 | Balanced accuracy |
|---|---:|---:|---:|---:|
| Logistic Regression | 0.8106 | 0.6419 | 0.8196 | 0.6601 |
| Optimized Hybrid | 0.8114 | 0.6540 | 0.8218 | 0.6780 |
| DistilBERT | 0.8675 | 0.7203 | 0.8649 | 0.7088 |

| Model | Negative F1 | Neutral F1 | Positive F1 |
|---|---:|---:|---:|
| Logistic Regression | 0.5915 | 0.4284 | 0.9058 |
| Optimized Hybrid | 0.6205 | 0.4370 | 0.9045 |
| DistilBERT | 0.7152 | 0.5072 | 0.9385 |

Test support: negative 171, neutral 325, positive 1,927. DistilBERT gains approximately 7.84 macro-F1 percentage points over Logistic Regression. However, 131 of 325 neutral targets are predicted positive; neutral classification is still unreliable. These are rating-label comparisons, not human-annotated sentiment accuracy.

![Per-class results](../reports/figures/13_final_class_performance.png)

## Latency

| Model | First request ms | Warm median ms | Warm mean ms | Warm p95 ms |
|---|---:|---:|---:|---:|
| Logistic Regression | 1025.824 | 12.452 | 12.644 | 14.742 |
| Optimized Hybrid | 893.951 | 31.531 | 34.922 | 70.021 |
| DistilBERT | 101605.916 | 73.630 | 78.433 | 131.560 |

Single-review in-process API benchmark on Windows/Python 3.13.15 CPU. Ten warm requests per model; first service request may include import and initialization time. The measurements are hardware- and workload-specific, not network or concurrent performance claims.

## Interpretability

The Logistic Regression explanation computes each present TF-IDF feature's value multiplied by the difference between the predicted and runner-up class coefficients. Adding the intercept difference and all feature contributions recovers the class decision-score margin. The UI shows a truncated top-k list; this is not a causal explanation. This method is not claimed to explain the hybrid or transformer.

## Known failure modes

- Neutral factual text may be predicted positive.
- Mixed sentiment and negation are challenging; performance depends on observed wording.
- Long reviews may lose relevant content through transformer truncation.
- Rating-derived labels are noisy proxies for textual opinion.
- A positive-majority corpus can obscure minority-class failures.
- No independent human-labeled, cross-destination, multilingual, temporal or external test has been reported.
- Calibration, repeated-seed confidence intervals and production load tests have not been established.

## Recommendations

Use DistilBERT for the best measured classification quality, Logistic Regression for fast transparent inference, and treat the hybrid as an intermediate lexical approach. Require human review for ambiguous or consequential predictions. Benchmark on target hardware before deployment. Load only trusted artifacts.

Evidence: [model benchmark](../reports/model_benchmark.json), [optimization](../reports/optimization_results.json), [transformer metrics](../reports/transformer_results.json), [test results](../reports/final_research_results.json), [inference benchmark](../reports/inference_benchmark.json).
