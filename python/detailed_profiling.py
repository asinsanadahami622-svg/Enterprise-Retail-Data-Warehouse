
import pandas as pd
from pathlib import Path

# Project paths
PROJECT_PATH = Path(
    r"C:\Users\USER\Desktop\Enterprise-Retail-Data-Warehouse"
)

SOURCE_PATH = PROJECT_PATH / "datasets" / "source"
REPORT_PATH = PROJECT_PATH / "reports"

REPORT_PATH.mkdir(parents=True, exist_ok=True)

detailed_results = []

# Process all CSV files
for file in SOURCE_PATH.glob("*.csv"):

    df = pd.read_csv(file)

    for column in df.columns:

        missing = int(df[column].isnull().sum())

        total = len(df)

        missing_percentage = round(
            (missing / total) * 100, 2
        ) if total else 0

        unique_values = int(df[column].nunique())

        detailed_results.append({

            "File_Name": file.name,

            "Column_Name": column,

            "Data_Type": str(df[column].dtype),

            "Total_Rows": total,

            "Missing_Values": missing,

            "Missing_Percentage": missing_percentage,

            "Unique_Values": unique_values

        })

# Create detailed report
report = pd.DataFrame(detailed_results)

report.to_csv(
    REPORT_PATH / "detailed_data_quality_report.csv",
    index=False
)

print("DETAILED DATA PROFILING COMPLETED!")

print("\nColumns with Missing Values:")

print(
    report[report["Missing_Values"] > 0][
        ["File_Name", "Column_Name",
         "Missing_Values", "Missing_Percentage"]
    ].to_string(index=False)
)

print("\nReport saved successfully!")
