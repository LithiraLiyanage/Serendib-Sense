from pathlib import Path
from datasets import load_dataset

# Project directory
ROOT_DIR = Path(__file__).resolve().parents[1]

# Dataset information
DATASET_NAME = (
    "UOM-CSE-E23/"
    "Sri-Lankan-Tourism-Review-Incongruence"
)

# Dataset save location
OUTPUT_PATH = (
    ROOT_DIR / "data" / "raw" / "tourism_reviews.csv"
)

print("=" * 50)
print("SERENDIB SENSE - DATA COLLECTION")
print("=" * 50)

# Download dataset
print("\nDownloading dataset...")

dataset = load_dataset(DATASET_NAME)

# Convert to Pandas DataFrame
df = dataset["train"].to_pandas()

# Create output directory
OUTPUT_PATH.parent.mkdir(
    parents=True,
    exist_ok=True
)

# Save dataset
df.to_csv(
    OUTPUT_PATH,
    index=False,
    encoding="utf-8"
)

# Display dataset information
print("\nDataset downloaded successfully!")

print(f"\nTotal Records: {len(df):,}")
print(f"Total Columns: {len(df.columns)}")

print("\nDataset Columns:")

for column in df.columns:
    print(f" - {column}")

print("\nRating Class Distribution:")
print(df["Rating_Class"].value_counts())

print("\nSaved Location:")
print(OUTPUT_PATH)

print("\nData Collection Completed!")