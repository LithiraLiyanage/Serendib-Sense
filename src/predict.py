import joblib

from pathlib import Path
from preprocess import clean_text


ROOT_DIR = Path(__file__).resolve().parents[1]

MODEL_PATH = (
    ROOT_DIR / "models/best_model.joblib"
)

model = joblib.load(MODEL_PATH)


def predict_sentiment(review):

    cleaned_review = clean_text(review)

    if not cleaned_review:
        raise ValueError(
            "Review cannot be empty."
        )

    sentiment = model.predict(
        [cleaned_review]
    )[0]

    probabilities = model.predict_proba(
        [cleaned_review]
    )[0]

    scores = {

        str(label): float(score)

        for label, score in zip(
            model.classes_,
            probabilities
        )

    }

    return {
        "sentiment": sentiment,
        "model_score": max(scores.values()),
        "probabilities": scores
    }


def main():

    print("=" * 60)
    print("SERENDIB SENSE AI")
    print("Sri Lankan Tourism Sentiment Analyzer")
    print("=" * 60)

    print("\nType an English tourist review.")
    print("Type 'exit' to close the program.")

    while True:

        review = input(
            "\nEnter tourist review: "
        ).strip()

        if review.lower() == "exit":

            print("\nThank you for using Serendib Sense!")

            break

        if not review:

            print("Please enter a valid review.")

            continue

        result = predict_sentiment(review)

        print("\n" + "-" * 50)

        print(
            "Sentiment:",
            result["sentiment"].upper()
        )

        print(
            f"Model Score: "
            f"{result['model_score'] * 100:.2f}%"
        )

        print("\nSentiment Probabilities:")

        for label in [
            "positive",
            "neutral",
            "negative"
        ]:

            score = result["probabilities"][label]

            print(
                f"{label.capitalize():10}: "
                f"{score * 100:.2f}%"
            )

        print("-" * 50)


if __name__ == "__main__":
    main()