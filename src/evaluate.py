import json
import joblib
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path

from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    f1_score,
    classification_report,
    confusion_matrix
)


# ==========================================
# PROJECT CONFIGURATION
# ==========================================

ROOT_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = ROOT_DIR / "data/processed/reviews.csv"
SPLIT_PATH = ROOT_DIR / "data/processed/splits.csv"

MODEL_PATH = ROOT_DIR / "models/best_model.joblib"

BENCHMARK_PATH = ROOT_DIR / "reports/model_benchmark.json"

REPORT_DIR = ROOT_DIR / "reports"
FIGURE_DIR = REPORT_DIR / "figures"

LABELS = ["negative", "neutral", "positive"]

FIGURE_DIR.mkdir(parents=True, exist_ok=True)


def main():

    print("=" * 65)
    print("SERENDIB SENSE - FINAL MODEL EVALUATION")
    print("=" * 65)

    # ==========================================
    # 01. LOAD DATASET
    # ==========================================

    df = pd.read_csv(
        DATA_PATH,
        dtype={"review_id": str}
    )

    splits = pd.read_csv(
        SPLIT_PATH,
        dtype={"review_id": str}
    )

    assert set(df["review_id"]) == set(
        splits["review_id"]
    )

    df = df.merge(
        splits,
        on="review_id",
        validate="one_to_one"
    )

    train_df = df[df["split"] == "train"]

    test_df = df[
        df["split"] == "test"
    ].copy()

    assert not test_df.empty

    X_test = test_df["review_text"]
    y_test = test_df["sentiment"]

    print(f"\nTest Records: {len(test_df):,}")

    # ==========================================
    # 02. LOAD SELECTED MODEL
    # ==========================================

    benchmark = json.loads(
        BENCHMARK_PATH.read_text(
            encoding="utf-8"
        )
    )

    model_name = benchmark["best_model"]

    model = joblib.load(MODEL_PATH)

    print(f"Selected Model: {model_name}")

    # ==========================================
    # 03. MAKE TEST PREDICTIONS
    # ==========================================

    predictions = model.predict(X_test)

    probabilities = model.predict_proba(X_test)

    # ==========================================
    # 04. CALCULATE METRICS
    # ==========================================

    accuracy = accuracy_score(
        y_test,
        predictions
    )

    balanced_accuracy = balanced_accuracy_score(
        y_test,
        predictions
    )

    macro_f1 = f1_score(
        y_test,
        predictions,
        labels=LABELS,
        average="macro",
        zero_division=0
    )

    weighted_f1 = f1_score(
        y_test,
        predictions,
        labels=LABELS,
        average="weighted",
        zero_division=0
    )

    report = classification_report(
        y_test,
        predictions,
        labels=LABELS,
        output_dict=True,
        zero_division=0
    )

    print("\n" + "-" * 65)
    print("FINAL TEST RESULTS")
    print("-" * 65)

    print(f"Accuracy: {accuracy * 100:.2f}%")

    print(
        f"Balanced Accuracy: "
        f"{balanced_accuracy * 100:.2f}%"
    )

    print(f"Macro F1-score: {macro_f1:.4f}")

    print(f"Weighted F1-score: {weighted_f1:.4f}")

    print("\nClassification Report:")

    print(
        classification_report(
            y_test,
            predictions,
            labels=LABELS,
            zero_division=0
        )
    )

    # ==========================================
    # 05. MAJORITY CLASS BASELINE
    # ==========================================

    majority_class = (
        train_df["sentiment"].mode()[0]
    )

    baseline_predictions = [
        majority_class
    ] * len(test_df)

    baseline_accuracy = accuracy_score(
        y_test,
        baseline_predictions
    )

    baseline_macro_f1 = f1_score(
        y_test,
        baseline_predictions,
        labels=LABELS,
        average="macro",
        zero_division=0
    )

    print("\nTest Majority Baseline")

    print(
        f"Baseline Accuracy: "
        f"{baseline_accuracy * 100:.2f}%"
    )

    print(
        f"Baseline Macro F1: "
        f"{baseline_macro_f1:.4f}"
    )

    # ==========================================
    # 06. CONFUSION MATRIX
    # ==========================================

    cm = confusion_matrix(
        y_test,
        predictions,
        labels=LABELS
    )

    print("\nConfusion Matrix:")
    print(cm)

    plt.figure(figsize=(9, 7))

    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues",
        xticklabels=LABELS,
        yticklabels=LABELS,
        linewidths=1,
        square=True
    )

    plt.title(
        "Serendib Sense AI - Test Confusion Matrix",
        fontsize=16,
        fontweight="bold"
    )

    plt.xlabel("Predicted Sentiment")
    plt.ylabel("Rating-derived Label")

    plt.tight_layout()

    plt.savefig(
        FIGURE_DIR / "08_confusion_matrix.png",
        dpi=300
    )

    plt.close()

    # ==========================================
    # 07. PER-CLASS PERFORMANCE CHART
    # ==========================================

    performance_df = pd.DataFrame({

        "Precision": [
            report[label]["precision"]
            for label in LABELS
        ],

        "Recall": [
            report[label]["recall"]
            for label in LABELS
        ],

        "F1-score": [
            report[label]["f1-score"]
            for label in LABELS
        ]

    }, index=LABELS)

    ax = performance_df.plot(
        kind="bar",
        figsize=(11, 7),
        color=[
            "#2563EB",
            "#9333EA",
            "#16A34A"
        ]
    )

    ax.set_title(
        "Sentiment Classification Performance",
        fontsize=16,
        fontweight="bold"
    )

    ax.set_ylabel("Score")
    ax.set_xlabel("Sentiment Class")
    ax.set_ylim(0, 1.1)

    plt.xticks(rotation=0)
    plt.tight_layout()

    plt.savefig(
        FIGURE_DIR / "09_class_performance.png",
        dpi=300
    )

    plt.close()

    # ==========================================
    # 08. ERROR ANALYSIS
    # ==========================================

    test_df["predicted_sentiment"] = predictions

    test_df["model_score"] = probabilities.max(
        axis=1
    )

    errors = test_df[
        test_df["sentiment"]
        != test_df["predicted_sentiment"]
    ].copy()

    correct_count = len(test_df) - len(errors)

    print("\n" + "-" * 65)
    print("ERROR ANALYSIS")
    print("-" * 65)

    print(f"Correct Predictions: {correct_count:,}")

    print(
        f"Incorrect Predictions: {len(errors):,}"
    )

    error_summary = (
        errors.groupby([
            "sentiment",
            "predicted_sentiment"
        ])
        .size()
        .reset_index(name="count")
        .sort_values(
            "count",
            ascending=False
        )
    )

    print("\nMost Common Errors:")

    print(
        error_summary.to_string(index=False)
    )

    # Save local error records
    ERROR_PATH = (
        ROOT_DIR
        / "data/processed/prediction_errors.csv"
    )

    errors[[
        "review_id",
        "review_text",
        "sentiment",
        "predicted_sentiment",
        "model_score"

    ]].to_csv(
        ERROR_PATH,
        index=False,
        encoding="utf-8"
    )

    # ==========================================
    # 09. SAVE FINAL EVALUATION REPORT
    # ==========================================

    results = {

        "model": model_name,
        "evaluation_split": "test",
        "label_source": "rating",

        "test_records": len(test_df),

        "accuracy": float(accuracy),

        "balanced_accuracy": float(
            balanced_accuracy
        ),

        "macro_f1": float(macro_f1),

        "weighted_f1": float(weighted_f1),

        "correct_predictions": correct_count,

        "incorrect_predictions": len(errors),

        "baseline": {
            "accuracy": float(
                baseline_accuracy
            ),
            "macro_f1": float(
                baseline_macro_f1
            )
        },

        "classification_report": report,

        "confusion_matrix": {
            "labels": LABELS,
            "matrix": cm.tolist()
        },

        "error_summary": (
            error_summary.to_dict(
                orient="records"
            )
        )
    }

    REPORT_PATH = (
        REPORT_DIR / "final_evaluation.json"
    )

    REPORT_PATH.write_text(
        json.dumps(results, indent=4),
        encoding="utf-8"
    )

    print("\nEvaluation Report:", REPORT_PATH)

    print("Local Error Records:", ERROR_PATH)

    print("\n" + "=" * 65)

    print(
        "FINAL MODEL EVALUATION "
        "COMPLETED SUCCESSFULLY!"
    )

    print("=" * 65)


if __name__ == "__main__":
    main()