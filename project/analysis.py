
import os
import warnings
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

warnings.filterwarnings("ignore")

# ==========================================================
# INDIAN STOCK MARKET - EXPLORATORY DATA ANALYSIS
# Professional Corporate Visualization
# ==========================================================

print("=" * 70)
print("       INDIAN STOCK MARKET - EXPLORATORY DATA ANALYSIS")
print("=" * 70)

# 1. CREATE OUTPUT DIRECTORY

OUTPUT_DIR = "project/outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 2. LOAD DATASET

print("\n1. LOADING DATASET")
print("-" * 70)

df = pd.read_parquet("project/dataset/nse_2024.parquet")

df["date"] = pd.to_datetime(df["date"], errors="coerce")
df = df.sort_values(["symbol", "date"]).reset_index(drop=True)

print("Dataset loaded successfully!")
print("Total records:", len(df))
print("Total columns:", len(df.columns))
print("Unique companies:", df["symbol"].nunique())

# 3. DATA QUALITY SUMMARY

print("\n2. DATA QUALITY SUMMARY")
print("-" * 70)

print("Missing values:", df.isnull().sum().sum())
print("Duplicate rows:", df.duplicated().sum())
print("Date range:", df["date"].min(), "to", df["date"].max())

# 4. CALCULATE DAILY RETURNS

print("\n3. CALCULATING DAILY STOCK RETURNS")
print("-" * 70)

df["daily_return"] = (
    df.groupby("symbol")["close"].pct_change() * 100
)

df["price_range"] = df["high"] - df["low"]

df["daily_volatility"] = (
    df["price_range"] / df["open"] * 100
)

print("Daily returns calculated.")
print("Daily volatility calculated.")

# 5. MONTHLY MARKET ANALYSIS

print("\n4. MONTHLY MARKET ANALYSIS")
print("-" * 70)

monthly = df.groupby("month").agg(
    total_volume=("volume", "sum"),
    total_turnover=("turnover", "sum"),
    average_close=("close", "mean"),
    trading_records=("symbol", "count")
).reset_index()

print(monthly.to_string(index=False))

monthly.to_csv(
    f"{OUTPUT_DIR}/monthly_market_summary.csv",
    index=False
)

# 6. TOP 10 STOCKS BY TURNOVER

print("\n5. TOP 10 STOCKS BY TURNOVER")
print("-" * 70)

top_stocks = (
    df.groupby(["symbol", "name"])["turnover"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

print(top_stocks.to_string(index=False))

top_stocks.to_csv(
    f"{OUTPUT_DIR}/top_10_stocks.csv",
    index=False
)

# 7. CORRELATION ANALYSIS

print("\n6. CORRELATION ANALYSIS")
print("-" * 70)

numeric_columns = [
    "open", "high", "low", "close",
    "prev_close", "volume", "turnover", "trades"
]

correlation = df[numeric_columns].corr()

print(correlation.round(2))

correlation.to_csv(
    f"{OUTPUT_DIR}/correlation_matrix.csv"
)

# 8. OUTLIER DETECTION USING IQR

print("\n7. OUTLIER DETECTION")
print("-" * 70)

columns_to_check = ["close", "volume", "turnover"]

outlier_results = []

for column in columns_to_check:

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    mask = (
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    )

    count = mask.sum()
    percentage = count / len(df) * 100

    outlier_results.append({
        "Column": column,
        "Q1": Q1,
        "Q3": Q3,
        "IQR": IQR,
        "Lower Limit": lower_limit,
        "Upper Limit": upper_limit,
        "Outlier Count": count,
        "Outlier Percentage": percentage
    })

    print(
        f"{column}: {count} outliers "
        f"({percentage:.2f}%)"
    )

outlier_summary = pd.DataFrame(outlier_results)

outlier_summary.to_csv(
    f"{OUTPUT_DIR}/outlier_summary.csv",
    index=False
)

# 9. PROFESSIONAL GRAPH SETTINGS

sns.set_theme(
    style="whitegrid",
    context="notebook",
    font_scale=1.0
)

plt.rcParams["figure.figsize"] = (12, 6)
plt.rcParams["axes.titleweight"] = "bold"
plt.rcParams["axes.titlesize"] = 15
plt.rcParams["axes.labelsize"] = 11
plt.rcParams["figure.dpi"] = 120

# GRAPH 1: MONTHLY TRADING VOLUME

print("\n8. CREATING VISUALIZATIONS")
print("-" * 70)

plt.figure(figsize=(12, 6))

sns.barplot(
    data=monthly,
    x="month",
    y="total_volume",
    color="#356A9A"
)

plt.title("Monthly NSE Trading Volume - 2024")
plt.xlabel("Month")
plt.ylabel("Total Trading Volume")
plt.xticks(range(12), [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
])

plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/01_monthly_volume.png")
plt.close()

# GRAPH 2: MONTHLY TURNOVER

plt.figure(figsize=(12, 6))

sns.lineplot(
    data=monthly,
    x="month",
    y="total_turnover",
    marker="o",
    linewidth=2.5,
    color="#356A9A"
)

plt.title("Monthly NSE Market Turnover - 2024")
plt.xlabel("Month")
plt.ylabel("Total Turnover")
plt.xticks(range(1, 13))

plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/02_monthly_turnover.png")
plt.close()

# GRAPH 3: CORRELATION HEATMAP

plt.figure(figsize=(11, 8))

sns.heatmap(
    correlation,
    annot=True,
    cmap="Blues",
    fmt=".2f",
    linewidths=0.5
)

plt.title("NSE Trading Variables - Correlation Heatmap")

plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/03_correlation_heatmap.png")
plt.close()

# GRAPH 4: TOP 10 STOCKS BY TURNOVER

plt.figure(figsize=(12, 7))

sns.barplot(
    data=top_stocks,
    x="turnover",
    y="symbol",
    color="#356A9A"
)

plt.title("Top 10 NSE Stocks by Total Turnover - 2024")
plt.xlabel("Total Turnover")
plt.ylabel("Stock Symbol")

plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/04_top_10_stocks.png")
plt.close()

# GRAPH 5: DAILY RETURNS DISTRIBUTION

returns = df["daily_return"].replace(
    [np.inf, -np.inf], np.nan
).dropna()

plt.figure(figsize=(12, 6))

sns.histplot(
    returns.clip(
        lower=returns.quantile(0.01),
        upper=returns.quantile(0.99)
    ),
    bins=60,
    kde=True,
    color="#356A9A"
)

plt.title("Distribution of Daily Stock Returns - 2024")
plt.xlabel("Daily Return (%)")
plt.ylabel("Frequency")

plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/05_daily_returns.png")
plt.close()

# GRAPH 6: VOLUME VS TURNOVER

# Sample records for a readable scatter plot.
# The calculations above still use the full dataset.

scatter_data = df.sample(
    n=min(10000, len(df)),
    random_state=42
)

plt.figure(figsize=(12, 6))

sns.scatterplot(
    data=scatter_data,
    x="volume",
    y="turnover",
    alpha=0.4,
    color="#356A9A",
    edgecolor=None
)

plt.xscale("log")
plt.yscale("log")

plt.title("Trading Volume vs Turnover - NSE 2024")
plt.xlabel("Trading Volume (log scale)")
plt.ylabel("Turnover (log scale)")

plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/06_volume_vs_turnover.png")
plt.close()

# GRAPH 7: OUTLIER BOXPLOTS

fig, axes = plt.subplots(1, 3, figsize=(16, 5))

for ax, column in zip(axes, columns_to_check):

    sns.boxplot(
        y=df[column],
        ax=ax,
        color="#9CBAD3"
    )

    ax.set_title(f"{column.capitalize()} Distribution")

    if column in ["volume", "turnover"]:
        ax.set_yscale("log")

plt.suptitle(
    "NSE 2024 - Outlier Analysis",
    fontsize=16,
    fontweight="bold"
)

plt.tight_layout()

plt.savefig(
    f"{OUTPUT_DIR}/07_outlier_boxplots.png"
)

plt.close()

# 10. SAVE COMPLETE ANALYSIS DATA

df.to_csv(
    f"{OUTPUT_DIR}/nse_2024_analysis.csv",
    index=False
)

# 11. FINAL SUMMARY

print("\n9. GENERATED OUTPUT FILES")
print("-" * 70)

files = sorted(os.listdir(OUTPUT_DIR))

for filename in files:
    print("Created:", filename)

print("\n" + "=" * 70)
print("       EDA ANALYSIS COMPLETED SUCCESSFULLY!")
print("=" * 70)

print("Total records analysed:", len(df))
print("Companies analysed:", df["symbol"].nunique())
print("Visualizations generated: 7")
print("Output folder:", OUTPUT_DIR)
print("\nOriginal dataset was not modified.")
print("=" * 70)
