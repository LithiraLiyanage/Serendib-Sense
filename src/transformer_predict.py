from functools import lru_cache
from pathlib import Path

import torch

from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification
)

from src.preprocess import clean_text


# ==========================================
# MODEL CONFIGURATION
# ==========================================

ROOT_DIR = Path(__file__).resolve().parents[1]

MODEL_DIR = ROOT_DIR / "models" / "transformer"

DEVICE = torch.device("cpu")

MAX_LENGTH = 256

EXPECTED_LABELS = {
    0: "negative",
    1: "neutral",
    2: "positive"
}


# ==========================================
# LOAD MODEL AND TOKENIZER
# ==========================================

@lru_cache(maxsize=1)
def load_transformer():

    if not (MODEL_DIR / "config.json").is_file():

        raise FileNotFoundError(
            f"Transformer model not found: {MODEL_DIR}"
        )

    tokenizer = AutoTokenizer.from_pretrained(
        str(MODEL_DIR),
        local_files_only=True
    )

    model = AutoModelForSequenceClassification.from_pretrained(
        str(MODEL_DIR),
        local_files_only=True
    )

    model = model.to(
        device=DEVICE,
        dtype=torch.float32
    )

    model.eval()

    labels = {
        int(key): str(value).lower()
        for key, value in model.config.id2label.items()
    }

    if labels != EXPECTED_LABELS:

        raise RuntimeError(
            f"Unexpected model label mapping: {labels}"
        )

    return tokenizer, model


# ==========================================
# BATCH PREDICTION ENGINE
# ==========================================

def predict_batch(reviews):

    if not reviews:
        return []

    cleaned_reviews = [
        clean_text(review)
        for review in reviews
    ]

    if any(not review for review in cleaned_reviews):

        raise ValueError(
            "Reviews cannot be empty."
        )

    tokenizer, model = load_transformer()

    inputs = tokenizer(
        cleaned_reviews,
        return_tensors="pt",
        padding=True,
        truncation=True,
        max_length=MAX_LENGTH
    )

    inputs = {
        key: value.to(DEVICE)
        for key, value in inputs.items()
    }

    with torch.inference_mode():

        outputs = model(**inputs)

        probabilities = torch.softmax(
            outputs.logits,
            dim=-1
        )

    results = []

    for scores in probabilities.cpu().tolist():

        predicted_index = max(
            range(len(scores)),
            key=lambda index: scores[index]
        )

        sentiment_scores = {
            EXPECTED_LABELS[index]: float(score)
            for index, score in enumerate(scores)
        }

        results.append({
            "model": "DistilBERT",
            "sentiment": EXPECTED_LABELS[predicted_index],
            "model_score": float(scores[predicted_index]),
            "probabilities": sentiment_scores
        })

    return results


# ==========================================
# SINGLE REVIEW PREDICTION
# ==========================================

def predict_sentiment(review):

    return predict_batch([review])[0]


# ==========================================
# INTERACTIVE COMMAND LINE
# ==========================================

def main():

    print("=" * 65)
    print("SERENDIB SENSE AI - TRANSFORMER ENGINE")
    print("Sri Lankan Tourism Intelligence")
    print("=" * 65)

    print("\nLoading trained DistilBERT model...")

    load_transformer()

    print("Model loaded successfully!")
    print(f"Device: {DEVICE}")
    print("\nType an English tourist review.")
    print("Type 'exit' to close the program.")

    while True:

        review = input(
            "\nEnter tourist review: "
        ).strip()

        if review.lower() == "exit":

            print("\nGoodbye!")
            break

        if not review:

            print("Please enter a valid review.")
            continue

        result = predict_sentiment(review)

        print("\n" + "-" * 55)

        print(
            f"Model: {result['model']}"
        )

        print(
            f"Sentiment: {result['sentiment'].upper()}"
        )

        print(
            f"Model Score: {result['model_score']:.2%}"
        )

        print("\nSentiment Probabilities:")

        for label, score in result["probabilities"].items():

            print(
                f"{label.capitalize():10}: {score:.2%}"
            )

        print("-" * 55)


if __name__ == "__main__":

    main()