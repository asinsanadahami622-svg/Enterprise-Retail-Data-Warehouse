
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, text
from urllib.parse import quote_plus
from datetime import datetime

DATA_DIR = Path("datasets/source")
CHUNK_SIZE = 20000

server = r"localhost\SQLEXPRESS"
database = "Retail_Bronze"
driver = "ODBC Driver 17 for SQL Server"

connection_string = (
    f"DRIVER={{{driver}}};"
    f"SERVER={server};"
    f"DATABASE={database};"
    "Trusted_Connection=yes;"
)

connection_url = (
    "mssql+pyodbc:///?odbc_connect="
    + quote_plus(connection_string)
)

engine = create_engine(
    connection_url,
    fast_executemany=True
)

datasets = {
    "olist_customers_dataset.csv": "customers",
    "olist_geolocation_dataset.csv": "geolocation",
    "olist_orders_dataset.csv": "orders",
    "olist_order_items_dataset.csv": "order_items",
    "olist_order_payments_dataset.csv": "order_payments",
    "olist_order_reviews_dataset.csv": "order_reviews",
    "olist_products_dataset.csv": "products",
    "product_category_name_translation.csv":
        "product_category_name_translation"
}

try:
    for file_name, table_name in datasets.items():

        file_path = DATA_DIR / file_name

        print(f"\nLoading: {file_name}")

        if not file_path.exists():
            print("FILE NOT FOUND - SKIPPED")
            continue

        with engine.begin() as connection:
            existing_rows = connection.execute(
                text(f"SELECT COUNT(*) FROM raw.[{table_name}]")
            ).scalar()

            if existing_rows > 0:
                print(
                    f"SKIPPED: raw.{table_name} "
                    "already contains data."
                )
                continue

            total_rows = 0

            for chunk in pd.read_csv(
                file_path,
                dtype=str,
                chunksize=CHUNK_SIZE
            ):
                chunk.to_sql(
                    name=table_name,
                    con=connection,
                    schema="raw",
                    if_exists="append",
                    index=False,
                    chunksize=1000
                )

                total_rows += len(chunk)

                print(
                    f"Loaded {total_rows:,} rows..."
                )

        print(
            f"SUCCESS: raw.{table_name} "
            f"| Rows: {total_rows:,}"
        )

    print("\nBRONZE ETL PIPELINE COMPLETED!")

except Exception as error:
    print("\nBRONZE ETL PIPELINE FAILED!")
    print(error)

finally:
    engine.dispose()
