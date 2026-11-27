import json
import time
import joblib

from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.dummy import DummyClassifier
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.calibration import CalibratedClassifierCV

from sklearn.metrics import (
    accuracy_score,
    f1_score,
    classification_report
)


# ==========================================
# PROJECT CONFIGURATION
# ==========================================

ROOT_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = ROOT_DIR / "data/processed/reviews.csv"

SPLIT_PATH = ROOT_DIR / "data/processed/splits.csv"

MODEL_DIR = ROOT_DIR / "models"

REPORT_DIR = ROOT_DIR / "reports"

FIGURE_DIR = REPORT_DIR / "figures"

MODEL_DIR.mkdir(parents=True, exist_ok=True)
FIGURE_DIR.mkdir(parents=True, exist_ok=True)

RANDOM_STATE = 42

LABELS = ["negative", "neutral", "positive"]


# ==========================================
# TF-IDF PIPELINE
# ==========================================

def create_pipeline(classifier):

    return Pipeline([

        (
            "tfidf",
            TfidfVectorizer(
                max_features=30000,
                ngram_range=(1, 2),
                min_df=2,
                sublinear_tf=True,
                lowercase=True
            )
        ),

        (
            "classifier",
            classifier
        )

    ])


# ==========================================
# LOAD FIXED DATASET SPLITS
# ==========================================

df = pd.read_csv(
    DATA_PATH,
    dtype={"review_id": str}
)

splits = pd.read_csv(
    SPLIT_PATH,
    dtype={"review_id": str}
)

df = df.merge(
    splits,
    on="review_id",
    how="inner",
    validate="one_to_one"
)

assert len(df) == len(splits)

train_df = df[df["split"] == "train"]

val_df = df[df["split"] == "validation"]

X_train = train_df["review_text"]
y_train = train_df["sentiment"]

X_val = val_df["review_text"]
y_val = val_df["sentiment"]


# ==========================================
# DEFINE MACHINE LEARNING MODELS
# ==========================================

models = {

    "Dummy Classifier": DummyClassifier(
        strategy="most_frequent"
    ),

    "Naive Bayes": create_pipeline(
        MultinomialNB(
            alpha=0.5
        )
    ),

    "Logistic Regression": create_pipeline(
        LogisticRegression(
            max_iter=2000,
            class_weight="balanced",
            random_state=RANDOM_STATE
        )
    ),

    "Calibrated Linear SVM": CalibratedClassifierCV(
        estimator=create_pipeline(
            LinearSVC(
                C=1.0,
                class_weight="balanced",
                random_state=RANDOM_STATE,
                max_iter=5000
            )
        ),
        method="sigmoid",
        cv=3
    )

}


# ==========================================
# MODEL TRAINING AND BENCHMARKING
# ==========================================

results = []

best_model = None
best_model_name = None
best_macro_f1 = -1


print("=" * 65)
print("SERENDIB SENSE - AI MODEL BENCHMARKING")
print("=" * 65)

print(f"\nTraining Records: {len(train_df):,}")
print(f"Validation Records: {len(val_df):,}")


for model_name, model in models.items():

    print("\n" + "-" * 65)
    print(f"Training: {model_name}")
    print("-" * 65)

    start_time = time.perf_counter()

    model.fit(X_train, y_train)

    training_time = (
        time.perf_counter() - start_time
    )

    prediction_start = time.perf_counter()

    predictions = model.predict(X_val)

    prediction_time = (
        time.perf_counter() - prediction_start
    )

    accuracy = accuracy_score(
        y_val,
        predictions
    )

    macro_f1 = f1_score(
        y_val,
        predictions,
        labels=LABELS,
        average="macro",
        zero_division=0
    )

    weighted_f1 = f1_score(
        y_val,
        predictions,
        labels=LABELS,
        average="weighted",
        zero_division=0
    )

    report = classification_report(
        y_val,
        predictions,
        labels=LABELS,
        output_dict=True,
        zero_division=0
    )

    result = {
        "model": model_name,
        "accuracy": float(accuracy),
        "macro_f1": float(macro_f1),
        "weighted_f1": float(weighted_f1),
        "training_time_seconds": training_time,
        "prediction_time_seconds": prediction_time,
        "classification_report": report
    }

    results.append(result)

    print(f"Accuracy: {accuracy * 100:.2f}%")
    print(f"Macro F1-score: {macro_f1:.4f}")
    print(f"Weighted F1-score: {weighted_f1:.4f}")
    print(f"Training Time: {training_time:.2f}s")

    print(
        classification_report(
            y_val,
            predictions,
            labels=LABELS,
            zero_division=0
        )
    )

    # Select best non-dummy model
    if (
        model_name != "Dummy Classifier"
        and macro_f1 > best_macro_f1
    ):

        best_macro_f1 = macro_f1
        best_model = model
        best_model_name = model_name


# ==========================================
# MODEL COMPARISON RESULTS
# ==========================================

results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    by="macro_f1",
    ascending=False
)

print("\n" + "=" * 65)
print("FINAL MODEL COMPARISON")
print("=" * 65)

print(
    results_df[
        [
            "model",
            "accuracy",
            "macro_f1",
            "weighted_f1",
            "training_time_seconds"
        ]
    ].to_string(index=False)
)


# ==========================================
# SAVE BEST VALIDATION MODEL
# ==========================================

BEST_MODEL_PATH = MODEL_DIR / "best_model.joblib"

joblib.dump(
    best_model,
    BEST_MODEL_PATH
)

print("\nBest Validation Model:", best_model_name)

print(
    f"Best Macro F1-score: "
    f"{best_macro_f1:.4f}"
)

print("Best Model Saved:", BEST_MODEL_PATH)


# ==========================================
# SAVE BENCHMARK REPORT
# ==========================================

benchmark_report = {

    "evaluation_split": "validation",

    "label_source": "rating",

    "random_state": RANDOM_STATE,

    "selection_metric": "macro_f1",

    "best_model": best_model_name,

    "best_macro_f1": float(best_macro_f1),

    "results": results

}

REPORT_PATH = REPORT_DIR / "model_benchmark.json"

REPORT_PATH.write_text(
    json.dumps(benchmark_report, indent=4),
    encoding="utf-8"
)


# ==========================================
# GENERATE RESEARCH CHART
# ==========================================

chart_df = results_df.sort_values(
    by="macro_f1"
)

fig, ax = plt.subplots(figsize=(12, 7))

bars = ax.barh(
    chart_df["model"],
    chart_df["macro_f1"],
    color=[
        "#16A34A" if name == best_model_name
        else "#64748B"
        for name in chart_df["model"]
    ]
)

ax.bar_label(
    bars,
    fmt="%.4f",
    padding=5
)

ax.set_xlim(0, 1.1)

ax.set_title(
    "Serendib Sense AI - Model Benchmark",
    fontsize=18,
    fontweight="bold"
)

ax.set_xlabel("Validation Macro F1-score")

ax.grid(
    axis="x",
    alpha=0.2
)

plt.tight_layout()

plt.savefig(
    FIGURE_DIR / "07_model_comparison.png",
    dpi=300
)

plt.close()

print("\nBenchmark Report Saved:", REPORT_PATH)

print("\nTest dataset remains untouched.")

print("\n" + "=" * 65)
print("MODEL BENCHMARKING COMPLETED SUCCESSFULLY!")
print("=" * 65)