
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, text
from urllib.parse import quote_plus

DATA_DIR = Path("datasets/source")
FILE_NAME = "olist_sellers_dataset.csv"
TABLE_NAME = "sellers"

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

file_path = DATA_DIR / FILE_NAME

try:
    with engine.begin() as connection:

        existing_rows = connection.execute(
            text("SELECT COUNT(*) FROM raw.sellers")
        ).scalar()

        if existing_rows > 0:
            raise Exception(
                "Table already contains data. "
                "Loading stopped to prevent duplicates."
            )

        df = pd.read_csv(file_path, dtype=str)

        df.to_sql(
            name=TABLE_NAME,
            con=connection,
            schema="raw",
            if_exists="append",
            index=False,
            chunksize=1000
        )

        print("SELLERS DATA LOADED SUCCESSFULLY!")
        print("Rows loaded:", len(df))

    with engine.connect() as connection:
        count = connection.execute(
            text("SELECT COUNT(*) FROM raw.sellers")
        ).scalar()

        print("SQL SERVER ROW COUNT:", count)

except Exception as error:
    print("DATA LOADING FAILED!")
    print(error)

finally:
    engine.dispose()
