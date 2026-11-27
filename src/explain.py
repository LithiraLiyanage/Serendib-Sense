import joblib
import numpy as np

from pathlib import Path
from functools import lru_cache

from sklearn.linear_model import LogisticRegression

from src.preprocess import clean_text


# ==========================================
# PROJECT CONFIGURATION
# ==========================================

ROOT_DIR = Path(__file__).resolve().parents[1]

MODEL_PATH = (
    ROOT_DIR / "models/best_model.joblib"
)


# ==========================================
# LOAD TRAINED MODEL
# ==========================================

@lru_cache(maxsize=1)
def load_model():

    return joblib.load(MODEL_PATH)


# ==========================================
# EXPLAINABLE AI ENGINE
# ==========================================

def explain_review(review, top_k=8):

    cleaned_review = clean_text(review)

    if not cleaned_review:
        raise ValueError(
            "Review cannot be empty."
        )

    model = load_model()

    vectorizer = model.named_steps["tfidf"]

    classifier = model.named_steps["classifier"]

    if not isinstance(
        classifier,
        LogisticRegression
    ):
        raise ValueError(
            "This explanation method requires "
            "a Logistic Regression model."
        )

    # Convert review to numerical features
    features = vectorizer.transform(
        [cleaned_review]
    ).tocsr()

    # Get model prediction
    probabilities = classifier.predict_proba(
        features
    )[0]

    classes = classifier.classes_

    predicted_index = int(
        np.argmax(probabilities)
    )

    predicted_class = str(
        classes[predicted_index]
    )

    # Find second strongest class
    runner_index = max(
        (
            i for i in range(len(classes))
            if i != predicted_index
        ),
        key=lambda i: probabilities[i]
    )

    runner_class = str(
        classes[runner_index]
    )

    # TF-IDF feature names
    feature_names = (
        vectorizer.get_feature_names_out()
    )

    # Difference between class weights
    weight_difference = (
        classifier.coef_[predicted_index]
        - classifier.coef_[runner_index]
    )

    # Calculate feature contributions
    contributions = []

    for feature_index, feature_value in zip(
        features.indices,
        features.data
    ):

        contribution = (
            feature_value
            * weight_difference[feature_index]
        )

        contributions.append({

            "feature": str(
                feature_names[feature_index]
            ),

            "tfidf_value": float(
                feature_value
            ),

            "contribution": float(
                contribution
            )

        })

    # Features supporting predicted class
    supporting_features = sorted(

        [
            item for item in contributions
            if item["contribution"] > 0
        ],

        key=lambda item: item["contribution"],

        reverse=True

    )[:top_k]

    # Features opposing predicted class
    opposing_features = sorted(

        [
            item for item in contributions
            if item["contribution"] < 0
        ],

        key=lambda item: item["contribution"]

    )[:top_k]

    # Intercept contribution
    intercept_difference = float(

        classifier.intercept_[predicted_index]

        - classifier.intercept_[runner_index]

    )

    # Total decision-score margin
    decision_margin = float(

        intercept_difference

        + sum(
            item["contribution"]
            for item in contributions
        )

    )

    scores = {

        str(label): float(score)

        for label, score in zip(
            classes,
            probabilities
        )

    }

    return {

        "sentiment": predicted_class,

        "runner_up": runner_class,

        "model_score": float(
            probabilities[predicted_index]
        ),

        "probabilities": scores,

        "matched_features": int(features.nnz),

        "decision_margin": decision_margin,

        "intercept_contribution": (
            intercept_difference
        ),

        "supporting_features": (
            supporting_features
        ),

        "opposing_features": (
            opposing_features
        )

    }


# ==========================================
# DISPLAY EXPLANATION
# ==========================================

def display_explanation(result):

    print("\n" + "=" * 60)
    print("EXPLAINABLE AI ANALYSIS")
    print("=" * 60)

    print(
        "Prediction:",
        result["sentiment"].upper()
    )

    print(
        "Alternative Class:",
        result["runner_up"].upper()
    )

    print(
        f"Model Score: "
        f"{result['model_score'] * 100:.2f}%"
    )

    print(
        f"Matched Features: "
        f"{result['matched_features']}"
    )

    print(
        f"Decision Margin: "
        f"{result['decision_margin']:.4f}"
    )

    print(
        "\nFEATURES SUPPORTING PREDICTION"
    )

    print("-" * 60)

    for item in result["supporting_features"]:

        print(

            f"{item['feature']:25} "

            f"+{item['contribution']:.4f}"

        )

    print(
        "\nFEATURES OPPOSING PREDICTION"
    )

    print("-" * 60)

    for item in result["opposing_features"]:

        print(

            f"{item['feature']:25} "

            f"{item['contribution']:.4f}"

        )

    print("\nClass Probability Estimates:")

    for label, score in (
        result["probabilities"].items()
    ):

        print(
            f"{label.capitalize():10}: "
            f"{score * 100:.2f}%"
        )

    if result["matched_features"] == 0:

        print(
            "\nWARNING: No known TF-IDF "
            "features were found."
        )

    if result["model_score"] < 0.50:

        print(
            "\nWARNING: Low model score. "
            "Manual review recommended."
        )

    print("=" * 60)


# ==========================================
# INTERACTIVE COMMAND LINE APPLICATION
# ==========================================

def main():

    print("=" * 60)

    print("SERENDIB SENSE AI - EXPLAINABILITY ENGINE")

    print("=" * 60)

    while True:

        review = input(
            "\nEnter tourist review: "
        ).strip()

        if review.lower() == "exit":
            break

        if not review:

            print("Please enter a valid review.")

            continue

        try:

            result = explain_review(review)

            display_explanation(result)

        except ValueError as error:

            print("Error:", error)


if __name__ == "__main__":
    main()