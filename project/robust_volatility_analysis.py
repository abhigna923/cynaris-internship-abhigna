
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "dataset" / "nse_2024.parquet"
OUTPUT_DIR = BASE_DIR / "outputs"

df = pd.read_parquet(DATA_FILE)

df["date"] = pd.to_datetime(df["date"])
df = df.sort_values(["symbol", "series", "date"])

# Calculate returns separately for each stock and series
df["daily_return"] = (
    df.groupby(["symbol", "series"])["close"].pct_change() * 100
)

# Original volatility
raw = (
    df.groupby(["symbol", "name", "series"])["daily_return"]
    .agg(
        raw_average_return="mean",
        raw_volatility="std",
        raw_observations="count"
    )
    .reset_index()
)

# Sensitivity check: exclude extreme daily returns
filtered = df[
    df["daily_return"].between(-50, 100)
].copy()

robust = (
    filtered.groupby(["symbol", "name", "series"])["daily_return"]
    .agg(
        filtered_average_return="mean",
        filtered_volatility="std",
        filtered_observations="count"
    )
    .reset_index()
)

# Keep stocks with at least 100 filtered observations
robust = robust[
    robust["filtered_observations"] >= 100
].copy()

robust = robust.sort_values(
    "filtered_volatility",
    ascending=False
)

print("\n===== VOLATILITY AFTER EXTREME-RETURN FILTERING =====")
print(robust.head(10).to_string(index=False))

print("\n===== LEAST VOLATILE STOCKS =====")
print(
    robust.tail(10)
    .sort_values("filtered_volatility")
    .to_string(index=False)
)

print("\n===== FILTERING SUMMARY =====")
print("Original return observations:", df["daily_return"].notna().sum())
print("Excluded extreme observations:", 
      (df["daily_return"].notna() & ~df["daily_return"].between(-50, 100)).sum())
print("Remaining observations:", filtered["daily_return"].notna().sum())

robust.to_csv(
    OUTPUT_DIR / "robust_stock_volatility.csv",
    index=False
)

raw.to_csv(
    OUTPUT_DIR / "raw_stock_volatility_by_series.csv",
    index=False
)

print("\nSaved:")
print("robust_stock_volatility.csv")
print("raw_stock_volatility_by_series.csv")
