<div align="center">

# 🌴 Serendib Sense

### Sri Lankan Tourism Intelligence · NLP Research & Engineering

[![CI](https://github.com/LithiraLiyanage/Serendib-Sense/actions/workflows/ci.yml/badge.svg)](https://github.com/LithiraLiyanage/Serendib-Sense/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.13-3776AB)
![FastAPI](https://img.shields.io/badge/FastAPI-API-009688)
![React](https://img.shields.io/badge/React-TypeScript-61DAFB)
![License](https://img.shields.io/badge/Code-MIT-green)

An end-to-end research prototype for classifying English-language tourism reviews into negative, neutral and positive rating-derived sentiment categories.

**16,148 cleaned reviews · 3 integrated classifiers · 86.75% best held-out accuracy · 0.7203 best macro F1**

[Dataset card](docs/dataset_card.md) · [Model card](docs/model_card.md) · [Experiments](research/experiment_log.md) · [Related literature](research/literature_review.md)

</div>

## Research objective

How do sparse lexical models and a fine-tuned language model compare on Sri Lankan tourism reviews, considering classification quality, minority classes, interpretability and CPU inference latency?

Targets come from star-rating categories, not independently verified human sentiment labels. This project measures agreement with those proxy labels and does not claim to establish true textual sentiment.

## Features

- Reproducible preprocessing and stratified train/validation/test assignments.
- TF-IDF Logistic Regression, word/character hybrid Logistic Regression and fine-tuned DistilBERT.
- Validation-only model selection by macro F1; held-out test reporting.
- Exact linear-model feature contributions relative to the runner-up class.
- FastAPI single and batch prediction, model catalog and research endpoints.
- React/TypeScript dashboard, prediction interface, batch analysis, explanations and research views.
- Automated Python tests, frontend lint/build checks and local model integration tests.
- CPU inference latency benchmarking, with separate first-request and warm measurements.

## Architecture

```mermaid
flowchart LR
  A[Source reviews] --> B[Cleaning and deduplication]
  B --> C[Fixed stratified splits]
  C --> D[Classical NLP training]
  C --> E[DistilBERT fine-tuning]
  D --> F[Local model artifacts]
  E --> F
  C --> G[Held-out evaluation]
  F --> G
  F --> H[FastAPI inference]
  G --> I[Aggregate reports]
  I --> H
  H --> J[React analytics dashboard]
```

## Research results

All three models were evaluated on the same 2,423 held-out reviews.

| Model | Accuracy | Macro F1 | Weighted F1 | Balanced accuracy |
|---|---:|---:|---:|---:|
| Logistic Regression | 81.06% | 0.6419 | 0.8196 | 0.6601 |
| Optimized Hybrid | 81.14% | 0.6540 | 0.8218 | 0.6780 |
| **DistilBERT** | **86.75%** | **0.7203** | **0.8649** | **0.7088** |

![Final model comparison](reports/figures/11_final_model_comparison.png)

![Final confusion matrices](reports/figures/12_final_confusion_matrices.png)

The dataset is strongly imbalanced (79.5% positive); macro F1 is the primary selection metric so each class contributes equally. DistilBERT improves test macro F1 by 0.0784 over the Logistic Regression baseline, but neutral prediction remains challenging.

### CPU inference benchmark

| Model | First request (ms) | Warm mean (ms) | Warm p95 (ms) |
|---|---:|---:|---:|
| Logistic Regression | 1,025.824 | 12.644 | 14.742 |
| Optimized Hybrid | 893.951 | 34.922 | 70.021 |
| DistilBERT | 101,605.916 | 78.433 | 131.560 |

Windows / Python 3.13.15, CPU, in-process FastAPI TestClient, ten warm requests per model. First-request timing can include lazy imports and model initialization. Warm p95 is the maximum of ten observations under the implemented nearest-rank method. These measurements exclude network latency and do not constitute a production load test.

Evidence: [test report](reports/final_research_results.json) · [latency report](reports/inference_benchmark.json)

## Getting started (Windows PowerShell)

Prerequisites: Python 3.13, Node.js 24, Git and local model artifacts. A GPU is not required for serving.

```powershell
git clone https://github.com/LithiraLiyanage/Serendib-Sense.git
cd Serendib-Sense
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-api.txt
python -m pip install -r requirements-transformer.txt
python -m pip install -r requirements-dev.txt
```

The repository may require authorized GitHub access. The raw data and large model artifacts are intentionally excluded from Git. Restore your trusted artifacts or create them using the research pipeline below.

```text
models/
  best_model.joblib
  optimized_model.joblib
  transformer/
    config.json
    model.safetensors
    ... tokenizer and other saved model files
```

Use the complete saved DistilBERT model directory, not just its weights. Only deserialize joblib artifacts from a trusted source.

### Start the API

From the repository root:

```powershell
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000/docs for interactive API documentation. Use the health endpoint to check which artifacts are present; file presence alone does not establish successful model loading.

### Start the frontend

In a separate terminal:

```powershell
cd frontend
npm.cmd ci
npm.cmd run dev
```

Open http://localhost:5173. The development frontend expects the API at port 8000. The current CORS configuration permits the local development origins.

### API example

```powershell
$body = @{
    review = "Sri Lanka has beautiful beaches and friendly people."
    model = "distilbert"
} | ConvertTo-Json
Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/predict" -Method Post -ContentType "application/json" -Body $body
```

| Method | Endpoint | Description |
|---|---|---|
| GET | / | API metadata |
| GET | /api/health | Service status and artifact presence |
| GET | /api/models | Model catalog |
| POST | /api/predict | Predict one review |
| POST | /api/batch-predict | Predict 1–32 reviews |
| POST | /api/explain | Explain Logistic Regression predictions |
| GET | /api/research | Published aggregate research results |

The prediction model IDs are `distilbert`, `logistic_regression` and `optimized_hybrid`. Scores are estimates, not calibrated guarantees of correctness. Each review is limited to 8,000 characters at the API boundary; DistilBERT truncates inputs to 256 tokenizer tokens.

## Reproduce the experiments

Use the original validated environment and dataset snapshot when possible. The original full dependency freeze is Windows-oriented.

```powershell
python -m pip install -r requirements.txt
python -m src.prepare_data
python -m src.eda
python -m src.preprocess
python -m src.train
python -m src.benchmark
python -m src.optimize
python -m src.export_transformer_data
```

The training script creates the fixed split file using seed 42. The transformer export contains training and validation only. Fine-tune `distilbert/distilbert-base-uncased` using the original Kaggle training notebook and place its saved tokenizer/model under `models/transformer/`. Use the class mapping negative=0, neutral=1, positive=2. The original training notebook and exact dataset revision are needed for full reproduction and are not supplied by the commands above.

Once all artifacts exist, run:

```powershell
python -m src.final_research_evaluation
python -m src.benchmark_inference
```

Compare aggregate reports and the recorded test-ID fingerprint. Re-running on a different source dataset revision or library version may produce different results.

## Testing and quality checks

```powershell
python -m pytest tests -m "not integration" -v
python -m pytest tests -m integration -v
cd frontend
npm.cmd run lint
npm.cmd run build
```

The integration suite requires locally trained artifacts and CPU transformer dependencies. CI runs the artifact-independent tests and frontend checks; it does not download private model weights or run the full model integration suite.

## Project layout

```text
Serendib-Sense/
├── backend/           FastAPI service
├── frontend/          React / TypeScript UI
├── src/               Data, modeling, inference and evaluation
├── data/              Local raw/processed data
├── models/            Local model artifacts
├── reports/           Aggregate metrics and figures
├── docs/              Dataset and model cards
├── research/          Experiment log and literature
├── tests/             Automated and artifact-dependent tests
└── .github/workflows/ Continuous integration
```

## Limitations and responsible use

- English tourism reviews only; Sinhala and Tamil are not validated.
- Rating-derived labels can disagree with written sentiment.
- Review-level splits do not guarantee separation by destination, author or time.
- Neutral/negative examples are underrepresented; probabilities are not calibrated.
- Not validated for live operational decisions, profiling individuals, or automated punitive actions.
- The API is a local research prototype, not a secured public production service.

## Attribution and license

Project code: [MIT](LICENSE), copyright 2026 Lithira Liyanage.

Data: Sewwandi, T. (2023), [Tourism and Travel Reviews: Sri Lankan Destinations, v1](https://doi.org/10.17632/2nbvx5m4hs.1), and Abaiyan et al. (2026), [Sri Lankan Tourism Review Sentiment-Rating Incongruence Dataset, v1.0.0](https://doi.org/10.57967/hf/9407), both CC BY 4.0. See the [dataset card](docs/dataset_card.md) for source attribution and project transformations. Model weights and upstream dependencies are subject to their respective terms.
