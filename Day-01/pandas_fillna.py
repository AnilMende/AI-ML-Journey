import pandas as pd

data = {
    "Student": ["Anil", "Rahul", "Priya", "Sneha", "Kiran", "Mahesh"],
    "Age": [22, 21, None, 21, 23, 24],
    "Python": [90, None, 95, 82, 88, None],
    "Maths": [85, 80, 92, None, 89, 98],
    "English": [88, 70, 91, 85, None, 78]
}

df = pd.DataFrame(data)

# print(df)

# Replace every missing value in the DataFrame with 0
df_filled = df.fillna(0)
print(df_filled)

df_filled1 = df.fillna({
    "Age" : 22,
    "Python" : 75
})

print(df_filled1)

# Calculate the mean of the Python column
python_mean = df["Python"].mean()

df_filled2 = df["Python"].fillna(python_mean)

print(df_filled2)

maths_median = df["Maths"].median()

df_maths = df["Maths"].fillna(maths_median)

print(df_maths)

student_mode = df["Student"].mode()[0]

print(student_mode)
