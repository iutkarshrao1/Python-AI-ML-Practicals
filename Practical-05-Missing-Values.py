
import pandas as pd
import numpy as np

data = {
    "Name": ["Rahul", "Amit", "Priya", "Neha"],
    "Age": [20, np.nan, 19, 22],
    "Marks": [85, 90, np.nan, 88]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# Check missing values
print("\nMissing Values:")
print(df.isnull())

# Count missing values
print("\nMissing Value Count:")
print(df.isnull().sum())

# Fill missing values
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())

print("\nDataset After Handling Missing Values:")
print(df)
