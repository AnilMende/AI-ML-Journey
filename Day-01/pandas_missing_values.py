import pandas as pd

data = {
    "Student": ["Anil", "Rahul", "Priya", "Sneha", "Kiran", "Mahesh"],
    "Age": [22, 21, None, 21, 23, 24],
    "Python": [90, None, 95, 82, 88, None],
    "Maths": [85, 80, 92, None, 89, 98],
    "English": [88, 70, 91, 85, None, 78]
}

df = pd.DataFrame(data)

print(df)

# Display a Boolean DataFrame showing all missing values.
print(df.isna())
# Count the number of missing values in each column.
print(df.isna().sum())
# Find the total number of missing values in the entire DataFrame
print(df.isna().sum().sum())
# Count how many missing values exist in each row.
print(df.isna().sum(axis=1))
# Calculate the percentage of missing values in each column
missing_percentage = (df.isna().sum() / len(df)) * 100

print(missing_percentage)

# remove missing values
# df_cleaned = df.dropna()

# print(df_cleaned)

# Remove all rows containing at least one missing value.
print(df.dropna(how="any"))

# Remove all columns containing at least one missing value.
print(df.dropna(axis = 1))

# Remove rows only when every value in that row is missing.
print(df.dropna(how="all"))

# Remove rows where the Python score is missing, regardless of other columns
print(df.dropna(subset=["Python"]))

# Remove rows where both Python and Maths scores are missing
print(df.dropna(subset=["Python", "Maths"], how="all"))

# Keep only rows containing at least three non-missing values
print(df.dropna(thresh=3))

# Remove columns only when every value in that column is missing
print(df.dropna(axis=1, how="all"))

