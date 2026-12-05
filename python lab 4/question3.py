
import pandas as pd

# Read the number of records
n = int(input("Enter the number of records: "))

# Read category-value records
data = []

for i in range(n):
    category, value = input("Enter category and value separated by space: ").split()
    data.append([category, value])

# Create a Pandas DataFrame
df = pd.DataFrame(data, columns=["Category", "Value"])

# Convert Value column into numeric data
df["Value"] = pd.to_numeric(df["Value"], errors="coerce")

# Count missing values
missing_count = df["Value"].isna().sum()

# Fill missing values with category-wise mean
df["Value"] = df.groupby("Category")["Value"].transform(
    lambda x: x.fillna(x.mean())
)

# Display the number of missing values filled
print("Missing values filled:", missing_count)

# Calculate average for each category
averages = df.groupby("Category")["Value"].mean().sort_index()

print("\nCategory Averages:")
for category, avg in averages.items():
    print(f"{category}: {avg:.2f}")

# Save cleaned records to CSV
df.to_csv("cleaned_data.csv", index=False)

print("\nCleaned data saved to cleaned_data.csv")
