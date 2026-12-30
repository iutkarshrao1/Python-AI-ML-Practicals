import pandas as pd

# Create a DataFrame
data = {
    "Name": ["Rahul", "Amit", "Priya", "Neha"],
    "Age": [20, 21, 19, 22],
    "Marks": [85, 90, 78, 88]
}

df = pd.DataFrame(data)

# Display complete data
print("Original Data:")
print(df)

# Display first two records
print("\nFirst Two Records:")
print(df.head(2))

# Display last two records
print("\nLast Two Records:")
print(df.tail(2))

# Display column names
print("\nColumn Names:")
print(df.columns)

# Display statistical information
print("\nStatistical Information:")
print(df.describe())

# Filter students with marks above 80
print("\nStudents Scoring Above 80:")
print(df[df["Marks"] > 80])

# Sort data by marks
print("\nSorted Data:")
print(df.sort_values(by="Marks"))
