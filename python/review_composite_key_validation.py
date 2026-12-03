
import pandas as pd
from pathlib import Path

DATA_DIR = Path("datasets/source")

reviews = pd.read_csv(
    DATA_DIR / "olist_order_reviews_dataset.csv"
)

print("\n===== REVIEW COMPOSITE KEY VALIDATION =====")

# 1. Check review_id + order_id combination
composite_duplicates = reviews.duplicated(
    subset=["review_id", "order_id"]
).sum()

print(
    "Duplicate review_id + order_id combinations:",
    composite_duplicates
)

# 2. Check missing values
print("\n===== MISSING KEY VALUES =====")

print(
    "Missing review_id:",
    reviews["review_id"].isna().sum()
)

print(
    "Missing order_id:",
    reviews["order_id"].isna().sum()
)

# 3. Check review scores
print("\n===== REVIEW SCORE VALIDATION =====")

print(reviews["review_score"].value_counts().sort_index())

invalid_scores = reviews[
    ~reviews["review_score"].isin([1, 2, 3, 4, 5])
]

print("Invalid review scores:", len(invalid_scores))

# 4. Check orders having multiple reviews
print("\n===== MULTIPLE REVIEWS PER ORDER =====")

reviews_per_order = reviews.groupby(
    "order_id"
)["review_id"].nunique()

print(
    "Orders with multiple review IDs:",
    (reviews_per_order > 1).sum()
)

# 5. Final summary
print("\n===== FINAL SUMMARY =====")

print("Total review records:", len(reviews))
print("Unique review IDs:", reviews["review_id"].nunique())
print("Unique order IDs:", reviews["order_id"].nunique())

if composite_duplicates == 0:
    print("Composite Key Status: PASS")
else:
    print("Composite Key Status: INVESTIGATION REQUIRED")

print("\nVALIDATION COMPLETED!")
