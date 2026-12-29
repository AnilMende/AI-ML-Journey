import pandas as pd

df = pd.read_csv('student_performance.csv')

print(df)

# first five rows
print(df.head(2))

data = {
    "Student": ["Anil", "Rahul", "Priya", "Sneha"],
    "Age": [22, 21, 22, 20],
    "Python": [90, 75, None, 82]
}

df_missing = pd.DataFrame(data)

print(df_missing)

# checking for missing values
print(df_missing.isnull())