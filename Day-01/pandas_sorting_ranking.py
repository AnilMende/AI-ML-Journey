import pandas as pd

data = pd.read_csv("student_performance.csv")

df = pd.DataFrame(data)
# 1. Sort students by Python marks in ascending order.
result = df.sort_values(by="Python")

# 2. Sort students by Maths marks in descending order.
marks_descending = df.sort_values(by="Maths", ascending=False)

# Sort students by Age ascending and English marks descending.
result2 = df.sort_values(by=["Age", "English"], ascending=[True, False])

# Sort students by Python marks descending and reset the index.
result3 = df.sort_values(by="Python", ascending=False).reset_index(drop=True)

# Create a new column Python_Rank where the highest marks receive rank 1.
df["Python_Rank"] = df["Python"].rank(ascending=False)

print(df[["Student", "Python", "Python_Rank"]])

# print(result)
# print(marks_descending)
# print(result2)
print(result3)

# Create a Series [95, 85, 85, 75] and calculate ranks using min, max, dense, and first methods.
res = pd.Series([95, 85, 85, 75])

print(res.rank(method="average"))
print(res.rank(method="min"))
print(res.rank(method="max"))
print(res.rank(method="dense"))
print(res.rank(method="first"))