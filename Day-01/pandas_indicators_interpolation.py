import pandas as pd

# Dataset 1: Customer information
customer_data = {
    "Customer": ["Anil", "Rahul", "Priya", "Sneha", "Kiran"],
    "Age": [22, None, 24, None, 28],
    "Income": [50000, 60000, None, 55000, 70000]
}

df = pd.DataFrame(customer_data)

# Create a new column called Age_missing that contains True for missing Age values and False otherwise
df["Age_missing"] = df["Age"].isna()

# Create an Income_missing column to identify missing Income values
df["Income_missing"] = df["Income"].isna()

# Replace missing Age values with the median while preserving the Age_missing column
missing_median = df["Age"].median()

df["Age"] = df["Age"].fillna(missing_median)

print(df)


# Dataset 2: Temperature readings
temperature_data = {
    "Day": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
    "Temperature": [20, None, 30, None, 40]
}

df_temp = pd.DataFrame(temperature_data)

# Apply linear interpolation to the Temperature column
df_temp["Temperature"] = df_temp["Temperature"].interpolate()

print(df_temp)

# Create a Series [10, None, None, 40] and interpolate its missing values.
values = pd.Series([10, None, None, 40])

print(values.interpolate())

# Apply interpolation to [None, 20, None, 40, None] using limit_direction='both'

nums = pd.Series([None, 20, None, 40, None])

print(nums.interpolate(limit_direction="both"))

# Apply interpolation to [10, None, None, 40] with limit=1.

ans = pd.Series([10, None, None, 40])

print(ans.interpolate(limit=1))