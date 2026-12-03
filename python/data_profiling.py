
import pandas as pd
from pathlib import Path

# =====================================
# ENTERPRISE RETAIL DATA WAREHOUSE
# DAY 02 - DATA PROFILING
# =====================================

# Change this to your actual project path
PROJECT_PATH = Path(r"C:\Users\USER\Desktop\Enterprise-Retail-Data-Warehouse")

SOURCE_PATH = PROJECT_PATH / "datasets" / "source"
REPORT_PATH = PROJECT_PATH / "reports"

REPORT_PATH.mkdir(parents=True, exist_ok=True)

# Find CSV files
csv_files = list(SOURCE_PATH.glob("*.csv"))

if not csv_files:
    raise FileNotFoundError(
        f"No CSV files found in: {SOURCE_PATH}"
    )

profiles = []

print("=" * 55)
print("OLIST DATA QUALITY REPORT")
print("=" * 55)

for file in csv_files:

    df = pd.read_csv(file)

    rows, columns = df.shape

    missing_values = int(df.isnull().sum().sum())

    duplicate_rows = int(df.duplicated().sum())

    missing_percentage = round(
        (missing_values / df.size) * 100, 2
    ) if df.size else 0

    profiles.append({
        "File_Name": file.name,
        "Rows": rows,
        "Columns": columns,
        "Missing_Values": missing_values,
        "Missing_Percentage": missing_percentage,
        "Duplicate_Rows": duplicate_rows
    })

    print(f"\nFile: {file.name}")
    print(f"Rows: {rows:,}")
    print(f"Columns: {columns}")
    print(f"Missing Values: {missing_values:,}")
    print(f"Duplicate Rows: {duplicate_rows:,}")

# Create report
report = pd.DataFrame(profiles)

report.to_csv(
    REPORT_PATH / "data_quality_report.csv",
    index=False
)

print("\n" + "=" * 55)
print("DATA PROFILING COMPLETED!")
print("Report saved in reports folder.")
print("=" * 55)
