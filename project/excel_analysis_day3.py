
from pathlib import Path

import pandas as pd
import numpy as np

BASE = Path(__file__).resolve().parent
DATA = BASE / "dataset" / "nse_2024.parquet"
OUTPUT = BASE / "excel_analysis_outputs"

OUTPUT.mkdir(exist_ok=True)

print("Loading NSE 2024 dataset...")
df = pd.read_parquet(DATA)

df["date"] = pd.to_datetime(df["date"])
df["quarter"] = "Q" + df["date"].dt.quarter.astype(str)
df["month_name"] = df["date"].dt.strftime("%b")
df["daily_return_pct"] = (
    (df["close"] - df["prev_close"]) / df["prev_close"] * 100
).replace([np.inf, -np.inf], np.nan)

df["price_change"] = df["close"] - df["prev_close"]

# 1. Cleaned analysis dataset
analysis = df[
    [
        "date", "symbol", "name", "series", "open", "high",
        "low", "close", "prev_close", "volume", "turnover",
        "trades", "year", "month", "month_name", "quarter",
        "daily_return_pct", "price_change"
    ]
].copy()

# 2. Company summary
company = analysis.groupby(
    ["symbol", "name"], as_index=False
).agg(
    total_turnover=("turnover", "sum"),
    total_volume=("volume", "sum"),
    total_trades=("trades", "sum"),
    avg_close=("close", "mean"),
    first_close=("close", "first"),
    last_close=("close", "last"),
    avg_daily_return=("daily_return_pct", "mean")
)

company["period_return_pct"] = (
    (company["last_close"] - company["first_close"])
    / company["first_close"] * 100
)

company = company.sort_values(
    "total_turnover", ascending=False
)

# 3. Monthly summary
monthly = analysis.groupby(
    ["month", "month_name"], as_index=False
).agg(
    total_turnover=("turnover", "sum"),
    total_volume=("volume", "sum"),
    total_trades=("trades", "sum"),
    avg_daily_return=("daily_return_pct", "mean")
).sort_values("month")

# 4. Quarterly summary
quarterly = analysis.groupby(
    "quarter", as_index=False
).agg(
    total_turnover=("turnover", "sum"),
    total_volume=("volume", "sum"),
    total_trades=("trades", "sum"),
    avg_daily_return=("daily_return_pct", "mean")
)

# 5. Top 10 companies by turnover
top10 = company.nlargest(10, "total_turnover")

# 6. Regional analysis is not applicable to this dataset.
# Use company and quarter as the business dimensions instead.

# 7. KPI summary
kpis = pd.DataFrame({
    "KPI": [
        "Total Records",
        "Unique Companies",
        "Total Turnover",
        "Total Trading Volume",
        "Total Trades",
        "Average Daily Return (%)"
    ],
    "Value": [
        len(analysis),
        analysis["symbol"].nunique(),
        analysis["turnover"].sum(),
        analysis["volume"].sum(),
        analysis["trades"].sum(),
        analysis["daily_return_pct"].mean()
    ]
})

# 8. Export Excel-ready CSV files
exports = {
    "analysis_data": analysis,
    "company_summary": company,
    "monthly_summary": monthly,
    "quarterly_summary": quarterly,
    "top_10_companies": top10,
    "kpi_summary": kpis
}

for name, data in exports.items():
    data.to_csv(OUTPUT / f"{name}.csv", index=False)

# 9. Create Excel workbook with separate analysis sheets
workbook = BASE / "analysis_workbook.xlsx"

with pd.ExcelWriter(workbook, engine="openpyxl") as writer:
    kpis.to_excel(writer, sheet_name="KPI Summary", index=False)
    company.to_excel(writer, sheet_name="Company Summary", index=False)
    monthly.to_excel(writer, sheet_name="Monthly Summary", index=False)
    quarterly.to_excel(writer, sheet_name="Quarterly Summary", index=False)
    top10.to_excel(writer, sheet_name="Top 10 Companies", index=False)

print("\nANALYSIS COMPLETED")
print("Dataset shape:", analysis.shape)
print("Unique companies:", analysis["symbol"].nunique())
print("\nTop 10 companies by turnover:")
print(top10[["symbol", "total_turnover"]].to_string(index=False))
print("\nQuarterly summary:")
print(quarterly.to_string(index=False))
print("\nWorkbook created:", workbook)
print("CSV exports saved:", OUTPUT)
