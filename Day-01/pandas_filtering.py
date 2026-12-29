import pandas as pd

df = pd.read_csv("student_performance.csv")

print(df)
# Retrieve all students who scored more than 85 in Python.
print(df[df["Python"] > 85])

# Retrieve students whose age is less than or equal to 22.
print(df[df["Age"] <= 22])

# Retrieve students who scored exactly 80 in Maths.
print(df[df["Maths"] == 80])

# Retrieve students who scored above 80 in both Python and English.
result = df[
    (df["Python"] > 80) &
    (df["English"] > 80)
]

print(result)

# Retrieve students who scored above 90 in either Python or Maths.
result2 = df[
    (df["Python"] > 90) | 
    (df["Maths"] > 90)
]

print(result2)

# Retrieve all students except those aged 22.
print(df[df["Age"] != 22])

# Retrieve students whose Python marks are between 80 and 90, inclusive.
result3 = df[df["Python"].between(80, 90)]
print(result3)

# Retrieve records of Anil, Sneha, and Kiran using isin().
result4 = df[df["Student"].isin(["Anil","Sneha", "Kiran"])]
print(result4)

# Retrieve only Student and Maths columns for students who scored at least 85 in Maths.
result5 = df.loc[df["Maths"] > 85, ["Student", "Maths"]]
print(result5)