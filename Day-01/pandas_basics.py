import pandas as pd

data = {
    "Student": ["Anil", "Rahul", "Priya", "Sneha", "Kiran"],
    "Age": [22, 21, 22, 20, 23],
    "Python": [90, 75, 95, 82, 88],
    "Maths": [85, 80, 92, 78, 89],
    "English": [88, 70, 91, 85, 80]
}

df = pd.DataFrame(data)

print(df)
print(df.shape)
print(df.ndim)
print(df.size)

python_marks = df["Python"]
print(python_marks)