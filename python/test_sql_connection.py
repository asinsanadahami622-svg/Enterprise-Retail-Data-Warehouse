
from sqlalchemy import create_engine, text
from urllib.parse import quote_plus

# SQL Server connection details
server = r"localhost\SQLEXPRESS"
database = "Retail_Bronze"
driver = "ODBC Driver 17 for SQL Server"

# Connection string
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

try:
    engine = create_engine(connection_url)

    with engine.connect() as connection:

        result = connection.execute(
            text("SELECT DB_NAME()")
        )

        print("SQL SERVER CONNECTION SUCCESSFUL!")
        print("Connected Database:", result.scalar())

    engine.dispose()

except Exception as error:
    print("CONNECTION FAILED!")
    print(error)
