import json
import time
import joblib
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path

from sklearn.pipeline import Pipeline, FeatureUnion
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    accuracy_score,
    f1_score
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

LABELS = ["negative", "neutral", "positive"]

RANDOM_STATE = 42


# ==========================================
# FEATURE ENGINEERING
# ==========================================

def create_model(
    word_ngram=(1, 2),
    use_char=False,
    C=1.0
):

    word_vectorizer = TfidfVectorizer(

        analyzer="word",

        ngram_range=word_ngram,

        max_features=30000,

        min_df=2,

        sublinear_tf=True,

        lowercase=True

    )

    if use_char:

        char_vectorizer = TfidfVectorizer(

            analyzer="char_wb",

            ngram_range=(3, 5),

            max_features=30000,

            min_df=3,

            sublinear_tf=True,

            lowercase=True

        )

        features = FeatureUnion(

            transformer_list=[

                ("word", word_vectorizer),

                ("char", char_vectorizer)

            ],

            transformer_weights={

                "word": 1.0,

                "char": 0.5

            }

        )

    else:

        features = word_vectorizer

    return Pipeline([

        ("tfidf", features),

        (
            "classifier",

            LogisticRegression(

                C=C,

                max_iter=2000,

                class_weight="balanced",

                random_state=RANDOM_STATE

            )
        )

    ])


# ==========================================
# LOAD FIXED DATASET SPLITS
# ==========================================

def main():

    print("=" * 65)

    print("SERENDIB SENSE - ADVANCED NLP OPTIMIZATION")

    print("=" * 65)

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

    val_df = df[df["split"] == "validation"]

    X_train = train_df["review_text"]

    y_train = train_df["sentiment"]

    X_val = val_df["review_text"]

    y_val = val_df["sentiment"]

    # ======================================
    # RESEARCH EXPERIMENTS
    # ======================================

    baseline_model = joblib.load(

        MODEL_DIR / "best_model.joblib"

    )

    experiments = [

        (
            "EXP-01 Baseline",
            baseline_model,
            False
        ),

        (
            "EXP-02 Word Trigrams",
            create_model(
                word_ngram=(1, 3)
            ),
            True
        ),

        (
            "EXP-03 Word + Character",
            create_model(
                word_ngram=(1, 2),
                use_char=True
            ),
            True
        ),

        (
            "EXP-04 Regularized Hybrid",
            create_model(
                word_ngram=(1, 2),
                use_char=True,
                C=0.5
            ),
            True
        )

    ]

    results = []

    best_model = None

    best_model_name = None

    best_macro_f1 = -1

    # ======================================
    # TRAIN AND VALIDATE
    # ======================================

    for name, model, needs_training in experiments:

        print("\n" + "-" * 65)

        print(name)

        print("-" * 65)

        training_time = None

        if needs_training:

            start = time.perf_counter()

            model.fit(
                X_train,
                y_train
            )

            training_time = (
                time.perf_counter() - start
            )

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

        class_scores = f1_score(

            y_val,

            predictions,

            labels=LABELS,

            average=None,

            zero_division=0

        )

        result = {

            "experiment": name,

            "accuracy": float(accuracy),

            "macro_f1": float(macro_f1),

            "negative_f1": float(
                class_scores[0]
            ),

            "neutral_f1": float(
                class_scores[1]
            ),

            "positive_f1": float(
                class_scores[2]
            ),

            "training_seconds": training_time

        }

        results.append(result)

        print(
            f"Accuracy: {accuracy * 100:.2f}%"
        )

        print(
            f"Macro F1-score: {macro_f1:.4f}"
        )

        print(
            f"Negative F1: {class_scores[0]:.4f}"
        )

        print(
            f"Neutral F1: {class_scores[1]:.4f}"
        )

        print(
            f"Positive F1: {class_scores[2]:.4f}"
        )

        if macro_f1 > best_macro_f1:

            best_macro_f1 = macro_f1

            best_model = model

            best_model_name = name

    # ======================================
    # FINAL EXPERIMENT COMPARISON
    # ======================================

    results_df = pd.DataFrame(results)

    results_df = results_df.sort_values(

        "macro_f1",

        ascending=False

    )

    print("\n" + "=" * 65)

    print("OPTIMIZATION RESULTS")

    print("=" * 65)

    print(

        results_df.to_string(index=False)

    )

    baseline_f1 = results[0]["macro_f1"]

    improvement = (

        best_macro_f1 - baseline_f1

    )

    print("\nBest Experiment:", best_model_name)

    print(
        f"Best Macro F1: {best_macro_f1:.4f}"
    )

    print(
        f"Macro F1 Improvement: {improvement:+.4f}"
    )

    # ======================================
    # SAVE SELECTED MODEL
    # ======================================

    MODEL_PATH = MODEL_DIR / "optimized_model.joblib"

    joblib.dump(

        best_model,

        MODEL_PATH

    )

    # ======================================
    # SAVE RESEARCH REPORT
    # ======================================

    report = {

        "evaluation_split": "validation",

        "label_source": "rating",

        "selection_metric": "macro_f1",

        "best_experiment": best_model_name,

        "baseline_macro_f1": baseline_f1,

        "best_macro_f1": float(best_macro_f1),

        "improvement": float(improvement),

        "experiments": results

    }

    REPORT_PATH = (
        REPORT_DIR / "optimization_results.json"
    )

    REPORT_PATH.write_text(

        json.dumps(report, indent=4),

        encoding="utf-8"

    )

    # ======================================
    # GENERATE RESEARCH CHART
    # ======================================

    chart_df = results_df.set_index(
        "experiment"
    )

    ax = chart_df[[

        "negative_f1",

        "neutral_f1",

        "positive_f1",

        "macro_f1"

    ]].plot(

        kind="bar",

        figsize=(14, 8),

        color=[

            "#DC2626",

            "#EAB308",

            "#16A34A",

            "#2563EB"

        ]

    )

    ax.set_title(

        "Advanced NLP - Sentiment Performance",

        fontsize=17,

        fontweight="bold"

    )

    ax.set_ylabel("F1-score")

    ax.set_xlabel("Research Experiment")

    ax.set_ylim(0, 1.05)

    ax.legend([

        "Negative",

        "Neutral",

        "Positive",

        "Macro F1"

    ])

    plt.xticks(
        rotation=15,
        ha="right"
    )

    plt.tight_layout()

    plt.savefig(

        FIGURE_DIR
        / "10_advanced_optimization.png",

        dpi=300

    )

    plt.close()

    print("\nModel Saved:", MODEL_PATH)

    print("Research Report:", REPORT_PATH)

    print("\nTest dataset was not used.")

    print("=" * 65)

    print("MODEL OPTIMIZATION COMPLETED!")

    print("=" * 65)


if __name__ == "__main__":

    main()