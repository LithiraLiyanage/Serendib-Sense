import json
import hashlib
import time

from pathlib import Path

import joblib
import pandas as pd
import seaborn as sns
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    f1_score,
    classification_report,
    confusion_matrix
)

from src.transformer_predict import (
    load_transformer,
    predict_batch
)


# PROJECT CONFIGURATION

ROOT = Path(__file__).resolve().parents[1]

DATA_DIR = ROOT / "data" / "processed"
MODEL_DIR = ROOT / "models"
REPORT_DIR = ROOT / "reports"
FIGURE_DIR = REPORT_DIR / "figures"

LABELS = ["negative", "neutral", "positive"]

BATCH_SIZE = 8


# LOAD FIXED TEST DATASET

def load_test_data():

    reviews = pd.read_csv(
        DATA_DIR / "reviews.csv",
        dtype={"review_id": str}
    )

    splits = pd.read_csv(
        DATA_DIR / "splits.csv",
        dtype={"review_id": str}
    )

    assert reviews["review_id"].is_unique
    assert splits["review_id"].is_unique

    assert set(reviews["review_id"]) == set(
        splits["review_id"]
    )

    data = reviews.merge(
        splits,
        on="review_id",
        validate="one_to_one"
    )

    assert data["split"].value_counts().to_dict() == {
        "train": 11303,
        "validation": 2422,
        "test": 2423
    }

    test = data[data["split"] == "test"].copy()

    assert test["review_text"].notna().all()
    assert test["sentiment"].isin(LABELS).all()

    return test.sort_values(
        "review_id"
    ).reset_index(drop=True)


# CALCULATE RESEARCH METRICS

def calculate_metrics(actual, predicted):

    return {
        "accuracy": float(
            accuracy_score(actual, predicted)
        ),
        "balanced_accuracy": float(
            balanced_accuracy_score(actual, predicted)
        ),
        "macro_f1": float(
            f1_score(
                actual, predicted,
                labels=LABELS,
                average="macro",
                zero_division=0
            )
        ),
        "weighted_f1": float(
            f1_score(
                actual, predicted,
                labels=LABELS,
                average="weighted",
                zero_division=0
            )
        ),
        "classification_report": classification_report(
            actual, predicted,
            labels=LABELS,
            output_dict=True,
            zero_division=0
        ),
        "confusion_matrix": confusion_matrix(
            actual, predicted,
            labels=LABELS
        ).tolist()
    }


# DISTILBERT BATCH EVALUATION

def evaluate_transformer(reviews):

    load_transformer()

    predictions = []

    for index in range(0, len(reviews), BATCH_SIZE):

        batch = reviews[index:index + BATCH_SIZE]

        results = predict_batch(batch)

        predictions.extend([
            result["sentiment"]
            for result in results
        ])

        print(
            f"\rEvaluated: {len(predictions):,}/{len(reviews):,}",
            end="",
            flush=True
        )

    print()

    return predictions


# CREATE RESEARCH VISUALIZATIONS

def create_figures(results):

    FIGURE_DIR.mkdir(parents=True, exist_ok=True)

    comparison = pd.DataFrame({

        model: {
            "Accuracy": metrics["accuracy"],
            "Macro F1": metrics["macro_f1"],
            "Weighted F1": metrics["weighted_f1"],
            "Balanced Accuracy": metrics["balanced_accuracy"]
        }

        for model, metrics in results.items()

    }).T

    comparison.plot(
        kind="bar",
        figsize=(13, 7),
        color=[
            "#2563EB",
            "#7C3AED",
            "#059669",
            "#EA580C"
        ]
    )

    plt.title(
        "Serendib Sense - Final Test Performance",
        fontsize=18,
        fontweight="bold"
    )

    plt.ylabel("Score")
    plt.ylim(0, 1.1)
    plt.xticks(rotation=0)
    plt.tight_layout()

    plt.savefig(
        FIGURE_DIR / "11_final_model_comparison.png",
        dpi=300
    )

    plt.close()

    # CONFUSION MATRICES

    fig, axes = plt.subplots(
        1, len(results),
        figsize=(17, 5)
    )

    for ax, (name, metrics) in zip(
        axes, results.items()
    ):

        sns.heatmap(
            metrics["confusion_matrix"],
            annot=True,
            fmt="d",
            cmap="Blues",
            xticklabels=LABELS,
            yticklabels=LABELS,
            ax=ax
        )

        ax.set_title(name)
        ax.set_xlabel("Predicted Sentiment")
        ax.set_ylabel("Rating-derived Label")

    plt.tight_layout()

    plt.savefig(
        FIGURE_DIR / "12_final_confusion_matrices.png",
        dpi=300
    )

    plt.close()

    # PER-CLASS F1 PERFORMANCE

    class_scores = pd.DataFrame({

        name: {
            label: metrics["classification_report"]
            [label]["f1-score"]

            for label in LABELS
        }

        for name, metrics in results.items()
    })

    class_scores.plot(
        kind="bar",
        figsize=(12, 7),
        color=["#64748B", "#2563EB", "#16A34A"]
    )

    plt.title(
        "Per-Class F1 Score Comparison",
        fontsize=17,
        fontweight="bold"
    )

    plt.ylabel("F1 Score")
    plt.ylim(0, 1.1)
    plt.xticks(rotation=0)
    plt.tight_layout()

    plt.savefig(
        FIGURE_DIR / "13_final_class_performance.png",
        dpi=300
    )

    plt.close()


# MAIN EVALUATION ENGINE

def main():

    print("=" * 70)
    print("SERENDIB SENSE - FINAL RESEARCH EVALUATION")
    print("=" * 70)

    test = load_test_data()

    reviews = test["review_text"].tolist()
    actual = test["sentiment"].tolist()

    print(f"\nTest Records: {len(reviews):,}")

    results = {}

    prediction_table = test[[
        "review_id",
        "review_text",
        "sentiment"
    ]].copy()

    models = {
        "Logistic Regression":
            MODEL_DIR / "best_model.joblib",

        "Optimized Hybrid":
            MODEL_DIR / "optimized_model.joblib"
    }

    # EVALUATE CLASSICAL MODELS

    for name, path in models.items():

        print(f"\nEvaluating: {name}")

        model = joblib.load(path)

        start = time.perf_counter()

        predictions = model.predict(reviews).tolist()

        elapsed = time.perf_counter() - start

        results[name] = calculate_metrics(
            actual,
            predictions
        )

        results[name]["prediction_seconds"] = elapsed

        prediction_table[name] = predictions

        print("Evaluation Completed!")

    # EVALUATE DISTILBERT

    print("\nEvaluating: DistilBERT")

    load_transformer()

    start = time.perf_counter()

    predictions = evaluate_transformer(reviews)

    elapsed = time.perf_counter() - start

    results["DistilBERT"] = calculate_metrics(
        actual,
        predictions
    )

    results["DistilBERT"]["prediction_seconds"] = elapsed

    prediction_table["DistilBERT"] = predictions

    # FINAL PERFORMANCE TABLE

    comparison = pd.DataFrame([

        {
            "Model": name,
            "Accuracy": metrics["accuracy"],
            "Macro F1": metrics["macro_f1"],
            "Weighted F1": metrics["weighted_f1"],
            "Balanced Accuracy": metrics["balanced_accuracy"]
        }

        for name, metrics in results.items()

    ])

    print("\n" + "=" * 70)
    print("FINAL TEST PERFORMANCE COMPARISON")
    print("=" * 70)

    print(
        comparison.to_string(
            index=False,
            float_format=lambda x: f"{x:.4f}"
        )
    )

    # SAVE RESEARCH REPORT

    report = {
        "evaluation_split": "test",
        "label_source": "rating",
        "test_records": len(test),
        "test_id_fingerprint": hashlib.sha256(
            "\n".join(test["review_id"]).encode("utf-8")
        ).hexdigest(),
        "model_selection_metric": "validation_macro_f1",
        "device": "cpu",
        "transformer_batch_size": BATCH_SIZE,
        "labels": LABELS,
        "models": results
    }

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    report_path = REPORT_DIR / "final_research_results.json"

    report_path.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8"
    )

    prediction_table.to_csv(
        DATA_DIR / "final_test_predictions.csv",
        index=False,
        encoding="utf-8"
    )

    create_figures(results)

    print(f"\nReport Saved: {report_path}")

    print("\n" + "=" * 70)
    print("FINAL RESEARCH EVALUATION COMPLETED!")
    print("=" * 70)


if __name__ == "__main__":

    main()