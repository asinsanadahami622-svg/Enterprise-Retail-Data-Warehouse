
import pandas as pd
from pathlib import Path

DATA_DIR = Path("datasets/source")

# Dataset and key definitions
key_rules = {
    "olist_customers_dataset.csv": ["customer_id"],
    "olist_orders_dataset.csv": ["order_id"],
    "olist_order_items_dataset.csv": ["order_id", "order_item_id"],
    "olist_order_payments_dataset.csv": ["order_id", "payment_sequential"],
    "olist_order_reviews_dataset.csv": ["review_id"],
    "olist_products_dataset.csv": ["product_id"],
    "olist_sellers_dataset.csv": ["seller_id"],
    "product_category_name_translation.csv": ["product_category_name"]
}

print("\n===== PRIMARY KEY VALIDATION =====")

for file_name, key_columns in key_rules.items():

    df = pd.read_csv(DATA_DIR / file_name)

    # Check missing key values
    missing_keys = df[key_columns].isnull().any(axis=1).sum()

    # Check duplicate key combinations
    duplicate_keys = df.duplicated(
        subset=key_columns
    ).sum()

    print("\nDataset:", file_name)
    print("Total Rows:", len(df))
    print("Key Columns:", key_columns)
    print("Missing Keys:", missing_keys)
    print("Duplicate Keys:", duplicate_keys)

    if missing_keys == 0 and duplicate_keys == 0:
        print("Status: PASS")
    else:
        print("Status: INVESTIGATION REQUIRED")


# Geolocation special validation
geo = pd.read_csv(
    DATA_DIR / "olist_geolocation_dataset.csv"
)

print("\n===== GEOLOCATION VALIDATION =====")
print("Total Rows:", len(geo))
print(
    "Duplicate postal codes:",
    geo.duplicated(
        subset=["geolocation_zip_code_prefix"]
    ).sum()
)

print("\nKEY VALIDATION COMPLETED!")
