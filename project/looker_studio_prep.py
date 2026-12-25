
from pathlib import Path
import pandas as pd

# --------------------------------------------------
# 1. PATH SETUP
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "dataset" / "nse_2024.parquet"
OUTPUT_DIR = BASE_DIR / "looker_studio_data"

OUTPUT_DIR.mkdir(exist_ok=True)

# --------------------------------------------------
# 2. LOAD DATA
# --------------------------------------------------

print("Loading NSE 2024 dataset...")

df = pd.read_parquet(DATA_PATH)

df["date"] = pd.to_datetime(df["date"])

print("Dataset loaded successfully!")
print("Original shape:", df.shape)

# --------------------------------------------------
# 3. DATA VALIDATION
# --------------------------------------------------

required_columns = [
    "date", "symbol", "name", "close",
    "volume", "turnover", "trades"
]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    raise ValueError(f"Missing columns: {missing_columns}")

df = df.dropna(subset=["date", "symbol", "turnover"])

# --------------------------------------------------
# 4. DAILY MARKET TRENDS
# --------------------------------------------------

daily_summary = (
    df.groupby("date", as_index=False)
    .agg(
        total_turnover=("turnover", "sum"),
        total_volume=("volume", "sum"),
        total_trades=("trades", "sum"),
        average_close=("close", "mean"),
        active_companies=("symbol", "nunique")
    )
)

daily_summary["date"] = daily_summary["date"].dt.strftime("%Y-%m-%d")

daily_summary.to_csv(
    OUTPUT_DIR / "daily_market_trends.csv",
    index=False
)

# --------------------------------------------------
# 5. COMPANY-WISE SUMMARY
# --------------------------------------------------

company_summary = (
    df.groupby(["symbol", "name"], as_index=False)
    .agg(
        total_turnover=("turnover", "sum"),
        total_volume=("volume", "sum"),
        total_trades=("trades", "sum"),
        average_close=("close", "mean"),
        highest_price=("high", "max"),
        lowest_price=("low", "min"),
        trading_days=("date", "nunique")
    )
)

company_summary = company_summary.sort_values(
    "total_turnover", ascending=False
)

company_summary["turnover_share_pct"] = (
    company_summary["total_turnover"]
    / company_summary["total_turnover"].sum()
) * 100

company_summary.to_csv(
    OUTPUT_DIR / "company_summary.csv",
    index=False
)

# --------------------------------------------------
# 6. TOP 10 COMPANIES + OTHERS FOR PIE CHART
# --------------------------------------------------

top_10 = company_summary.head(10).copy()

other_turnover = company_summary.iloc[10:]["total_turnover"].sum()

pie_data = top_10[["symbol", "total_turnover"]].copy()

if other_turnover > 0:
    pie_data.loc[len(pie_data)] = [
        "Others", other_turnover
    ]

pie_data.rename(
    columns={
        "symbol": "company",
        "total_turnover": "turnover"
    },
    inplace=True
)

pie_data.to_csv(
    OUTPUT_DIR / "top_companies_pie.csv",
    index=False
)

# --------------------------------------------------
# 7. MONTHLY MARKET SUMMARY
# --------------------------------------------------

df["month"] = df["date"].dt.month

monthly_summary = (
    df.groupby("month", as_index=False)
    .agg(
        total_turnover=("turnover", "sum"),
        total_volume=("volume", "sum"),
        total_trades=("trades", "sum"),
        active_companies=("symbol", "nunique")
    )
)

monthly_summary.to_csv(
    OUTPUT_DIR / "monthly_market_trends.csv",
    index=False
)

# --------------------------------------------------
# 8. DASHBOARD KPI SCORECARD DATA
# --------------------------------------------------

kpi_data = pd.DataFrame([{
    "total_records": len(df),
    "unique_companies": df["symbol"].nunique(),
    "total_turnover": df["turnover"].sum(),
    "total_volume": df["volume"].sum(),
    "total_trades": df["trades"].sum(),
    "trading_days": df["date"].nunique()
}])

kpi_data.to_csv(
    OUTPUT_DIR / "dashboard_kpis.csv",
    index=False
)

# --------------------------------------------------
# 9. COMPLETION REPORT
# --------------------------------------------------

print("\n" + "=" * 50)
print("LOOKER STUDIO DATA PREPARATION COMPLETED")
print("=" * 50)

print("\nOriginal dataset:", df.shape)
print("Unique companies:", df["symbol"].nunique())
print("Trading days:", df["date"].nunique())

print("\nGenerated files:")

for file in OUTPUT_DIR.glob("*.csv"):
    print(f"  {file.name} - {file.stat().st_size / 1024:.2f} KB")

print("\nTop 5 companies by turnover:")
print(
    company_summary[
        ["symbol", "total_turnover"]
    ].head().to_string(index=False)
)

print("\nAll files saved in:", OUTPUT_DIR)
print("\nReady for Google Sheets and Looker Studio!")
