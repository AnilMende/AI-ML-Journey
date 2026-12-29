import pandas as pd

df = pd.read_csv("student_performance.csv")

print(df)

# Retrieve the complete record of Rahul using loc[].
print(df.loc[1])
# Retrieve the first four rows using loc[].
print(df.loc[0:3])
# Retrieve only Student and Maths columns using loc[]
print(df.loc[:, ["Student", "Maths"]])
# Retrieve the names and English marks of the first three students using loc[]
print(df.loc[0:2, ["Student", "English"]])

# Retrieve the complete record of Kiran using iloc[]
print(df.iloc[4])
# Retrieve rows at positions 1, 2, and 3 using iloc[].
print(df.iloc[1:4])
# Retrieve only Python and Maths columns using iloc[].
print(df.iloc[:, [2,3]])
# Retrieve Mahesh's Maths marks using iloc[]
print(df.iloc[5,3])