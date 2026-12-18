
import pandas as pd
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "dataset" / "nse_2024.parquet"
OUTPUT_DIR = BASE_DIR / "outputs"

df = pd.read_parquet(DATA_FILE)

df["date"] = pd.to_datetime(df["date"])
df = df.sort_values(["symbol", "date"])

df["daily_return"] = (
    df.groupby("symbol")["close"]
    .pct_change() * 100
)

returns = df["daily_return"].dropna()

print("\n===== DAILY RETURN ANALYSIS =====")
print(f"Valid daily return records: {len(returns):,}")
print(f"Average daily return: {returns.mean():.4f}%")
print(f"Median daily return: {returns.median():.4f}%")
print(f"Standard deviation: {returns.std():.4f}%")
print(f"Minimum daily return: {returns.min():.4f}%")
print(f"Maximum daily return: {returns.max():.4f}%")

print("\n===== RETURN DISTRIBUTION =====")
print(f"Positive return records: {(returns > 0).sum():,}")
print(f"Negative return records: {(returns < 0).sum():,}")
print(f"Zero return records: {(returns == 0).sum():,}")

summary = pd.DataFrame({
    "Metric": [
        "Valid return records",
        "Average daily return (%)",
        "Median daily return (%)",
        "Standard deviation (%)",
        "Minimum daily return (%)",
        "Maximum daily return (%)",
        "Positive return records",
        "Negative return records",
        "Zero return records"
    ],
    "Value": [
        len(returns),
        returns.mean(),
        returns.median(),
        returns.std(),
        returns.min(),
        returns.max(),
        (returns > 0).sum(),
        (returns < 0).sum(),
        (returns == 0).sum()
    ]
})

summary.to_csv(
    OUTPUT_DIR / "daily_return_statistics.csv",
    index=False
)

print("\nSaved: daily_return_statistics.csv")
