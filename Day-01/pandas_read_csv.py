import pandas as pd

# df = pd.read_csv('student_performance.csv', usecols=["Student", "Python", "Maths"])

# df = pd.read_csv('student_performance.csv', index_col="Student")

df = pd.read_csv('students_without_header.csv', header=None, names=["Student", "Age", "Python", "Maths"])

print(df)
print("Shape:", df.shape)
print("Dimensions:", df.ndim)
print("Size:", df.size)
print("Columns:", df.columns)
print("Data types:\n", df.dtypes)
# print(df["Student"])