
import pandas as pd

df = pd.read_csv("Heart Attack Analysis.csv")

# Inspect the original dataset
print("Original shape:", df.shape)
print(df.head())
print(df.info())

# Check for missing values
print("\nMissing values per column:")
print(df.isnull().sum())

# Check for duplicate records
print("\nDuplicate records:", df.duplicated().sum())

# Remove duplicate records
df = df.drop_duplicates().reset_index(drop=True)

# Inspect category values
for col in ["sex", "cp", "fbs", "restecg",
            "exng", "slp", "caa", "thall", "output"]:
    print(col, sorted(df[col].unique()))

# Confirm that the target is binary
assert df["output"].isin([0, 1]).all()

# Display summary statistics
print("\nSummary statistics:")
print(df.describe())

print("\nCleaned shape:", df.shape)
# Save the cleaned dataset
df.to_csv("cleaned_heart.csv", index=False)

print("Cleaned dataset saved successfully.")
