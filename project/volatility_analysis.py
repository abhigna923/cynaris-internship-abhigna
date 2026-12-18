
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "dataset" / "nse_2024.parquet"
OUTPUT_DIR = BASE_DIR / "outputs"

df = pd.read_parquet(DATA_FILE)

df["date"] = pd.to_datetime(df["date"])
df = df.sort_values(["symbol", "date"])

df["daily_return"] = (
    df.groupby("symbol")["close"].pct_change() * 100
)

volatility = (
    df.groupby(["symbol", "name"])["daily_return"]
    .agg(
        average_return="mean",
        volatility="std",
        trading_days="count"
    )
    .reset_index()
)

# Exclude stocks with fewer than 100 return observations
volatility = volatility[
    volatility["trading_days"] >= 100
].copy()

volatility = volatility.sort_values(
    "volatility",
    ascending=False
)

print("\n===== TOP 10 MOST VOLATILE STOCKS =====")
print(volatility.head(10).to_string(index=False))

print("\n===== TOP 10 LEAST VOLATILE STOCKS =====")
print(
    volatility.tail(10)
    .sort_values("volatility")
    .to_string(index=False)
)

volatility.to_csv(
    OUTPUT_DIR / "stock_volatility.csv",
    index=False
)

print("\nSaved: stock_volatility.csv")
