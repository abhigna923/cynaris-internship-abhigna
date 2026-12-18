
# Data Quality Comparison

| Metric | Before Cleaning | After Cleaning |
|---|---:|---:|
| Total Rows | 10 | 8 |
| Missing Values | 5 | 0 |
| Duplicate Rows | 1 | 0 |

## Cleaning Actions

1. Filled missing Name values using mode.
2. Filled missing Age values using median.
3. Filled missing Salary values using mean.
4. Filled missing City values using mode.
5. Standardised Name and City using strip() and title().
6. Removed 2 duplicate rows.
7. Detected and capped outliers using the IQR method.

## Outlier Detection Results

| Column | Outliers Detected |
|---|---:|
| Age | 1 |
| Salary | 1 |

## Cleaning Decisions

- Mean imputation was used for Salary.
- Median imputation was used for Age because it is less affected by extreme values.
- Mode imputation was used for categorical columns.
- Duplicate records were removed.
- IQR capping was applied to Age and Salary.
- Outliers were capped rather than deleted to retain records.

## Final Result

- Final rows: 8
- Final columns: 4
- Remaining missing values: 0
- Remaining duplicate rows: 0

The cleaned dataset is saved as `cleaned_dataset.csv`.
