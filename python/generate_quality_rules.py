
import pandas as pd
from pathlib import Path

REPORT_DIR = Path("reports")
REPORT_DIR.mkdir(exist_ok=True)

rules = [
    ["Customers", "customer_id", "Primary Key", "Must be unique and not null", "PASS"],
    ["Orders", "order_id", "Primary Key", "Must be unique and not null", "PASS"],
    ["Order Items", "order_id + order_item_id", "Composite Key", "Combination must be unique and not null", "PASS"],
    ["Payments", "order_id + payment_sequential", "Composite Key", "Combination must be unique and not null", "PASS"],
    ["Reviews", "review_id + order_id", "Composite Key", "Combination must be unique and not null", "PASS"],
    ["Products", "product_id", "Primary Key", "Must be unique and not null", "PASS"],
    ["Sellers", "seller_id", "Primary Key", "Must be unique and not null", "PASS"],
    ["Category Translation", "product_category_name", "Primary Key", "Must be unique and not null", "PASS"],
    ["Reviews", "review_score", "Range Check", "Must be between 1 and 5", "PASS"],
    ["Orders", "Delivery Dates", "Business Rule", "Investigate missing dates based on order status", "INVESTIGATED"],
    ["Products", "Product Attributes", "Completeness", "Investigate missing product attributes", "INVESTIGATED"],
    ["Reviews", "Review Comments", "Completeness", "Missing comments are allowed", "INVESTIGATED"],
    ["Geolocation", "geolocation_zip_code_prefix", "Uniqueness", "Postal code duplicates require investigation", "PENDING"]
]

df = pd.DataFrame(
    rules,
    columns=[
        "Dataset",
        "Column",
        "Rule_Type",
        "Business_Rule",
        "Status"
    ]
)

output_file = REPORT_DIR / "data_quality_rules.csv"

df.to_csv(output_file, index=False)

print("DATA QUALITY RULES GENERATED!")
print("File:", output_file)
print("\n", df.to_string(index=False))
