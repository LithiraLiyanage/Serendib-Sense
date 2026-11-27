import json
import joblib
import pandas as pd

from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.dummy import DummyClassifier
from sklearn.pipeline import Pipeline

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

MODEL_PATH = ROOT_DIR / "models/sentiment_model.joblib"

REPORT_PATH = ROOT_DIR / "reports/training_metrics.json"

RANDOM_STATE = 42

LABELS = ["negative", "neutral", "positive"]


# ==========================================
# MAIN TRAINING PIPELINE
# ==========================================

def main():

    print("=" * 60)
    print("SERENDIB SENSE - MACHINE LEARNING TRAINING")
    print("=" * 60)

    # 01. Load processed dataset
    df = pd.read_csv(
        DATA_PATH,
        dtype={"review_id": str}
    )

    print(f"\nTotal Records: {len(df):,}")

    # Validate dataset
    assert df["review_id"].is_unique

    assert set(df["sentiment"].unique()) == set(LABELS)

    assert df["review_text"].notna().all()

    # ==========================================
    # 02. DATASET SPLITTING
    # ==========================================

    train_df, temp_df = train_test_split(
        df,
        test_size=0.30,
        random_state=RANDOM_STATE,
        stratify=df["sentiment"]
    )

    val_df, test_df = train_test_split(
        temp_df,
        test_size=0.50,
        random_state=RANDOM_STATE,
        stratify=temp_df["sentiment"]
    )

    print("\nDataset Splitting Completed!")

    print(f"Training Records: {len(train_df):,}")
    print(f"Validation Records: {len(val_df):,}")
    print(f"Testing Records: {len(test_df):,}")

    # Ensure record IDs do not overlap
    train_ids = set(train_df["review_id"])
    val_ids = set(val_df["review_id"])
    test_ids = set(test_df["review_id"])

    assert train_ids.isdisjoint(val_ids)
    assert train_ids.isdisjoint(test_ids)
    assert val_ids.isdisjoint(test_ids)

    # Save dataset split assignments
    split_df = pd.concat([
        train_df[["review_id"]].assign(split="train"),
        val_df[["review_id"]].assign(split="validation"),
        test_df[["review_id"]].assign(split="test")
    ])

    split_df.to_csv(
        SPLIT_PATH,
        index=False
    )

    # ==========================================
    # 03. INPUTS AND TARGET LABELS
    # ==========================================

    X_train = train_df["review_text"]
    y_train = train_df["sentiment"]

    X_val = val_df["review_text"]
    y_val = val_df["sentiment"]

    # ==========================================
    # 04. MAJORITY CLASS BASELINE
    # ==========================================

    baseline = DummyClassifier(
        strategy="most_frequent"
    )

    baseline.fit(X_train, y_train)

    baseline_predictions = baseline.predict(X_val)

    baseline_accuracy = accuracy_score(
        y_val,
        baseline_predictions
    )

    baseline_f1 = f1_score(
        y_val,
        baseline_predictions,
        labels=LABELS,
        average="macro",
        zero_division=0
    )

    print("\nMajority Class Baseline")

    print(f"Accuracy: {baseline_accuracy:.4f}")
    print(f"Macro F1: {baseline_f1:.4f}")

    # ==========================================
    # 05. MACHINE LEARNING PIPELINE
    # ==========================================

    model = Pipeline([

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
            LogisticRegression(
                max_iter=2000,
                class_weight="balanced",
                random_state=RANDOM_STATE
            )
        )

    ])

    # ==========================================
    # 06. MODEL TRAINING
    # ==========================================

    print("\nTraining Logistic Regression Model...")

    model.fit(X_train, y_train)

    print("Model Training Completed!")

    feature_count = len(
        model.named_steps["tfidf"].vocabulary_
    )

    print(f"TF-IDF Features: {feature_count:,}")

    # ==========================================
    # 07. VALIDATION
    # ==========================================

    predictions = model.predict(X_val)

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

    print("\n" + "-" * 60)
    print("MODEL VALIDATION RESULTS")
    print("-" * 60)

    print(f"Accuracy: {accuracy * 100:.2f}%")
    print(f"Macro F1-score: {macro_f1:.4f}")
    print(f"Weighted F1-score: {weighted_f1:.4f}")

    print("\nClassification Report:")

    print(
        classification_report(
            y_val,
            predictions,
            labels=LABELS,
            zero_division=0
        )
    )

    # ==========================================
    # 08. SAVE TRAINED MODEL
    # ==========================================

    MODEL_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    joblib.dump(
        model,
        MODEL_PATH
    )

    # ==========================================
    # 09. SAVE EXPERIMENT RESULTS
    # ==========================================

    metrics = {
        "model": "Logistic Regression",
        "model_version": "1.0.0",
        "feature_extraction": "TF-IDF",
        "feature_count": feature_count,
        "label_source": "rating",
        "random_state": RANDOM_STATE,

        "dataset": {
            "total": len(df),
            "training": len(train_df),
            "validation": len(val_df),
            "testing": len(test_df)
        },

        "baseline": {
            "accuracy": baseline_accuracy,
            "macro_f1": baseline_f1
        },

        "validation": {
            "accuracy": accuracy,
            "macro_f1": macro_f1,
            "weighted_f1": weighted_f1,

            "classification_report": (
                classification_report(
                    y_val,
                    predictions,
                    labels=LABELS,
                    output_dict=True,
                    zero_division=0
                )
            )
        }
    }

    REPORT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    REPORT_PATH.write_text(
        json.dumps(metrics, indent=4),
        encoding="utf-8"
    )

    print(f"\nModel Saved: {MODEL_PATH}")

    print(f"Metrics Saved: {REPORT_PATH}")

    print("\nTest set reserved for final evaluation.")

    print("\n" + "=" * 60)
    print("MODEL TRAINING COMPLETED SUCCESSFULLY!")
    print("=" * 60)


if __name__ == "__main__":
    main()