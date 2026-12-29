import pandas as pd

customer_data = {
    "Customer_ID": [101, 102, 103, 102, 104, 101],
    "Name": ["Anil", "Rahul", "Priya", "Rahul", "Sneha", "Anil"],
    "City": ["Hyderabad", "Mumbai", "Delhi", "Mumbai", "Pune", "Hyderabad"]
}

df_customers = pd.DataFrame(customer_data)

print(df_customers)

# Display a Boolean Series identifying completely duplicated rows.
print(df_customers.duplicated())

# Identify duplicate Customer IDs.
df_duplicate_customerID = df_customers.duplicated(subset=["Customer_ID"], keep=False)
print(df_customers[df_duplicate_customerID])

# Identify all occurrences of duplicated Customer IDs using keep=False
duplicated_customerIds = df_customers.drop_duplicates(subset=["Customer_ID"], keep=False)

print(duplicated_customerIds)

# Remove completely duplicated rows
df_customers_cleaned = df_customers.drop_duplicates()

print(df_customers_cleaned)

# Remove duplicate Customer IDs while keeping the first occurrence.
df_customers_first_occurrence = df_customers.drop_duplicates(subset=["Customer_ID"])

print(df_customers_first_occurrence)

# Remove duplicate Customer IDs while keeping the last occurrence.
df_customers_last_occurrence = df_customers.drop_duplicates(subset=["Customer_ID"], keep="last")

print(df_customers_last_occurrence)

df_customers_keep_false = df_customers.drop_duplicates(subset=["Customer_ID"], keep=False)

print(df_customers_keep_false)