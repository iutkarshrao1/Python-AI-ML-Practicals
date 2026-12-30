
import pandas as pd

# Create student data
data = {
    "Roll_No": [1, 2, 3, 4],
    "Name": ["Rahul", "Amit", "Priya", "Neha"],
    "Marks": [85, 90, 78, 88]
}

df = pd.DataFrame(data)

# Write data into CSV file
df.to_csv("students.csv", index=False)

print("CSV file created successfully!")

# Read CSV file
new_df = pd.read_csv("students.csv")

print("\nData Read From CSV File:")
print(new_df)
