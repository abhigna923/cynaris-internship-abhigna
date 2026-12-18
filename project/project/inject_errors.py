import pandas as pd

# Load original clean dataset
df = pd.read_csv("project/cleaned_dataset.csv")

# Error 1: Missing Name
df.loc[0, "Name"] = None

# Error 2: Invalid Age
df.loc[1, "Age"] = 150

# Error 3: Negative Salary
df.loc[2, "Salary"] = -5000

# Save faulty dataset
df.to_csv("project/faulty_dataset.csv", index=False)

print("Three data quality errors injected successfully!")
print("\nFaulty Dataset:")
print(df.head())

print("\nSaved as project/faulty_dataset.csv")