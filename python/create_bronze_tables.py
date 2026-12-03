
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, text
from urllib.parse import quote_plus

# 1. Configuration
DATA_DIR = Path("datasets/source")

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

engine = create_engine(connection_url)

# 2. CSV to SQL table mapping
datasets = {
    "olist_customers_dataset.csv": "customers",
    "olist_geolocation_dataset.csv": "geolocation",
    "olist_orders_dataset.csv": "orders",
    "olist_order_items_dataset.csv": "order_items",
    "olist_order_payments_dataset.csv": "order_payments",
    "olist_order_reviews_dataset.csv": "order_reviews",
    "olist_products_dataset.csv": "products",
    "olist_sellers_dataset.csv": "sellers",
    "product_category_name_translation.csv": "product_category_name_translation"
}

try:
    with engine.begin() as connection:

        # 3. Create raw schema if it does not exist
        connection.execute(text("""
            IF NOT EXISTS (
                SELECT 1
                FROM sys.schemas
                WHERE name = 'raw'
            )
            EXEC('CREATE SCHEMA raw')
        """))

        print("RAW SCHEMA VERIFIED!")

        # 4. Create tables
        for file_name, table_name in datasets.items():

            file_path = DATA_DIR / file_name

            if not file_path.exists():
                print(f"FILE NOT FOUND: {file_name}")
                continue

            # Read only CSV headers
            df = pd.read_csv(file_path, nrows=0)

            columns = df.columns.tolist()

            # Safely quote column names
            column_definitions = ", ".join(
                f"[{col.replace(']', ']]')}] NVARCHAR(MAX) NULL"
                for col in columns
            )

            create_table_sql = f"""
                IF OBJECT_ID(
                    N'raw.{table_name}',
                    N'U'
                ) IS NULL
                BEGIN
                    CREATE TABLE [raw].[{table_name}] (
                        {column_definitions}
                    )
                END
            """

            connection.execute(text(create_table_sql))

            print(
                f"TABLE VERIFIED: raw.{table_name} "
                f"({len(columns)} columns)"
            )

    print("\nBRONZE TABLE CREATION COMPLETED!")

except Exception as error:
    print("\nTABLE CREATION FAILED!")
    print(error)

finally:
    engine.dispose()
