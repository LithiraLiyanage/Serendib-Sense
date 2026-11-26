from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Project paths
ROOT_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = ROOT_DIR / "data/raw/tourism_reviews.csv"

REPORT_DIR = ROOT_DIR / "reports"
FIGURE_DIR = REPORT_DIR / "figures"

FIGURE_DIR.mkdir(parents=True, exist_ok=True)

# Visualization theme
sns.set_theme(style="whitegrid")

COLORS = {
    "Positive": "#16A34A",
    "Neutral": "#EAB308",
    "Negative": "#DC2626"
}

# Load dataset
df = pd.read_csv(DATA_PATH)

print("=" * 60)
print("SERENDIB SENSE - EXPLORATORY DATA ANALYSIS")
print("=" * 60)

# 01. Dataset information
print("\n[01] DATASET INFORMATION")
print(f"Total Records: {len(df):,}")
print(f"Total Columns: {len(df.columns)}")

# 02. Column data types
print("\n[02] DATA TYPES")
print(df.dtypes)

# 03. Missing values
print("\n[03] MISSING VALUES")

missing_values = df.isnull().sum()

print(missing_values)
print(f"Total Missing Values: {missing_values.sum()}")

# 04. Duplicate records
print("\n[04] DUPLICATE RECORDS")

print(f"Exact Duplicate Rows: {df.duplicated().sum()}")
print(
    f"Duplicate Review Texts: "
    f"{df['Text'].duplicated().sum()}"
)

# 05. Rating class distribution
print("\n[05] RATING CLASS DISTRIBUTION")

rating_class = (
    df["Rating_Class"]
    .astype("string")
    .str.strip()
    .str.title()
)

class_counts = rating_class.value_counts()

class_percentages = (
    class_counts / len(df) * 100
).round(2)

print(class_counts)
print("\nClass Percentages:")
print(class_percentages)

# 06. Star rating distribution
print("\n[06] STAR RATING DISTRIBUTION")
print(df["Rating"].value_counts().sort_index())

# 07. Top tourist destinations
print("\n[07] TOP 10 TOURIST LOCATIONS")
print(df["Location_Name"].value_counts().head(10))

# 08. Tourism categories
print("\n[08] TOURISM CATEGORIES")
print(df["Location_Type"].value_counts())

# 09. Review length statistics
print("\n[09] REVIEW LENGTH STATISTICS")

review_lengths = df["Text"].fillna("").str.len()

print(review_lengths.describe())

# 10. Model-generated sentiments
print("\n[10] MODEL-GENERATED SENTIMENTS")

text_sentiment = (
    df["Sentiment"]
    .astype("string")
    .str.strip()
    .str.title()
)

print(text_sentiment.value_counts())

# 11. Rating and text sentiment mismatch
print("\n[11] RATING-SENTIMENT COMPARISON")

valid = (
    rating_class.isin(COLORS)
    & text_sentiment.isin(COLORS)
)

comparison = pd.crosstab(
    rating_class[valid],
    text_sentiment[valid],
    rownames=["Rating Class"],
    colnames=["Predicted Text Sentiment"]
)

print(comparison)

mismatch_count = (
    rating_class[valid] != text_sentiment[valid]
).sum()

print(f"\nMismatch Records: {mismatch_count:,}")

if valid.sum() > 0:
    mismatch_rate = mismatch_count / valid.sum() * 100
    print(f"Mismatch Rate: {mismatch_rate:.2f}%")

# 12. Majority class baseline
print("\n[12] MAJORITY CLASS BASELINE")

majority_accuracy = (
    class_counts.max() / class_counts.sum() * 100
)

print(f"Baseline Accuracy: {majority_accuracy:.2f}%")

# ==========================================
# DATA VISUALIZATION
# ==========================================

# Chart 01: Rating class distribution
plt.figure(figsize=(9, 6))

class_counts.plot(
    kind="bar",
    color=[
        COLORS.get(label, "#64748B")
        for label in class_counts.index
    ]
)

plt.title(
    "Rating Class Distribution",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Rating Class")
plt.ylabel("Number of Reviews")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    FIGURE_DIR / "01_rating_class_distribution.png",
    dpi=300
)

plt.close()

# Chart 02: Star rating distribution
plt.figure(figsize=(9, 6))

df["Rating"].value_counts().sort_index().plot(
    kind="bar",
    color="#2563EB"
)

plt.title(
    "Star Rating Distribution",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Star Rating")
plt.ylabel("Number of Reviews")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    FIGURE_DIR / "02_star_rating_distribution.png",
    dpi=300
)

plt.close()

# Chart 03: Top tourism destinations
plt.figure(figsize=(12, 7))

top_locations = (
    df["Location_Name"]
    .value_counts()
    .head(10)
    .sort_values()
)

top_locations.plot(
    kind="barh",
    color="#0D9488"
)

plt.title(
    "Top 10 Most Reviewed Tourist Locations",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Number of Reviews")
plt.ylabel("Tourist Location")
plt.tight_layout()

plt.savefig(
    FIGURE_DIR / "03_top_locations.png",
    dpi=300
)

plt.close()

# Chart 04: Tourism categories
plt.figure(figsize=(12, 7))

df["Location_Type"].value_counts().sort_values().plot(
    kind="barh",
    color="#9333EA"
)

plt.title(
    "Tourism Category Distribution",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Number of Reviews")
plt.ylabel("Category")
plt.tight_layout()

plt.savefig(
    FIGURE_DIR / "04_tourism_categories.png",
    dpi=300
)

plt.close()

# Chart 05: Review length distribution
plt.figure(figsize=(10, 6))

sns.histplot(
    review_lengths,
    bins=50,
    color="#0891B2"
)

plt.title(
    "Review Length Distribution",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Review Length (Characters)")
plt.ylabel("Frequency")
plt.tight_layout()

plt.savefig(
    FIGURE_DIR / "05_review_lengths.png",
    dpi=300
)

plt.close()

# Chart 06: Rating vs text sentiment
plt.figure(figsize=(8, 6))

sns.heatmap(
    comparison,
    annot=True,
    fmt="d",
    cmap="Blues"
)

plt.title(
    "Rating Class vs Predicted Text Sentiment",
    fontsize=14,
    fontweight="bold"
)

plt.tight_layout()

plt.savefig(
    FIGURE_DIR / "06_rating_sentiment_comparison.png",
    dpi=300
)

plt.close()

# Final output
print("\n" + "=" * 60)
print("EDA COMPLETED SUCCESSFULLY!")
print("6 Research Charts Generated.")
print(f"Charts Saved To: {FIGURE_DIR}")
print("=" * 60)