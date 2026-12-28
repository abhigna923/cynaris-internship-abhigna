
import pandas as pd
import numpy as np
import os

# ==========================================
# NSE 2024 - KPI ANALYSIS
# ==========================================

df = pd.read_parquet("dataset/nse_2024.parquet")
df["date"] = pd.to_datetime(df["date"])

os.makedirs("kpi_outputs", exist_ok=True)

# Calculate returns and intraday range
df["daily_return"] = np.where(
    df["prev_close"] != 0,
    ((df["close"] - df["prev_close"]) / df["prev_close"]) * 100,
    np.nan
)

df["intraday_range"] = np.where(
    df["open"] != 0,
    ((df["high"] - df["low"]) / df["open"]) * 100,
    np.nan
)

# 1. Total Trading Turnover
total_turnover = df["turnover"].sum()

# 2. Average Trading Volume
average_volume = df["volume"].mean()

# 3. Total Number of Trades
total_trades = df["trades"].sum()

# 4. Average Market Participation
daily_participation = df.groupby("date")["symbol"].nunique()
average_participation = daily_participation.mean()

# 5. Average Intraday Price Range
average_intraday_range = df["intraday_range"].mean()

# 6. Average Daily Return
average_daily_return = df["daily_return"].mean()

# 7. Market Volatility
market_volatility = df["daily_return"].std()

# 8. Monthly Market Turnover
monthly_turnover = (
    df.groupby(df["date"].dt.to_period("M"))["turnover"]
    .sum()
    .reset_index()
)
monthly_turnover["date"] = monthly_turnover["date"].astype(str)

monthly_turnover.rename(
    columns={"turnover": "monthly_turnover"},
    inplace=True
)

monthly_turnover.to_csv(
    "kpi_outputs/monthly_turnover.csv", index=False
)

average_monthly_turnover = monthly_turnover[
    "monthly_turnover"
].mean()

# 9. Positive Return Ratio
valid_returns = df["daily_return"].dropna()

positive_return_ratio = (
    (valid_returns > 0).sum() / len(valid_returns)
) * 100

# 10. Top 10 Companies' Turnover Share
company_turnover = df.groupby("symbol")["turnover"].sum()

top_10_turnover = company_turnover.nlargest(10).sum()

top_10_turnover_share = (
    top_10_turnover / total_turnover
) * 100

# ==========================================
# COMPLETE KPI SUMMARY
# ==========================================

kpi_summary = pd.DataFrame({
    "KPI": [
        "Total Trading Turnover",
        "Average Trading Volume",
        "Total Number of Trades",
        "Average Market Participation",
        "Average Intraday Price Range (%)",
        "Average Daily Return (%)",
        "Market Volatility (%)",
        "Average Monthly Market Turnover",
        "Positive Return Ratio (%)",
        "Top 10 Companies Turnover Share (%)"
    ],
    "Value": [
        total_turnover,
        average_volume,
        total_trades,
        average_participation,
        average_intraday_range,
        average_daily_return,
        market_volatility,
        average_monthly_turnover,
        positive_return_ratio,
        top_10_turnover_share
    ]
})

kpi_summary.to_csv(
    "kpi_outputs/kpi_summary.csv", index=False
)

print("\n========== NSE 2024 KPI SUMMARY ==========\n")
print(kpi_summary.to_string(index=False))

print("\nMonthly turnover:")
print(monthly_turnover.to_string(index=False))

print("\nAll 10 KPIs calculated successfully!")
print("Output files saved in kpi_outputs/")
