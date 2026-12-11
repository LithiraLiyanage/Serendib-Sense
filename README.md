<div align="center">

<img src="frontend/public/brand/logo.webp" width="240" alt="SerendibSense Official Logo"/>

# 🌴 SerendibSense

### Sri Lankan Tourism Intelligence

**Listen to the traveller's story.**

<img src="https://readme-typing-svg.demolab.com?font=Georgia&size=22&duration=3500&pause=1200&color=087B7D&center=true&vCenter=true&width=760&height=60&lines=Artificial+Intelligence+for+Tourism;Natural+Language+Processing;Machine+Learning+%26+Deep+Learning;Explainable+AI+%26+Research+Engineering;Turning+Traveller+Feedback+into+Insights" alt="SerendibSense research areas"/>

<p>
  A research-driven artificial intelligence platform designed to transform
  Sri Lankan tourism reviews into meaningful sentiment insights through
  machine learning, deep learning and natural language processing.
</p>

[![Python](https://img.shields.io/badge/Python-3.13-075B60?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![PyTorch](https://img.shields.io/badge/PyTorch-Deep_Learning-E79B20?style=for-the-badge&logo=pytorch&logoColor=white)](https://pytorch.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-087B7D?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-Frontend-075B60?style=for-the-badge&logo=react&logoColor=white)](https://react.dev/)
[![TypeScript](https://img.shields.io/badge/TypeScript-Frontend-E79B20?style=for-the-badge&logo=typescript&logoColor=white)](https://www.typescriptlang.org/)

[![Hugging Face](https://img.shields.io/badge/Hugging_Face-Model_Hub-E79B20?style=for-the-badge&logo=huggingface&logoColor=white)](https://huggingface.co/)
[![Docker](https://img.shields.io/badge/Docker-Containerized-075B60?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)
[![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-CI-087B7D?style=for-the-badge&logo=githubactions&logoColor=white)](https://github.com/features/actions)
[![License](https://img.shields.io/badge/Code_License-MIT-E79B20?style=for-the-badge)](LICENSE)

<br/>

[![Software CI](https://github.com/LithiraLiyanage/Serendib-Sense/actions/workflows/ci.yml/badge.svg)](https://github.com/LithiraLiyanage/Serendib-Sense/actions/workflows/ci.yml)
[![Docker CI](https://github.com/LithiraLiyanage/Serendib-Sense/actions/workflows/docker-ci.yml/badge.svg)](https://github.com/LithiraLiyanage/Serendib-Sense/actions/workflows/docker-ci.yml)
[![Cloud CI](https://github.com/LithiraLiyanage/Serendib-Sense/actions/workflows/cloud-ci.yml/badge.svg)](https://github.com/LithiraLiyanage/Serendib-Sense/actions/workflows/cloud-ci.yml)

![Tests](https://img.shields.io/badge/Verified_Tests-32%2F32-087B7D?style=flat-square)
![Dataset](https://img.shields.io/badge/Cleaned_Reviews-16%2C148-E79B20?style=flat-square)
![Models](https://img.shields.io/badge/AI_Models-3-075B60?style=flat-square)
![Accuracy](https://img.shields.io/badge/Test_Accuracy-86.75%25-087B7D?style=flat-square)
![Macro F1](https://img.shields.io/badge/Macro_F1-0.7203-E79B20?style=flat-square)

<br/>

[Overview](#-project-overview) •
[Features](#-platform-features) •
[Architecture](#-system-architecture) •
[Research](#-research-evaluation) •
[Installation](#-getting-started) •
[Developer](#-developer)

</div>

---

<div align="center">

<img src="frontend/public/brand/sigiriya.jpg" width="49%" alt="Sigiriya Rock Fortress, Sri Lanka"/>
<img src="frontend/public/brand/ella.jpg" width="49%" alt="Nine Arch Bridge, Ella, Sri Lanka"/>

*Discovering Sri Lanka through the experiences of its travellers.*

<sub>
Photography: Gayomiw — Sigiriya; Dilshan255 — Nine Arch Bridge.
Both images are licensed under CC BY-SA 4.0.
See the <a href="docs/premium_photo_credits.md">complete photography credits</a>.
</sub>

</div>

---

## 🌍 Project Overview

**SerendibSense** is an end-to-end AI research and engineering prototype
focused on understanding English-language tourism reviews associated
with Sri Lankan destinations.

The platform combines traditional machine learning, transformer-based
natural language processing, explainable AI, research evaluation and
modern web technologies within a unified tourism intelligence workspace.

Rather than relying exclusively on a single sentiment classification
approach, SerendibSense investigates the performance, limitations,
interpretability and computational requirements of multiple AI models.

The system classifies tourism reviews into three rating-derived
sentiment categories:

| Sentiment | Description |
|:---|:---|
| 🟢 **Positive** | Reviews associated with positive experience categories |
| 🟡 **Neutral** | Reviews associated with neutral experience categories |
| 🔴 **Negative** | Reviews associated with negative experience categories |

> [!IMPORTANT]
> Training and evaluation targets are derived from star ratings.
> They are proxy labels, not independently verified human annotations.
> The system measures agreement with these labels rather than
> establishing objectively correct textual sentiment.

### 🎯 Project Vision

To explore how artificial intelligence can support tourism research
and feedback analysis while maintaining transparency about model
performance, uncertainty and methodological limitations.

### 🏝️ Potential Application Areas

- Tourism feedback analysis
- Hospitality experience research
- Destination reputation analysis
- Travel technology applications
- Customer experience intelligence
- Natural language processing research
- Data-driven tourism planning
- Academic and educational experimentation

These are potential use cases rather than validated production deployments.

---

## 📊 Project at a Glance

<div align="center">

<table>
  <tr>
    <td align="center" width="25%">
      <h2>16,156</h2>
      📥 Original records
    </td>
    <td align="center" width="25%">
      <h2>16,148</h2>
      🧹 Cleaned reviews
    </td>
    <td align="center" width="25%">
      <h2>2,423</h2>
      🧪 Held-out test reviews
    </td>
    <td align="center" width="25%">
      <h2>3</h2>
      🧠 Integrated AI models
    </td>
  </tr>
  <tr>
    <td align="center">
      <h2>86.75%</h2>
      🎯 Best test accuracy
    </td>
    <td align="center">
      <h2>0.7203</h2>
      📈 Best macro F1
    </td>
    <td align="center">
      <h2>32/32</h2>
      ✅ Verified Python tests
    </td>
    <td align="center">
      <h2>3</h2>
      ⚙️ CI workflows
    </td>
  </tr>
</table>

</div>

---

## 🚀 Platform Features

### 🧠 Artificial Intelligence & NLP

- Three integrated sentiment classification models.
- TF-IDF feature extraction.
- Word-level and character-level lexical modeling.
- Fine-tuned DistilBERT transformer.
- Positive, neutral and negative sentiment classification.
- Class probability estimates.
- Single-review sentiment analysis.
- Batch prediction for up to 32 reviews.
- CPU-based model inference.

### 🔍 Explainable AI

- Logistic Regression feature-level explanations.
- Features supporting the predicted class.
- Features opposing the predicted class.
- Alternative class identification.
- Matched feature analysis.
- Decision margin inspection.
- Linear-model contributions relative to the runner-up class.

### 🧪 Research Engineering

- Reproducible preprocessing pipeline.
- Duplicate and conflicting record handling.
- Fixed stratified dataset assignments.
- Multiple-model benchmarking.
- Validation-based model selection.
- Word and character feature optimization.
- Held-out test evaluation.
- Confusion matrix analysis.
- CPU inference performance benchmarking.
- Dataset cards, model cards and experiment documentation.

### ⚙️ Backend Engineering

- REST API powered by FastAPI.
- Pydantic request and response validation.
- Model availability and health endpoints.
- Single and batch inference endpoints.
- Explainability API.
- Research results API.
- Interactive Swagger documentation.
- Lazy model loading and inference locking.

### 🎨 Frontend Engineering

- React and TypeScript.
- Responsive horizontal navigation.
- Original SerendibSense brand identity.
- Ocean teal and golden amber colour palette.
- Real Sri Lankan tourism photography.
- Automatic destination slideshow.
- Manual slideshow controls.
- Animated research statistics.
- Interactive performance charts.
- Responsive data tables.
- Batch analysis and CSV export.
- Smooth page transitions and micro-interactions.
- Mobile-friendly navigation.
- Reduced-motion accessibility support.

### ☁️ MLOps & Infrastructure

- Private Hugging Face model repository.
- Secure read-only model retrieval.
- Version-pinned model artifacts.
- Automated artifact downloading and validation.
- Dockerized backend and frontend.
- Docker Compose orchestration.
- Nginx reverse proxy.
- Unified cloud container.
- GitHub Actions continuous integration.
- Linux cloud-container inference verification.

---

## 🎨 User Interface & Brand Identity

SerendibSense follows a tourism-inspired visual identity that combines
modern analytics with the natural beauty and cultural heritage of Sri Lanka.

<div align="center">

![Ocean Teal](https://img.shields.io/badge/Ocean_Teal-%23075B60-075B60?style=for-the-badge)
![Tropical Teal](https://img.shields.io/badge/Tropical_Teal-%23087B7D-087B7D?style=for-the-badge)
![Golden Amber](https://img.shields.io/badge/Golden_Amber-%23E79B20-E79B20?style=for-the-badge)
![Warm Ivory](https://img.shields.io/badge/Warm_Ivory-%23F6F5F0-F6F5F0?style=for-the-badge&labelColor=153E40)
![Deep Forest](https://img.shields.io/badge/Deep_Forest-%23153E40-153E40?style=for-the-badge)

</div>

### 🖥️ Platform Modules

| Module | Functionality |
|:---|:---|
| 🏠 Dashboard | Research overview, destination photography and model comparisons |
| 💬 AI Analyzer | Individual tourism review sentiment classification |
| 📑 Batch Analysis | Multiple-review analysis and CSV export |
| 🔍 Explainable AI | Feature contributions and prediction interpretation |
| 🧪 Research Lab | Evaluation metrics and confusion matrices |
| 🧠 Model Management | Model catalog, availability and model selection |

### 📸 Sri Lanka Through the Lens

<div align="center">

<table>
  <tr>
    <td align="center" width="50%">
      <img src="frontend/public/brand/sigiriya.jpg" width="100%" alt="Sigiriya"/>
      <br/><b>🏛️ Sigiriya</b>
      <br/><sub>Ancient heritage</sub>
    </td>
    <td align="center" width="50%">
      <img src="frontend/public/brand/ella.jpg" width="100%" alt="Ella"/>
      <br/><b>🚂 Ella</b>
      <br/><sub>Hill country</sub>
    </td>
  </tr>
  <tr>
    <td align="center">
      <img src="frontend/public/brand/mirissa.jpg" width="100%" alt="Mirissa"/>
      <br/><b>🌴 Mirissa</b>
      <br/><sub>Coastal escapes</sub>
    </td>
    <td align="center">
      <img src="frontend/public/brand/galle.jpg" width="100%" alt="Galle Lighthouse"/>
      <br/><b>🌊 Galle</b>
      <br/><sub>Coastal heritage</sub>
    </td>
  </tr>
  <tr>
    <td align="center">
      <img src="frontend/public/brand/yala.jpg" width="100%" alt="Yala"/>
      <br/><b>🐘 Yala National Park</b>
      <br/><sub>Wildlife tourism</sub>
    </td>
    <td align="center">
      <img src="frontend/public/brand/kandy.jpg" width="100%" alt="Kandy"/>
      <br/><b>🪷 Kandy</b>
      <br/><sub>Living heritage</sub>
    </td>
  </tr>
  <tr>
    <td align="center">
      <img src="frontend/public/brand/tea.jpg" width="100%" alt="Nuwara Eliya"/>
      <br/><b>🍃 Nuwara Eliya</b>
      <br/><sub>Highland landscapes</sub>
    </td>
    <td align="center">
      <img src="frontend/public/brand/dambulla.jpg" width="100%" alt="Dambulla"/>
      <br/><b>🏯 Dambulla</b>
      <br/><sub>Sacred heritage</sub>
    </td>
  </tr>
</table>

<sub>
Real destination photographs sourced from Wikimedia Commons.
Photographer names, original sources and applicable Creative Commons
licenses are documented in the
<a href="docs/premium_photo_credits.md">photography credits</a>.
</sub>

</div>

> Destination photographs provide cultural and visual context.
> They do not represent destination-level model evaluation results.

---

## 🏗️ System Architecture

SerendibSense integrates data engineering, machine learning,
research evaluation, inference services and a responsive frontend.

```mermaid
flowchart TD

    A["🌍 Tourism Review Sources"]
    B["🧹 Data Cleaning & Deduplication"]
    C["📊 Fixed Stratified Splits"]

    D["🧠 Logistic Regression"]
    E["⚡ Optimized Hybrid"]
    F["🤖 DistilBERT Transformer"]

    G["🧪 Research Evaluation"]
    H["📈 Metrics & Reports"]
    I["📦 Trained Model Artifacts"]
    J["🤗 Private Hugging Face Hub"]
    K["🔐 Secure Model Retrieval"]
    L["⚙️ FastAPI Backend"]
    M["🎨 React + TypeScript Frontend"]
    N["👤 Platform Users"]

    A --> B --> C

    C --> D
    C --> E
    C --> F

    D --> I
    E --> I
    F --> I

    C --> G
    I --> G
    G --> H

    I --> J
    J --> K
    K --> L
    I --> L
    H --> L

    L --> M --> N

    classDef data fill:#E5F0EB,stroke:#087B7D,color:#153E40
    classDef model fill:#075B60,stroke:#087B7D,color:#FFFFFF
    classDef research fill:#FFF0D2,stroke:#E79B20,color:#754800
    classDef service fill:#153E40,stroke:#087B7D,color:#FFFFFF
    classDef frontend fill:#E79B20,stroke:#B97912,color:#153E40

    class A,B,C data
    class D,E,F model
    class G,H research
    class I,J,K,L service
    class M,N frontend
```

### 🔄 Inference Workflow

```mermaid
sequenceDiagram

    participant U as User
    participant R as React Frontend
    participant A as FastAPI
    participant M as Selected AI Model

    U->>R: Enter tourism review
    R->>A: Send prediction request
    A->>A: Validate request
    A->>M: Preprocess and classify
    M-->>A: Sentiment and scores
    A-->>R: JSON response
    R-->>U: Visualized prediction
```

---

## 🛠️ Technology Stack

<div align="center">

### Artificial Intelligence & Data Science

<img src="https://skillicons.dev/icons?i=python,pytorch,sklearn" alt="Python, PyTorch and Scikit-learn"/>

<br/><br/>

![NumPy](https://img.shields.io/badge/NumPy-075B60?style=for-the-badge&logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-E79B20?style=for-the-badge&logo=pandas&logoColor=white)
![Transformers](https://img.shields.io/badge/Transformers-087B7D?style=for-the-badge&logo=huggingface&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-075B60?style=for-the-badge)
![Kaggle](https://img.shields.io/badge/Kaggle-E79B20?style=for-the-badge&logo=kaggle&logoColor=white)

### Full-Stack Development

<img src="https://skillicons.dev/icons?i=fastapi,react,ts,js,html,css,vite" alt="Full-stack technologies"/>

### DevOps & Engineering Tools

<img src="https://skillicons.dev/icons?i=docker,nginx,github,githubactions,git,vscode" alt="Engineering tools"/>

</div>

| Layer | Technologies |
|:---|:---|
| Programming | Python, TypeScript, JavaScript |
| Data Engineering | Pandas, NumPy |
| Machine Learning | Scikit-learn, TF-IDF, Logistic Regression |
| Deep Learning | PyTorch, Hugging Face Transformers |
| NLP | DistilBERT, lexical feature extraction |
| Explainability | Linear-model feature contributions |
| Backend | FastAPI, Pydantic, Uvicorn |
| Frontend | React, TypeScript, Vite |
| Visualization | Recharts, Matplotlib |
| Styling | CSS, responsive layouts, CSS animations |
| Model Hosting | Hugging Face Hub |
| Containerization | Docker, Docker Compose, Nginx |
| Testing | Pytest, FastAPI TestClient, ESLint |
| Automation | GitHub Actions |
| Training Environment | Kaggle |

---

## 🧠 AI Model Architecture

SerendibSense integrates three trained classifiers representing
different approaches to natural language processing.

### 01 — Logistic Regression

![Type](https://img.shields.io/badge/Type-Classical_Machine_Learning-075B60?style=flat-square)
![Accuracy](https://img.shields.io/badge/Accuracy-81.06%25-087B7D?style=flat-square)

A sparse lexical baseline using TF-IDF features and Logistic Regression.

**Key characteristics:**

- Lightweight model artifact.
- Fast warm CPU inference.
- Interpretable linear decision function.
- Feature-level prediction explanations.
- Baseline for comparative research.

### 02 — Optimized Hybrid Model

![Type](https://img.shields.io/badge/Type-Hybrid_Lexical_Model-E79B20?style=flat-square)
![Accuracy](https://img.shields.io/badge/Accuracy-81.14%25-087B7D?style=flat-square)

An optimized lexical classifier combining word-level and
character-level TF-IDF features with Logistic Regression.

**Key characteristics:**

- Combined word and character representations.
- Validation-based optimization.
- Improved macro F1 over the baseline.
- Efficient CPU execution.

### 03 — DistilBERT Transformer

![Type](https://img.shields.io/badge/Type-Deep_Learning-075B60?style=flat-square)
![Accuracy](https://img.shields.io/badge/Accuracy-86.75%25-087B7D?style=flat-square)
![Macro F1](https://img.shields.io/badge/Macro_F1-0.7203-E79B20?style=flat-square)

A fine-tuned transformer model based on
`distilbert/distilbert-base-uncased`.

**Key characteristics:**

- Contextual language representations.
- Transfer learning and fine-tuning.
- Three-class sentiment classification.
- Highest measured test accuracy and macro F1
  among the three integrated models.
- CPU-compatible inference.

### 🔬 Model Comparison

| Model | Representation | Artifact Size | Explainability |
|:---|:---|---:|:---|
| Logistic Regression | Sparse lexical | 1.81 MiB | Feature-level |
| Optimized Hybrid | Word + character lexical | 3.48 MiB | Linear model |
| DistilBERT | Contextual transformer | 255.43 MiB weights | Not implemented |

The platform's Explainable AI endpoint currently explains
the Logistic Regression baseline only.

---

## 📚 Dataset & Data Engineering

The research pipeline uses Sri Lankan tourism review datasets
with rating-derived sentiment categories.

### Dataset Processing Summary

| Processing Stage | Records |
|:---|---:|
| Original dataset | 16,156 |
| Invalid records removed | 0 |
| Conflicting records removed | 2 |
| Duplicate records removed | 6 |
| **Final cleaned dataset** | **16,148** |

### Dataset Assignment

<div align="center">

| Training | Validation | Testing |
|:---:|:---:|:---:|
| **11,303** | **2,422** | **2,423** |
| Approximately 70% | Approximately 15% | Approximately 15% |

</div>

```mermaid
flowchart LR

    A["16,156 Raw Reviews"]
    B["Cleaning & Deduplication"]
    C["16,148 Cleaned Reviews"]

    D["Training: 11,303"]
    E["Validation: 2,422"]
    F["Testing: 2,423"]

    A --> B --> C
    C --> D
    C --> E
    C --> F

    style A fill:#153E40,stroke:#075B60,color:#FFFFFF
    style B fill:#E5F0EB,stroke:#087B7D,color:#153E40
    style C fill:#075B60,stroke:#087B7D,color:#FFFFFF
    style D fill:#087B7D,stroke:#075B60,color:#FFFFFF
    style E fill:#E79B20,stroke:#B97912,color:#153E40
    style F fill:#FFF0D2,stroke:#E79B20,color:#754800
```

The split assignments are generated using a fixed random seed of 42.

The test set is reserved for final research evaluation and is not
used for training or validation-based model selection.

### 📊 Exploratory Data Analysis

<details>
<summary><b>View dataset visualizations</b></summary>

<br/>

#### Rating-derived class distribution

![Class distribution](reports/figures/01_rating_class_distribution.png)

#### Star rating distribution

![Star rating distribution](reports/figures/02_star_rating_distribution.png)

#### Frequently represented locations

![Top locations](reports/figures/03_top_locations.png)

#### Tourism categories

![Tourism categories](reports/figures/04_tourism_categories.png)

#### Review length distribution

![Review lengths](reports/figures/05_review_lengths.png)

#### Rating and sentiment comparison

![Rating sentiment comparison](reports/figures/06_rating_sentiment_comparison.png)

</details>

📖 Full documentation: [Dataset Card](docs/dataset_card.md)

---

## 🔬 Research Objective

### Primary Research Question

> How do sparse lexical models and a fine-tuned transformer compare
> on Sri Lankan tourism reviews in terms of classification quality,
> minority-class performance, interpretability and CPU inference latency?

### Research Methodology

1. Collect and inspect tourism review datasets.
2. Perform exploratory data analysis.
3. Clean and deduplicate review records.
4. Generate fixed stratified dataset assignments.
5. Train classical machine learning classifiers.
6. Benchmark candidate lexical models.
7. Select models using validation macro F1.
8. Optimize word and character feature combinations.
9. Fine-tune DistilBERT using training and validation data.
10. Evaluate selected models on the held-out test set.
11. Analyze confusion matrices and class-level performance.
12. Benchmark CPU inference performance.
13. Document findings, limitations and reproducibility conditions.

---

## 📈 Research Evaluation

All three models were evaluated using the same
**2,423 held-out tourism reviews**.

### Final Model Performance

| Model | Accuracy | Macro F1 | Weighted F1 | Balanced Accuracy |
|:---|---:|---:|---:|---:|
| Logistic Regression | 81.06% | 0.6419 | 0.8196 | 0.6601 |
| Optimized Hybrid | 81.14% | 0.6540 | 0.8218 | 0.6780 |
| **🏆 DistilBERT** | **86.75%** | **0.7203** | **0.8649** | **0.7088** |

### 🎯 Test Accuracy Comparison

```text
Logistic Regression  ████████████████░░░░  81.06%
Optimized Hybrid     ████████████████░░░░  81.14%
DistilBERT           █████████████████░░░  86.75%
```

### 📊 Macro F1 Comparison

```text
Logistic Regression  █████████████░░░░░░░  0.6419
Optimized Hybrid     █████████████░░░░░░░  0.6540
DistilBERT           ██████████████░░░░░░  0.7203
```

<div align="center">

<img src="reports/figures/11_final_model_comparison.png" width="95%" alt="Final held-out model performance comparison"/>

</div>

### 📌 Key Research Findings

- DistilBERT achieved the highest measured performance across
  all four reported aggregate metrics.

- DistilBERT improved test accuracy by **5.69 percentage points**
  compared with the Logistic Regression baseline.

- DistilBERT improved macro F1 by **0.0784** compared with
  the Logistic Regression baseline.

- The optimized hybrid model improved macro F1 over the
  baseline while maintaining a relatively small artifact size.

- The dataset is strongly imbalanced, with approximately
  79.5% of reviews belonging to the positive class.

- Macro F1 is used as the primary model-selection metric
  because it assigns equal importance to each class.

- Neutral sentiment prediction remains challenging.

### Confusion Matrix Analysis

<div align="center">

<img src="reports/figures/12_final_confusion_matrices.png" width="95%" alt="Final model confusion matrices"/>

</div>

📁 Full evaluation report:
[final_research_results.json](reports/final_research_results.json)

---

## ⚡ CPU Inference Benchmark

The project evaluates both initial model startup overhead
and warm inference latency.

| Model | First Request | Warm Mean | Warm p95 |
|:---|---:|---:|---:|
| Logistic Regression | 1,025.824 ms | 12.644 ms | 14.742 ms |
| Optimized Hybrid | 893.951 ms | 34.922 ms | 70.021 ms |
| DistilBERT | 101,605.916 ms | 78.433 ms | 131.560 ms |

### Benchmark Environment

- Operating system: Windows
- Python: 3.13.15
- Inference device: CPU
- Execution: In-process FastAPI TestClient
- Warm requests: 10 per model

First-request timing may include lazy imports, model initialization
and other startup operations.

Warm p95 is the maximum of ten observations under the implemented
nearest-rank method.

> [!NOTE]
> These measurements exclude network latency and are not
> production load-testing results. Performance may vary
> across hardware and runtime environments.

📁 Benchmark report:
[inference_benchmark.json](reports/inference_benchmark.json)

---

## 🔍 Explainable AI Engine

SerendibSense includes an explainability engine for inspecting
the Logistic Regression decision process.

```mermaid
flowchart LR

    A["Tourism Review"]
    B["TF-IDF Features"]
    C["Linear Classifier"]
    D["Predicted Class"]
    E["Supporting Features"]
    F["Opposing Features"]
    G["Decision Margin"]

    A --> B --> C --> D
    C --> E
    C --> F
    C --> G

    style A fill:#E5F0EB,stroke:#087B7D,color:#153E40
    style B fill:#E5F0EB,stroke:#087B7D,color:#153E40
    style C fill:#075B60,stroke:#087B7D,color:#FFFFFF
    style D fill:#E79B20,stroke:#B97912,color:#153E40
    style E fill:#DDEFE3,stroke:#39855A,color:#14532D
    style F fill:#FCE4E4,stroke:#C45E5E,color:#842626
    style G fill:#FFF0D2,stroke:#E79B20,color:#754800
```

The engine calculates individual linear-model feature contributions
relative to the runner-up class.

It helps investigate why the classifier produced a particular
prediction and identify potentially misleading lexical associations.

These explanations do not establish causal relationships,
and they do not explain the DistilBERT model.

---

## 🤗 Hugging Face & MLOps

Large trained model artifacts are intentionally excluded
from the GitHub source repository.

The project uses a private Hugging Face model repository
for version-controlled artifact storage.

### Secure Model Repository

```text
lithira26/serendib-sense-models
```

### Hosted Model Artifacts

```text
serendib-sense-models/
├── best_model.joblib
├── optimized_model.joblib
└── transformer/
    ├── config.json
    ├── model.safetensors
    ├── tokenizer.json
    └── tokenizer_config.json
```

**Total verified downloaded size: approximately 261.40 MiB**

### Model Retrieval Architecture

```mermaid
flowchart LR

    A["🤗 Private Model Hub"]
    B["🔐 Read-only Access Token"]
    C["📌 Pinned Model Revision"]
    D["⬇️ Download Engine"]
    E["✅ Artifact Validation"]
    F["⚙️ Inference Service"]

    A --> D
    B --> D
    C --> D
    D --> E --> F

    style A fill:#E79B20,stroke:#B97912,color:#153E40
    style B fill:#153E40,stroke:#075B60,color:#FFFFFF
    style C fill:#FFF0D2,stroke:#E79B20,color:#754800
    style D fill:#075B60,stroke:#087B7D,color:#FFFFFF
    style E fill:#DDEFE3,stroke:#39855A,color:#14532D
    style F fill:#087B7D,stroke:#075B60,color:#FFFFFF
```

### MLOps Capabilities

- Secure repository authentication.
- Repository-specific access permissions.
- Model revision pinning.
- Required artifact verification.
- Automated model downloading.
- Downloaded file presence and size validation.
- Separation of source code and model weights.

Model retrieval is implemented in
[`src/download_models.py`](src/download_models.py).

> [!CAUTION]
> Never commit Hugging Face tokens, environment secrets,
> credentials or private datasets to GitHub.
> Only load trusted joblib artifacts.

---

## ⚙️ REST API

The inference service is implemented using FastAPI.

### Available Endpoints

| Method | Endpoint | Description |
|:---:|:---|:---|
| 🟢 GET | `/` | API metadata |
| 🟢 GET | `/api/health` | Service and artifact status |
| 🟢 GET | `/api/models` | Available model catalog |
| 🟡 POST | `/api/predict` | Single-review prediction |
| 🟡 POST | `/api/batch-predict` | Batch review prediction |
| 🟡 POST | `/api/explain` | Logistic Regression explanation |
| 🟢 GET | `/api/research` | Aggregate research results |

### Prediction Model IDs

```text
distilbert
logistic_regression
optimized_hybrid
```

### Example API Request

```json
{
  "review": "Sri Lanka has beautiful beaches and friendly people.",
  "model": "distilbert"
}
```

PowerShell:

```powershell
$body = @{
    review = "Sri Lanka has beautiful beaches and friendly people."
    model = "distilbert"
} | ConvertTo-Json

Invoke-RestMethod `
    -Uri "http://127.0.0.1:8000/api/predict" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body
```

### API Constraints

- English-language tourism reviews.
- Maximum 8,000 characters per review.
- Maximum 32 reviews per batch.
- DistilBERT truncates inputs to 256 tokenizer tokens.
- Probability estimates are not guarantees of correctness.
- Artifact presence does not guarantee successful model loading.

### Interactive API Documentation

```text
http://127.0.0.1:8000/docs
```

---

## 🚀 Getting Started

### 01 — Prerequisites

| Requirement | Environment |
|:---|:---|
| Python | 3.13 |
| Node.js | 24 |
| Git | Required |
| GPU | Optional; not required for serving |
| Model artifacts | Required for real inference |
| Docker | Optional |

### 02 — Clone the Repository

```powershell
git clone https://github.com/LithiraLiyanage/Serendib-Sense.git

cd Serendib-Sense
```

Authorized repository access may be required.

### 03 — Create Python Virtual Environment

```powershell
py -3.13 -m venv .venv
```

Activate:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 04 — Install Backend Dependencies

```powershell
python -m pip install -r requirements-api.txt

python -m pip install -r requirements-transformer.txt

python -m pip install -r requirements-dev.txt
```

### 05 — Restore Trained AI Models

The raw datasets and large model files are not distributed
through the GitHub repository.

Users with authorized access to the private Hugging Face
repository can restore the pinned model artifacts.

Install the Hub client if necessary:

```powershell
python -m pip install huggingface_hub
```

Verify access:

```powershell
python -m src.download_models --check-only --prompt-token
```

Download:

```powershell
python -m src.download_models --prompt-token
```

Enter a repository-specific read-only Hugging Face token
when prompted.

Alternatively, restore trusted local model artifacts or
reproduce them using the research pipeline.

### 06 — Start the Backend

```powershell
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

Backend documentation:

```text
http://127.0.0.1:8000/docs
```

### 07 — Download Tourism Photography

If the destination photo assets are not available locally:

```powershell
python scripts/download_premium_photos.py
```

The frontend includes remote image and placeholder fallbacks.

### 08 — Start the Frontend

Open a separate terminal.

```powershell
cd frontend

npm.cmd ci

npm.cmd run dev
```

Open the application:

```text
http://localhost:5173
```

<div align="center">

![Backend](https://img.shields.io/badge/Backend-Port_8000-075B60?style=for-the-badge)
![Frontend](https://img.shields.io/badge/Frontend-Port_5173-E79B20?style=for-the-badge)

</div>

The development frontend uses the API on port 8000 by default.
The backend CORS configuration permits the local development origins.

---

## 🐳 Docker & Containerization

The project supports two container architectures.

### Multi-Container Architecture

```mermaid
flowchart TD

    U["User Browser"]
    N["Nginx + React Container"]
    A["FastAPI Container"]
    M["Mounted AI Model Artifacts"]
    R["Research Reports"]

    U --> N --> A
    M --> A
    R --> A

    style U fill:#E79B20,stroke:#B97912,color:#153E40
    style N fill:#075B60,stroke:#087B7D,color:#FFFFFF
    style A fill:#153E40,stroke:#087B7D,color:#FFFFFF
    style M fill:#E5F0EB,stroke:#087B7D,color:#153E40
    style R fill:#FFF0D2,stroke:#E79B20,color:#754800
```

Build and start:

```bash
docker compose up --build
```

Stop:

```bash
docker compose down
```

The Compose configuration requires model artifacts
for actual model inference.

### Unified Cloud Container

The unified cloud image serves the production React frontend
and FastAPI backend from a single application container.

```mermaid
flowchart TD

    U["Browser"]
    C["Unified Cloud Container"]
    F["React Production Build"]
    A["FastAPI Inference API"]
    D["Automatic Model Download"]
    H["Private Hugging Face Hub"]

    U --> C
    C --> F
    C --> A
    A --- D
    H --> D

    style U fill:#E79B20,stroke:#B97912,color:#153E40
    style C fill:#E5F0EB,stroke:#087B7D,color:#153E40
    style F fill:#075B60,stroke:#087B7D,color:#FFFFFF
    style A fill:#153E40,stroke:#087B7D,color:#FFFFFF
    style D fill:#087B7D,stroke:#075B60,color:#FFFFFF
    style H fill:#FFF0D2,stroke:#E79B20,color:#754800
```

Build:

```bash
docker build -f Dockerfile.cloud -t serendib-sense-cloud .
```

Run after securely setting the `HF_TOKEN` environment variable:

```bash
docker run --rm -p 127.0.0.1:8080:8080 -e HF_TOKEN serendib-sense-cloud
```

Application:

```text
http://localhost:8080
```

### Deployment Status

| Component | Status |
|:---|:---|
| Docker configuration | ✅ Implemented |
| Multi-container verification | ✅ Passed |
| Unified cloud container | ✅ Verified |
| Automatic model retrieval | ✅ Verified |
| Linux cloud inference tests | ✅ Passed |
| Public cloud hosting | ⏸️ Deferred |
| Public production URL | Not available |

> The project is cloud-container verified but is not currently
> published as a public production service.

---

## 🔄 CI & Automated Quality Assurance

SerendibSense uses three GitHub Actions workflows.

```mermaid
flowchart TD

    A["GitHub Repository"]
    B["Software CI"]
    C["Docker CI"]
    D["Cloud CI"]

    E["Python Automated Tests"]
    F["Frontend Lint & Build"]
    G["Docker Compose Build"]
    H["Container Smoke Tests"]
    I["Unified Cloud Image"]
    J["Manual Real Model Verification"]

    A --> B
    A --> C
    A --> D

    B --> E
    B --> F

    C --> G
    C --> H

    D --> I
    D --> J

    style A fill:#153E40,stroke:#075B60,color:#FFFFFF
    style B fill:#075B60,stroke:#087B7D,color:#FFFFFF
    style C fill:#087B7D,stroke:#075B60,color:#FFFFFF
    style D fill:#E79B20,stroke:#B97912,color:#153E40
```

| Workflow | Responsibilities |
|:---|:---|
| Software CI | Artifact-independent Python tests, ESLint and frontend build |
| Docker CI | Compose validation, container builds and smoke tests |
| Cloud CI | Unified image build and cloud application verification |
| Manual Cloud CI | Secure model retrieval and real-model prediction tests |

The standard CI workflow does not download private model artifacts.

The manually triggered Cloud CI workflow uses the GitHub
Actions `HF_TOKEN` secret to retrieve the models and
verify real inference.

### 🧪 Verified Test Results

| Testing Category | Result |
|:---|---:|
| Preprocessing tests | 8/8 |
| Backend automated tests | 17/17 |
| Real model integration tests | 7/7 |
| **Total Python tests** | **32/32** |

Additional verified checks include:

- Frontend ESLint.
- TypeScript compilation.
- Vite production build.
- Docker Compose smoke testing.
- Unified cloud container testing.
- Real AI inference in Linux CI.

### Run Tests Locally

Artifact-independent tests:

```powershell
python -m pytest tests -m "not integration" -v
```

Real model integration tests:

```powershell
python -m pytest tests -m integration -v
```

Frontend quality checks:

```powershell
cd frontend

npm.cmd run lint

npm.cmd run build
```

The real model integration suite requires the trained model artifacts
and transformer inference dependencies.

---

## 🔬 Reproducing the Research

Use the original validated dataset snapshot and environment
where possible.

The original full dependency freeze is Windows-oriented.

### Classical Machine Learning Pipeline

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

### Transformer Training

The transformer research uses
`distilbert/distilbert-base-uncased`.

The training export includes training and validation records only.

The class mapping is:

```text
negative = 0
neutral  = 1
positive = 2
```

Use the original Kaggle training notebook and dataset snapshot
to reproduce the fine-tuning experiment.

Save the resulting model and tokenizer under:

```text
models/transformer/
```

The original training notebook and exact dataset revision are
required for full research reproduction. They are not supplied
by the commands above.

### Final Evaluation

After preparing the required trained artifacts:

```powershell
python -m src.final_research_evaluation
```

### Inference Benchmark

```powershell
python -m src.benchmark_inference
```

Compare the resulting metrics and recorded test-ID fingerprint.

Different source dataset revisions, software versions or
training configurations may produce different results.

---

## 📂 Project Structure

```text
Serendib-Sense/
│
├── .github/
│   └── workflows/
│       ├── ci.yml
│       ├── docker-ci.yml
│       └── cloud-ci.yml
│
├── backend/
│   ├── main.py
│   ├── cloud_app.py
│   └── Dockerfile
│
├── frontend/
│   ├── public/
│   │   └── brand/
│   │       ├── logo.webp
│   │       ├── mark.png
│   │       └── destination photographs
│   ├── src/
│   │   ├── App.tsx
│   │   ├── AdvancedPages.tsx
│   │   ├── PerformanceChart.tsx
│   │   ├── PremiumTravel.tsx
│   │   ├── premiumPhotos.ts
│   │   ├── brand.css
│   │   ├── premium.css
│   │   └── top-navigation.css
│   ├── Dockerfile
│   ├── nginx.conf
│   └── package.json
│
├── src/
│   ├── prepare_data.py
│   ├── eda.py
│   ├── preprocess.py
│   ├── train.py
│   ├── benchmark.py
│   ├── optimize.py
│   ├── evaluate.py
│   ├── predict.py
│   ├── explain.py
│   ├── export_transformer_data.py
│   ├── transformer_predict.py
│   ├── final_research_evaluation.py
│   ├── benchmark_inference.py
│   └── download_models.py
│
├── data/                     # Local datasets
├── models/                   # Local trained artifacts
├── notebooks/                # Research notebooks
│
├── reports/
│   ├── figures/
│   ├── final_research_results.json
│   └── inference_benchmark.json
│
├── research/
│   ├── experiment_log.md
│   └── literature_review.md
│
├── docs/
│   ├── dataset_card.md
│   ├── model_card.md
│   ├── docker_deployment.md
│   ├── brand_photo_credits.md
│   └── premium_photo_credits.md
│
├── scripts/
├── tests/
│
├── compose.yaml
├── Dockerfile.cloud
├── Dockerfile.cloud.dockerignore
├── requirements.txt
├── requirements-api.txt
├── requirements-transformer.txt
├── requirements-dev.txt
├── pytest.ini
├── LICENSE
└── README.md
```

---

## 📖 Research Documentation

| Document | Description |
|:---|:---|
| 📚 [Dataset Card](docs/dataset_card.md) | Dataset sources, processing and limitations |
| 🧠 [Model Card](docs/model_card.md) | Model characteristics and intended use |
| 🧪 [Experiment Log](research/experiment_log.md) | Research experiments and observations |
| 📖 [Literature Review](research/literature_review.md) | Related literature and research foundations |
| 📊 [Final Evaluation](reports/final_research_results.json) | Held-out test evaluation metrics |
| ⚡ [Inference Benchmark](reports/inference_benchmark.json) | CPU performance measurements |
| 🐳 [Docker Documentation](docs/docker_deployment.md) | Container setup and deployment procedures |
| 📸 [Photography Credits](docs/premium_photo_credits.md) | Image attribution and licensing |

---

## 🛡️ Responsible AI & Limitations

SerendibSense is developed as a research prototype with an emphasis
on transparent evaluation and responsible interpretation.

### Current Limitations

- English-language tourism reviews only.
- Sinhala and Tamil sentiment analysis have not been validated.
- Star-rating-derived labels may disagree with textual sentiment.
- Positive reviews are substantially overrepresented.
- Neutral sentiment prediction remains challenging.
- Review-level splits do not guarantee separation by destination,
  author or time.
- Probability estimates have not been independently calibrated.
- Transformer inputs may be truncated.
- Explainability is currently limited to Logistic Regression.
- Production-scale traffic and security have not been validated.
- Public cloud deployment is currently deferred.

### Responsible Usage

The platform is intended for research, education, experimentation
and exploratory tourism feedback analysis.

It should not be used as the sole basis for consequential operational
decisions, individual profiling, automated punitive actions or
other high-impact decisions.

Predictions should be interpreted alongside human judgment,
context and known model limitations.

---

## 🗺️ Future Development Roadmap

The following areas represent potential future research
and engineering extensions.

- [ ] Independently annotated human sentiment evaluation.
- [ ] Sinhala and Tamil multilingual sentiment analysis.
- [ ] Aspect-based sentiment analysis.
- [ ] Tourism topic discovery.
- [ ] Destination-specific evaluation.
- [ ] Temporal sentiment trend analysis.
- [ ] Cross-destination generalization experiments.
- [ ] Advanced transformer explainability.
- [ ] Probability calibration and uncertainty estimation.
- [ ] Active learning for minority sentiment classes.
- [ ] Scalable batch-processing pipelines.
- [ ] Production authentication and rate limiting.
- [ ] Public cloud deployment and monitoring.
- [ ] Expanded academic research documentation.

These features are proposed extensions and are not
represented as currently implemented capabilities.

---

## 📚 Academic References

### Dataset Sources

1. Sewwandi, T. (2023).
   *Tourism and Travel Reviews: Sri Lankan Destinations, Version 1.*
   Mendeley Data.

   DOI: [10.17632/2nbvx5m4hs.1](https://doi.org/10.17632/2nbvx5m4hs.1)

2. Abaiyan et al. (2026).
   *Sri Lankan Tourism Review Sentiment-Rating Incongruence Dataset,
   Version 1.0.0.*

   DOI: [10.57967/hf/9407](https://doi.org/10.57967/hf/9407)

Both source datasets are identified as CC BY 4.0 in the project
dataset documentation.

### Research Foundations

- Vaswani et al. (2017).
  [Attention Is All You Need](https://arxiv.org/abs/1706.03762).

- Devlin et al. (2019).
  [BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding](https://arxiv.org/abs/1810.04805).

- Sanh et al. (2019).
  [DistilBERT, a distilled version of BERT: smaller, faster, cheaper and lighter](https://arxiv.org/abs/1910.01108).

- Pedregosa et al. (2011).
  [Scikit-learn: Machine Learning in Python](https://jmlr.org/papers/v12/pedregosa11a.html).

Additional references and literature analysis are available in the
[project literature review](research/literature_review.md).

---

## 👨‍💻 Developer

<div align="center">

<img src="https://github.com/LithiraLiyanage.png" width="120" alt="Lithira Liyanage GitHub profile"/>

### Lithira Liyanage

**IT Undergraduate · AI & Machine Learning Enthusiast**

*Artificial Intelligence | Research Engineering | Software Engineering*

Passionate about artificial intelligence, machine learning,
natural language processing and research-driven software engineering.

Interested in developing intelligent systems, exploring emerging
AI technologies and building practical solutions through
research and experimentation.

<br/>

[![GitHub](https://img.shields.io/badge/GitHub-LithiraLiyanage-075B60?style=for-the-badge&logo=github&logoColor=white)](https://github.com/LithiraLiyanage)

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect_with_me-087B7D?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/lithira-liyanage-667b99403/)

[![Portfolio](https://img.shields.io/badge/Portfolio-Explore_my_work-E79B20?style=for-the-badge&logo=vercel&logoColor=white)](https://lithira-liyanage.vercel.app/)

[![Medium](https://img.shields.io/badge/Medium-Research_%26_Articles-153E40?style=for-the-badge&logo=medium&logoColor=white)](https://medium.com/@lithiraliyanage666)

[![Hugging Face](https://img.shields.io/badge/Hugging_Face-lithira26-E79B20?style=for-the-badge&logo=huggingface&logoColor=white)](https://huggingface.co/lithira26)

</div>

---

## 📜 License & Attribution

### Source Code

The project source code is distributed under the
[MIT License](LICENSE).

Copyright © 2026 Lithira Liyanage.

### Datasets

The source datasets retain their respective licenses.
See the [dataset card](docs/dataset_card.md) for attribution,
source information and transformations.

### Model Artifacts

Trained model artifacts and upstream dependencies are subject
to their applicable licensing and distribution terms.

### Photography

The tourism photographs used throughout SerendibSense
are sourced from Wikimedia Commons.

The photographs retain their individual Creative Commons licenses.
Their licenses are separate from the MIT license covering the project code.

Complete photographer attribution, source links and license information:

- [Brand Photography Credits](docs/brand_photo_credits.md)
- [Premium Photography Credits](docs/premium_photo_credits.md)

No endorsement by the photographers or dataset creators is implied.

### README Resources

- [Shields.io](https://shields.io/) — Technology and status badges.
- [Readme Typing SVG](https://github.com/DenverCoder1/readme-typing-svg) — Animated header.
- [Skill Icons](https://skillicons.dev/) — Technology icons.
- [Mermaid](https://mermaid.js.org/) — Architecture diagrams.

---

<div align="center">

<img src="frontend/public/brand/mark.png" width="85" alt="SerendibSense brand symbol"/>

## 🌴 Intelligence in Every Journey

**Research-driven AI. Meaningful insights. Inspired by Sri Lanka.**

<img src="https://readme-typing-svg.demolab.com?font=Georgia&size=19&duration=3500&pause=1500&color=E79B20&center=true&vCenter=true&width=700&height=55&lines=Explore.+Analyze.+Understand.;Artificial+Intelligence+Meets+Tourism.;Built+with+Curiosity+and+Research.;Proudly+Inspired+by+Sri+Lanka." alt="SerendibSense closing animation"/>

<br/>

**Designed and developed by Lithira Liyanage**

🇱🇰 Sri Lanka

⭐ If you find this project interesting, consider starring the repository
when it is publicly accessible.

<br/>

![Made in Sri Lanka](https://img.shields.io/badge/Made_in-Sri_Lanka-E79B20?style=for-the-badge)
![Research Driven](https://img.shields.io/badge/Research-Driven-075B60?style=for-the-badge)
![Built with Passion](https://img.shields.io/badge/Built_with-Passion-087B7D?style=for-the-badge)

<sub>© 2026 SerendibSense · Sri Lankan Tourism Intelligence</sub>

</div>