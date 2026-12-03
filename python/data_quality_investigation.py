
import pandas as pd
from pathlib import Path

DATA_DIR = Path("datasets/source")

# 1. Load Orders dataset
orders = pd.read_csv(DATA_DIR / "olist_orders_dataset.csv")

print("\n===== ORDER STATUS ANALYSIS =====")
print(orders["order_status"].value_counts(dropna=False))

# 2. Check missing delivery dates by order status
print("\n===== MISSING DELIVERY DATES BY STATUS =====")

for column in [
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date"
]:
    print(f"\nColumn: {column}")

    result = orders.groupby(
        "order_status"
    )[column].apply(
        lambda x: x.isna().sum()
    )

    print(result)

# 3. Check products with missing values
products = pd.read_csv(
    DATA_DIR / "olist_products_dataset.csv"
)

print("\n===== PRODUCTS WITH MISSING VALUES =====")

missing_products = products[
    products.isnull().any(axis=1)
]

print("Total affected product records:", len(missing_products))
print(missing_products.head(10).to_string(index=False))

# 4. Check reviews missing comments
reviews = pd.read_csv(
    DATA_DIR / "olist_order_reviews_dataset.csv"
)

print("\n===== REVIEW COMMENT ANALYSIS =====")

print("Total reviews:", len(reviews))
print("Missing titles:", reviews["review_comment_title"].isna().sum())
print("Missing messages:", reviews["review_comment_message"].isna().sum())

print("\nINVESTIGATION COMPLETED!")
