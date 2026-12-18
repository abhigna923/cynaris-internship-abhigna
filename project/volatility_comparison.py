
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# --------------------------------------------------
# PATHS AND SETTINGS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"

RAW_FILE = OUTPUT_DIR / "raw_stock_volatility_by_series.csv"
FILTERED_FILE = OUTPUT_DIR / "robust_stock_volatility.csv"

MIN_OBSERVATIONS = 100

sns.set_theme(style="whitegrid", context="talk")

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

raw = pd.read_csv(RAW_FILE)
filtered = pd.read_csv(FILTERED_FILE)

print("Raw records:", len(raw))
print("Filtered records:", len(filtered))

# --------------------------------------------------
# APPLY SAME ELIGIBILITY RULE
# --------------------------------------------------

raw = raw[
    raw["raw_observations"] >= MIN_OBSERVATIONS
].copy()

# --------------------------------------------------
# MERGE MATCHING STOCK-SERIES COMBINATIONS
# --------------------------------------------------

comparison = pd.merge(
    raw,
    filtered,
    on=["symbol", "series"],
    how="inner",
    suffixes=("_raw", "_filtered")
)

comparison = comparison.dropna(
    subset=["raw_volatility", "filtered_volatility"]
).copy()

# --------------------------------------------------
# CALCULATE CHANGES
# --------------------------------------------------

comparison["volatility_reduction"] = (
    comparison["raw_volatility"]
    - comparison["filtered_volatility"]
)

comparison["reduction_percentage"] = (
    comparison["volatility_reduction"]
    / comparison["raw_volatility"].replace(0, pd.NA)
) * 100

comparison["observations_removed"] = (
    comparison["raw_observations"]
    - comparison["filtered_observations"]
)

comparison = comparison.sort_values(
    "raw_volatility",
    ascending=False
)

# --------------------------------------------------
# SAVE COMPARISON
# --------------------------------------------------

comparison.to_csv(
    OUTPUT_DIR / "volatility_comparison.csv",
    index=False
)

# --------------------------------------------------
# PRINT SUMMARY
# --------------------------------------------------

print("\n===== FAIR VOLATILITY COMPARISON =====")

print(
    comparison[
        [
            "symbol",
            "series",
            "raw_observations",
            "filtered_observations",
            "raw_volatility",
            "filtered_volatility",
            "reduction_percentage"
        ]
    ].head(15).to_string(index=False)
)

print("\n===== COMPARISON SUMMARY =====")

print("Minimum raw observations required:", MIN_OBSERVATIONS)
print("Eligible raw stock-series combinations:", len(raw))
print("Matched combinations:", len(comparison))

print(
    "Average raw volatility:",
    round(comparison["raw_volatility"].mean(), 4)
)

print(
    "Average filtered volatility:",
    round(comparison["filtered_volatility"].mean(), 4)
)

print(
    "Average volatility change:",
    round(
        (
            comparison["filtered_volatility"]
            - comparison["raw_volatility"]
        ).mean(),
        4
    )
)

print(
    "Average observations removed:",
    round(comparison["observations_removed"].mean(), 2)
)

# --------------------------------------------------
# GRAPH 1: RAW VS FILTERED VOLATILITY
# --------------------------------------------------

top10 = comparison.head(10).copy()

plot_data = top10.melt(
    id_vars="symbol",
    value_vars=[
        "raw_volatility",
        "filtered_volatility"
    ],
    var_name="Analysis",
    value_name="Volatility"
)

plt.figure(figsize=(15, 8))

sns.barplot(
    data=plot_data,
    x="symbol",
    y="Volatility",
    hue="Analysis"
)

plt.title(
    "Raw vs Filtered Volatility: Top 10 Stocks",
    fontsize=18,
    fontweight="bold"
)

plt.xlabel("Stock Symbol")
plt.ylabel("Daily Return Volatility (%)")
plt.xticks(rotation=35, ha="right")
plt.legend(title="Analysis")
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "08_raw_vs_filtered_volatility.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# --------------------------------------------------
# GRAPH 2: FILTERED VOLATILITY RANKING
# --------------------------------------------------

top_filtered = comparison.nlargest(
    10,
    "filtered_volatility"
)

plt.figure(figsize=(13, 7))

sns.barplot(
    data=top_filtered,
    x="filtered_volatility",
    y="symbol"
)

plt.title(
    "Top 10 Stocks by Filtered Volatility",
    fontsize=18,
    fontweight="bold"
)

plt.xlabel("Filtered Daily Return Volatility (%)")
plt.ylabel("Stock Symbol")
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "09_top_filtered_volatility.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# --------------------------------------------------
# FINAL OUTPUT
# --------------------------------------------------

print("\nSaved files:")
print("- volatility_comparison.csv")
print("- 08_raw_vs_filtered_volatility.png")
print("- 09_top_filtered_volatility.png")

print("\nFair volatility comparison completed!")
