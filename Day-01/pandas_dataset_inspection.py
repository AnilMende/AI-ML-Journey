import pandas as pd

df = pd.read_csv("student_performance.csv")

print(df)

# first 3 records
print(df.head(3))

#Last 2 records
print(df.tail(2))

# Ex 2
print(df.info())

# Exercise 3 — Statistical analysis
print(df.describe())

# Exercise 4 — Missing values
data = {
    "Student": ["Anil", "Rahul", "Priya", "Sneha"],
    "Python": [90, None, 95, None],
    "Maths": [85, 80, None, 78]
}

df_missing = pd.DataFrame(data)

print(df_missing)

# count of missing values in each column
print(df_missing.isnull().sum())

# Total missing values in the entire data frame
print(df_missing.isnull().sum().sum())

# Ex - 5 : value counts:
print((df["Age"].value_counts()))

print(df["Age"].value_counts().idxmax())


