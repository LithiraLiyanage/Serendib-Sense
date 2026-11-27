import re
import json
import hashlib
import unicodedata

from pathlib import Path

import pandas as pd


# ==========================================
# PROJECT CONFIGURATION
# ==========================================

ROOT_DIR = Path(__file__).resolve().parents[1]

INPUT_PATH = (
    ROOT_DIR / "data/raw/tourism_reviews.csv"
)

OUTPUT_PATH = (
    ROOT_DIR / "data/processed/reviews.csv"
)

REPORT_PATH = (
    ROOT_DIR / "reports/preprocessing_summary.json"
)

VALID_LABELS = {
    "positive",
    "negative",
    "neutral"
}


# ==========================================
# TEXT CLEANING FUNCTION
# ==========================================

def clean_text(text):

    if pd.isna(text):
        return ""

    text = str(text)

    # Normalize Unicode characters
    text = unicodedata.normalize("NFKC", text)

    # Mask website URLs
    text = re.sub(
        r"https?://\S+|www\.\S+",
        "[URL]",
        text
    )

    # Mask email addresses
    text = re.sub(
        r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b",
        "[EMAIL]",
        text
    )

    # Remove unnecessary whitespace
    text = re.sub(r"\s+", " ", text)

    return text.strip()


# ==========================================
# LABEL NORMALIZATION
# ==========================================

def normalize_label(label):

    if pd.isna(label):
        return ""

    return str(label).strip().lower()


# ==========================================
# UNIQUE REVIEW IDENTIFIER
# ==========================================

def generate_review_id(text):

    return hashlib.sha256(
        text.encode("utf-8")
    ).hexdigest()[:24]


# ==========================================
# MAIN PREPROCESSING PIPELINE
# ==========================================

def main():

    print("=" * 60)
    print("SERENDIB SENSE - DATA PREPROCESSING")
    print("=" * 60)

    # 01. Load raw dataset
    df = pd.read_csv(INPUT_PATH)

    original_count = len(df)

    print(f"\nOriginal Records: {original_count:,}")

    # 02. Validate required columns
    required_columns = [
        "Title",
        "Text",
        "Rating",
        "Rating_Class",
        "Sentiment",
        "Location_Name",
        "Located_City",
        "Province",
        "District",
        "Location_Type"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    print("Dataset validation completed.")

    # 03. Clean review title and body
    df["clean_title"] = df["Title"].apply(
        clean_text
    )

    df["clean_body"] = df["Text"].apply(
        clean_text
    )

    # 04. Combine title and body
    df["review_text"] = (
        df["clean_title"] + " "
        + df["clean_body"]
    ).str.strip()

    # 05. Standardize sentiment labels
    df["sentiment"] = df["Rating_Class"].apply(
        normalize_label
    )

    df["model_sentiment"] = df["Sentiment"].apply(
        normalize_label
    )

    df["label_source"] = "rating"

    # 06. Remove empty reviews and invalid labels
    df = df[
        (df["clean_body"] != "")
        & df["sentiment"].isin(VALID_LABELS)
    ].copy()

    invalid_count = original_count - len(df)

    print(f"\nInvalid Records Removed: {invalid_count:,}")

    # 07. Create normalized duplicate key
    df["duplicate_key"] = (
        df["review_text"].str.casefold()
    )

    # 08. Identify conflicting duplicate labels
    label_counts = (
        df.groupby("duplicate_key")["sentiment"]
        .transform("nunique")
    )

    conflicting_mask = label_counts > 1

    conflicting_count = int(
        conflicting_mask.sum()
    )

    df = df[~conflicting_mask].copy()

    print(
        "Conflicting Label Records Removed: "
        f"{conflicting_count:,}"
    )

    # 09. Remove duplicate reviews
    before_duplicates = len(df)

    df = df.drop_duplicates(
        subset=["duplicate_key"]
    ).copy()

    duplicate_count = before_duplicates - len(df)

    print(
        f"Duplicate Reviews Removed: "
        f"{duplicate_count:,}"
    )

    # 10. Generate unique review IDs
    df["review_id"] = df["duplicate_key"].apply(
        generate_review_id
    )

    # 11. Calculate review length
    df["review_length"] = (
        df["review_text"].str.len()
    )

    # 12. Rename metadata columns
    df = df.rename(columns={
        "Location_Name": "location",
        "Located_City": "city",
        "Province": "province",
        "District": "district",
        "Location_Type": "category",
        "Rating": "rating"
    })

    # 13. Specify dataset language
    df["language"] = "en"

    # 14. Select final dataset columns
    final_columns = [
        "review_id",
        "review_text",
        "sentiment",
        "model_sentiment",
        "label_source",
        "rating",
        "location",
        "city",
        "province",
        "district",
        "category",
        "language",
        "review_length"
    ]

    processed_df = df[final_columns].copy()

    processed_df = processed_df.reset_index(
        drop=True
    )

    # 15. Final validation
    assert not processed_df.empty

    assert processed_df[
        "review_id"
    ].is_unique

    assert processed_df[
        "sentiment"
    ].isin(VALID_LABELS).all()

    assert processed_df[
        "review_text"
    ].str.strip().ne("").all()

    # 16. Save processed dataset
    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    processed_df.to_csv(
        OUTPUT_PATH,
        index=False,
        encoding="utf-8"
    )

    # 17. Final statistics
    final_count = len(processed_df)

    distribution = (
        processed_df["sentiment"].value_counts()
    )

    print("\n" + "-" * 60)
    print("FINAL DATASET STATISTICS")
    print("-" * 60)

    print(f"Original Records: {original_count:,}")
    print(f"Processed Records: {final_count:,}")

    print(
        f"Total Removed: "
        f"{original_count - final_count:,}"
    )

    print("\nSentiment Distribution:")
    print(distribution)

    print("\nClass Percentages:")

    print(
        (distribution / final_count * 100)
        .round(2)
    )

    # 18. Generate preprocessing report
    summary = {
        "original_records": original_count,
        "processed_records": final_count,
        "invalid_records_removed": invalid_count,
        "conflicting_records_removed": conflicting_count,
        "duplicate_records_removed": duplicate_count,
        "label_source": "rating",
        "sentiment_distribution": {
            str(label): int(count)
            for label, count in distribution.items()
        }
    }

    REPORT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    REPORT_PATH.write_text(
        json.dumps(summary, indent=4),
        encoding="utf-8"
    )

    print("\nProcessed Dataset Saved To:")
    print(OUTPUT_PATH)

    print("\nPreprocessing Report Saved To:")
    print(REPORT_PATH)

    print("\n" + "=" * 60)
    print("DATA PREPROCESSING COMPLETED!")
    print("=" * 60)


if __name__ == "__main__":
    main()