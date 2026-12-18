
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "dataset" / "nse_2024.parquet"
OUTPUT_DIR = BASE_DIR / "outputs"

df = pd.read_parquet(DATA_FILE)

df["date"] = pd.to_datetime(df["date"])
df = df.sort_values(["symbol", "date"])

df["previous_record_date"] = (
    df.groupby("symbol")["date"].shift(1)
)

df["previous_record_close"] = (
    df.groupby("symbol")["close"].shift(1)
)

df["daily_return"] = (
    df.groupby("symbol")["close"].pct_change() * 100
)

df["previous_close_difference_pct"] = (
    (df["prev_close"] - df["previous_record_close"])
    / df["previous_record_close"] * 100
)

suspicious = df[
    (df["daily_return"] > 100) |
    (df["daily_return"] < -50)
].copy()

columns = [
    "date",
    "symbol",
    "name",
    "series",
    "previous_record_date",
    "previous_record_close",
    "prev_close",
    "close",
    "daily_return",
    "previous_close_difference_pct"
]

suspicious = suspicious.sort_values(
    "daily_return",
    key=lambda values: values.abs(),
    ascending=False
)

print("\n===== PRICE VALIDATION =====")
print("Suspicious records:", len(suspicious))

print("\n===== TOP 20 PRICE COMPARISONS =====")
print(suspicious[columns].head(20).to_string(index=False))

suspicious[columns].to_csv(
    OUTPUT_DIR / "return_validation.csv",
    index=False
)

print("\nSaved: return_validation.csv")
