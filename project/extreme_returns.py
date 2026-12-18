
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

returns = df["daily_return"].dropna()

print("\n===== EXTREME RETURN INVESTIGATION =====")

print(
    "Returns above +100%:",
    (returns > 100).sum()
)

print(
    "Returns below -50%:",
    (returns < -50).sum()
)

print(
    "Returns above +500%:",
    (returns > 500).sum()
)

columns = [
    "date", "symbol", "name",
    "prev_close", "close", "daily_return",
    "volume", "turnover"
]

extreme = (
    df.loc[returns.index, columns]
    .assign(abs_return=lambda x: x["daily_return"].abs())
    .sort_values("abs_return", ascending=False)
    .head(20)
)

print("\n===== TOP 20 EXTREME RETURNS =====")
print(extreme[columns].to_string(index=False))

extreme[columns].to_csv(
    OUTPUT_DIR / "extreme_returns.csv",
    index=False
)

print("\nSaved: extreme_returns.csv")
