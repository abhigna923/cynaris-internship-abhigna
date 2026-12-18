
import pandas as pd
import numpy as np
from pathlib import Path

# Output folder: main project folder
OUTPUT_DIR = Path(__file__).resolve().parents[1]

# Original dataset
data = {
    "Name": [" Alice ", "BOB", "Charlie", "Alice", "David", None,
             "Eva", "Frank", "Grace", "BOB"],
    "Age": [25, 30, np.nan, 25, 150, 28, 35, np.nan, 29, 30],
    "Salary": [30000, 45000, 50000, 30000, 60000, 40000,
               np.nan, 55000, 48000, 45000],
    "City": ["Bangalore", "MUMBAI", "Delhi", "Bangalore",
             "Chennai", "Delhi", "mumbai ", None, "Bangalore", "MUMBAI"]
}

df = pd.DataFrame(data)

# Capture original quality metrics
original_rows = len(df)
original_missing = int(df.isnull().sum().sum())
original_duplicates = int(df.duplicated().sum())

# Handle missing values
df["Name"] = df["Name"].fillna(df["Name"].mode()[0])
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())
df["City"] = df["City"].fillna(df["City"].mode()[0])

# Standardise text
df["Name"] = df["Name"].str.strip().str.title()
df["City"] = df["City"].str.strip().str.title()

# Remove duplicates
duplicates_removed = int(df.duplicated().sum())
df = df.drop_duplicates().copy()

# Detect and cap outliers using IQR
outlier_counts = {}

for column in ["Age", "Salary"]:
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = (
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    )

    outlier_counts[column] = int(outliers.sum())

    df[column] = df[column].clip(
        lower=lower_limit,
        upper=upper_limit
    )

# Save cleaned dataset
csv_path = OUTPUT_DIR / "cleaned_dataset.csv"
df.to_csv(csv_path, index=False)

# Final quality metrics
final_rows = len(df)
final_missing = int(df.isnull().sum().sum())
final_duplicates = int(df.duplicated().sum())

# Create before/after comparison
comparison = f"""
# Data Quality Comparison

| Metric | Before Cleaning | After Cleaning |
|---|---:|---:|
| Total Rows | {original_rows} | {final_rows} |
| Missing Values | {original_missing} | {final_missing} |
| Duplicate Rows | {original_duplicates} | {final_duplicates} |

## Cleaning Actions

1. Filled missing Name values using mode.
2. Filled missing Age values using median.
3. Filled missing Salary values using mean.
4. Filled missing City values using mode.
5. Standardised Name and City using strip() and title().
6. Removed {duplicates_removed} duplicate rows.
7. Detected and capped outliers using the IQR method.

## Outlier Detection Results

| Column | Outliers Detected |
|---|---:|
| Age | {outlier_counts['Age']} |
| Salary | {outlier_counts['Salary']} |

## Cleaning Decisions

- Mean imputation was used for Salary.
- Median imputation was used for Age because it is less affected by extreme values.
- Mode imputation was used for categorical columns.
- Duplicate records were removed.
- IQR capping was applied to Age and Salary.
- Outliers were capped rather than deleted to retain records.

## Final Result

- Final rows: {final_rows}
- Final columns: {len(df.columns)}
- Remaining missing values: {final_missing}
- Remaining duplicate rows: {final_duplicates}

The cleaned dataset is saved as `cleaned_dataset.csv`.
"""

log_path = OUTPUT_DIR / "cleaning_log.md"
log_path.write_text(comparison, encoding="utf-8")

# Display results
print("\nBEFORE AND AFTER COMPARISON")
print(comparison)

print("\nCLEANED DATASET")
print(df)

print("\nDELIVERABLES CREATED SUCCESSFULLY")
print(csv_path)
print(log_path)
