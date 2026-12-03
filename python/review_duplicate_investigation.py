
import pandas as pd
from pathlib import Path

DATA_DIR = Path("datasets/source")

reviews = pd.read_csv(
    DATA_DIR / "olist_order_reviews_dataset.csv"
)

print("\n===== REVIEW DUPLICATE INVESTIGATION =====")

# 1. Find duplicate review IDs
duplicates = reviews[
    reviews.duplicated(
        subset=["review_id"],
        keep=False
    )
].sort_values("review_id")

print("\nTotal duplicate rows:", len(duplicates))
print(
    "Unique duplicated review IDs:",
    duplicates["review_id"].nunique()
)

# 2. Show sample duplicate records
print("\n===== SAMPLE DUPLICATE RECORDS =====")
print(duplicates.head(20).to_string(index=False))

# 3. Check whether duplicate IDs belong to different orders
print("\n===== REVIEW ID AND ORDER ID ANALYSIS =====")

order_counts = duplicates.groupby(
    "review_id"
)["order_id"].nunique()

print("Review IDs linked to multiple orders:", 
      (order_counts > 1).sum())

# 4. Check exact duplicate rows
print("\n===== EXACT DUPLICATE ROWS =====")
print(
    "Exact duplicate rows:",
    reviews.duplicated().sum()
)

# 5. Check conflicting duplicate review IDs
review_columns = [
    "order_id",
    "review_score",
    "review_comment_title",
    "review_comment_message",
    "review_creation_date",
    "review_answer_timestamp"
]

conflicts = duplicates.groupby("review_id")[
    review_columns
].nunique(dropna=False)

conflicting_ids = conflicts[
    (conflicts > 1).any(axis=1)
]

print(
    "Review IDs with conflicting values:",
    len(conflicting_ids)
)

print("\nINVESTIGATION COMPLETED!")
