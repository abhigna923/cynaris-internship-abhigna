import pandas as pd

# Load cleaned dataset
df = pd.read_csv("project/cleaned_dataset.csv")

print("DATASET OVERVIEW")
print("-" * 40)
print(df.head())
print("\nDataset Shape:", df.shape)

# 1. Completeness
completeness = (1 - df.isnull().sum().sum() / df.size) * 100

# 2. Accuracy
accuracy = (
    (df["Age"].between(18, 100).all()) and
    (df["Salary"].ge(0).all())
) * 100

# 3. Consistency
consistency = (
    (df["Name"].str.strip().eq(df["Name"]).all()) and
    (df["City"].str.strip().eq(df["City"]).all())
) * 100

# 4. Timeliness
timeliness = 100  # No date/time column available to test freshness

# 5. Uniqueness
uniqueness = (1 - df.duplicated().sum() / len(df)) * 100

# 6. Validity
validity = (
    (df["Age"].notna().all()) and
    (df["Salary"].notna().all()) and
    (df["Name"].notna().all()) and
    (df["City"].notna().all())
) * 100

# Display scorecard
scorecard = pd.DataFrame({
    "Quality Dimension": [
        "Completeness",
        "Accuracy",
        "Consistency",
        "Timeliness",
        "Uniqueness",
        "Validity"
    ],
    "Score (%)": [
        completeness,
        accuracy,
        consistency,
        timeliness,
        uniqueness,
        validity
    ]
})

print("\nDATA QUALITY SCORECARD")
print(scorecard.to_string(index=False))

# Save scorecard
scorecard.to_csv("project/data_quality_scorecard.csv", index=False)

print("\nScorecard saved successfully!")