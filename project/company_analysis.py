
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# --------------------------------------------------
# PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "dataset" / "nse_2024.parquet"
OUTPUT_DIR = BASE_DIR / "outputs"

sns.set_theme(style="whitegrid", context="talk")

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

df = pd.read_parquet(DATA_FILE)

df["date"] = pd.to_datetime(df["date"])

# Focus on EQ series for company-level analysis
eq = df[df["series"] == "EQ"].copy()

# --------------------------------------------------
# COMPANY-LEVEL AGGREGATION
# --------------------------------------------------

company = (
    eq.groupby(["symbol", "name"])
    .agg(
        total_turnover=("turnover", "sum"),
        total_volume=("volume", "sum"),
        total_trading_records=("date", "count"),
        average_close=("close", "mean"),
        average_daily_turnover=("turnover", "mean"),
        total_trades=("trades", "sum")
    )
    .reset_index()
)

company = company.sort_values(
    "total_turnover",
    ascending=False
)

# Calculate percentage contribution
market_turnover = company["total_turnover"].sum()

company["turnover_share_percentage"] = (
    company["total_turnover"] / market_turnover
) * 100

# --------------------------------------------------
# SAVE COMPANY REPORT
# --------------------------------------------------

company.to_csv(
    OUTPUT_DIR / "company_market_analysis.csv",
    index=False
)

# --------------------------------------------------
# TOP 10 COMPANIES
# --------------------------------------------------

top10 = company.head(10)

print("\n===== TOP 10 COMPANIES BY TURNOVER =====")

print(
    top10[
        [
            "symbol",
            "name",
            "total_turnover",
            "turnover_share_percentage",
            "total_trading_records"
        ]
    ].to_string(index=False)
)

# --------------------------------------------------
# TOP 10 TURNOVER GRAPH
# --------------------------------------------------

plt.figure(figsize=(14, 8))

sns.barplot(
    data=top10,
    x="total_turnover",
    y="symbol"
)

plt.title(
    "Top 10 Companies by Total Market Turnover",
    fontsize=18,
    fontweight="bold"
)

plt.xlabel("Total Turnover")
plt.ylabel("Company Symbol")
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "10_top_companies_turnover.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# --------------------------------------------------
# TOP 10 MARKET SHARE GRAPH
# --------------------------------------------------

plt.figure(figsize=(14, 8))

sns.barplot(
    data=top10,
    x="turnover_share_percentage",
    y="symbol"
)

plt.title(
    "Top 10 Companies: Share of Total Turnover",
    fontsize=18,
    fontweight="bold"
)

plt.xlabel("Turnover Contribution (%)")
plt.ylabel("Company Symbol")
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "11_company_turnover_share.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# --------------------------------------------------
# SUMMARY
# --------------------------------------------------

print("\n===== COMPANY ANALYSIS SUMMARY =====")

print("Number of EQ company-symbol combinations:", len(company))

print(
    "Total EQ turnover:",
    round(market_turnover, 2)
)

print(
    "Top 10 turnover contribution:",
    round(top10["turnover_share_percentage"].sum(), 2),
    "%"
)

print("\nSaved:")
print("- company_market_analysis.csv")
print("- 10_top_companies_turnover.png")
print("- 11_company_turnover_share.png")

print("\nCompany analysis completed successfully!")
