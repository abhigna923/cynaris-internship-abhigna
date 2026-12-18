
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "dataset" / "nse_2024.parquet"
OUTPUT_DIR = BASE_DIR / "outputs"

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

print("Loading NSE 2024 dataset...")

df = pd.read_parquet(DATA_FILE)

df["date"] = pd.to_datetime(df["date"])

# --------------------------------------------------
# DAILY MARKET SUMMARY
# --------------------------------------------------

daily_summary = (
    df.groupby("date")
    .agg(
        trading_records=("symbol", "count"),
        total_volume=("volume", "sum"),
        total_turnover=("turnover", "sum"),
        average_close=("close", "mean"),
        unique_companies=("symbol", "nunique"),
        total_trades=("trades", "sum")
    )
    .reset_index()
)

# --------------------------------------------------
# MONTHLY MARKET SUMMARY
# --------------------------------------------------

monthly_summary = (
    df.groupby(df["date"].dt.month)
    .agg(
        trading_records=("symbol", "count"),
        total_volume=("volume", "sum"),
        total_turnover=("turnover", "sum"),
        average_close=("close", "mean"),
        unique_companies=("symbol", "nunique"),
        total_trades=("trades", "sum")
    )
    .reset_index()
)

monthly_summary.rename(
    columns={"date": "month"},
    inplace=True
)

# --------------------------------------------------
# COMPANY SUMMARY
# --------------------------------------------------

company_summary = (
    df[df["series"] == "EQ"]
    .groupby(["symbol", "name"])
    .agg(
        total_turnover=("turnover", "sum"),
        total_volume=("volume", "sum"),
        total_trades=("trades", "sum"),
        trading_records=("date", "count")
    )
    .reset_index()
)

company_summary = company_summary.sort_values(
    "total_turnover",
    ascending=False
)

# --------------------------------------------------
# SAVE DASHBOARD FILES
# --------------------------------------------------

daily_summary.to_csv(
    OUTPUT_DIR / "dashboard_daily_summary.csv",
    index=False
)

monthly_summary.to_csv(
    OUTPUT_DIR / "dashboard_monthly_summary.csv",
    index=False
)

company_summary.to_csv(
    OUTPUT_DIR / "dashboard_company_summary.csv",
    index=False
)

# --------------------------------------------------
# VALIDATION
# --------------------------------------------------

print("\n===== DASHBOARD DATA SUMMARY =====")

print("Daily records:", len(daily_summary))
print("Monthly records:", len(monthly_summary))
print("Company records:", len(company_summary))

print("\nDaily summary preview:")
print(daily_summary.head().to_string(index=False))

print("\nMonthly summary preview:")
print(monthly_summary.to_string(index=False))

print("\nDashboard datasets saved successfully:")
print("- dashboard_daily_summary.csv")
print("- dashboard_monthly_summary.csv")
print("- dashboard_company_summary.csv")
    