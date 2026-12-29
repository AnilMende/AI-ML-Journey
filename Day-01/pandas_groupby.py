import pandas as pd

data = {
    "Employee": ["Anil", "Rahul", "Priya", "Sneha", "Kiran", "Mahesh", "Arjun", "Divya"],
    "Department": ["IT", "HR", "IT", "HR", "Finance", "IT", "Finance", "HR"],
    "Salary": [50000, 40000, 60000, 45000, 55000, 70000, 65000, 48000],
    "Experience": [2, 3, 4, 2, 5, 6, 4, 3]
}

df = pd.DataFrame(data)

print(df)

# 1. Calculate the average salary of each department.
dept_avg_salary = df.groupby("Department")["Salary"].mean()

print("Average salary of each dept: ", dept_avg_salary)
# 2. Calculate the total salary expenditure of each department.
dept_total_salary = df.groupby("Department")["Salary"].sum()

print(dept_total_salary)
# 3. Find the maximum salary in each department.
dept_max_salary = df.groupby("Department")["Salary"].max()

print(dept_max_salary)
# 4. Count the employees in each department using count().
employees_in_dept = df.groupby("Employee").count()

print(employees_in_dept)
# 5. Count the total rows in each department using size().
rows_in_dept = df.groupby("Department").size()

print(rows_in_dept)
# 6. Calculate the mean, minimum, maximum, and sum of salary for each department using one agg() operation.
agg_operations = df.groupby("Department")["Salary"].agg(
    ["mean", "min", "max", "sum"]
)

print(agg_operations)

# 7. Group by Department and Experience, then calculate average salary. Use reset_index() to produce a normal DataFrame.
dept_exp = df.groupby(["Department", "Experience"])["Salary"].mean().reset_index()

print(dept_exp)
# 8. Create a report using named aggregation with these columns:
#    - Total_Employees
#    - Average_Salary
#    - Maximum_Salary
#    - Average_Experience

total_report = df.groupby("Department").agg(
    Total_Employees = ("Employee", "size"),
    Average_Salary = ("Salary", "mean"),
    Minimum_Salary = ("Salary", "min"),
    Average_Experience = ("Experience", "mean")
).reset_index()

print(total_report)

