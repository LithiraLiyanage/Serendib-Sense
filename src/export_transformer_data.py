from pathlib import Path
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parents[1]

df = pd.read_csv(
    ROOT_DIR / "data/processed/reviews.csv",
    dtype={"review_id": str}
)

splits = pd.read_csv(
    ROOT_DIR / "data/processed/splits.csv",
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

# Exclude held-out test records
df = df[
    df["split"].isin(["train", "validation"])
]

# Export only required training columns
df = df[[
    "review_text",
    "sentiment",
    "split"
]]

output_path = (
    ROOT_DIR
    / "data/processed/transformer_data.csv"
)

df.to_csv(
    output_path,
    index=False,
    encoding="utf-8"
)

print("Transformer Dataset Exported!")
print(df["split"].value_counts())
print(f"Saved To: {output_path}")