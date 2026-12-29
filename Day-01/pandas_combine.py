import pandas as pd

employees = pd.DataFrame({
    "Employee_ID": [101, 102, 103, 104, 105],
    "Employee": ["Anil", "Rahul", "Priya", "Sneha", "Kiran"],
    "Department": ["IT", "HR", "Finance", "IT", "Finance"]
})

salaries = pd.DataFrame({
    "Employee_ID": [101, 102, 103, 106],
    "Salary": [50000, 40000, 60000, 45000]
})

projects = pd.DataFrame({
    "Employee_ID": [101, 101, 102, 103, 103],
    "Project": ["AI", "Backend", "Frontend", "ML", "Data Analytics"]
})

branch_hyd = pd.DataFrame({
    "Employee": ["Anil", "Rahul"],
    "Department": ["IT", "HR"]
})

branch_blr = pd.DataFrame({
    "Employee": ["Priya", "Sneha"],
    "Department": ["Finance", "IT"]
})

# Exercise 1 — Vertical concatenation
all_branches = pd.concat([branch_hyd, branch_blr], ignore_index=True)

print(all_branches)

# Exercise 2 — Horizontal concatenation
df_names = pd.DataFrame({
    "Employee" : ["Anil", "Rahul", "Priya"]
})

df_salary = pd.DataFrame({
    "Salary" : [50000, 40000, 60000]
})

result = pd.concat([df_names, df_salary], axis=1)

print(result)

# Exercise 3 — Inner join
result1 = pd.merge(employees, salaries, on="Employee_ID", how="inner")

print(result1)

# Exercise 4 — Left join
result2 = pd.merge(employees, salaries, on="Employee_ID", how="left")

print(result2)

# Exercise 5 — Right join
result3 = pd.merge(employees, salaries, on="Employee_ID", how="right")

print(result3)

# Exercise 6 — Outer join
result4 = pd.merge(employees, salaries, on="Employee_ID", how="outer", indicator=True)

print(result4)

# Exercise 7 — One-to-many relationship
relation = pd.merge(employees, projects, on="Employee_ID", validate="one_to_many")

print(relation)

# Exercise 8 — Different column names

df1 = pd.DataFrame({
    "Emp_ID": [101, 102, 103],
    "Employee": ["Anil", "Rahul", "Priya"]
})

df2 = pd.DataFrame({
    "Employee_ID": [101, 102, 103],
    "Salary": [50000, 40000, 60000]
})

result5 = pd.merge(df1, df2, left_on="Emp_ID", right_on="Employee_ID")

print(result5)

# Exercise 9 — DataFrame join
result6 = df1.join(df2)

print(result6)

# Exercise 10 — Practical challenge
branches = pd.concat([branch_hyd, branch_blr], ignore_index=True)

print(branches)

branches["Employee_ID"] = branches["Employee"].map(
    employees.set_index("Employee")["Employee_ID"]
)

final_report = pd.merge(
    branches,
    salaries,
    on="Employee_ID",
    how="left"
)

print(final_report)