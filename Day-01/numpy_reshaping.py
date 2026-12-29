import numpy as np

marks = np.array([
    [80, 90, 70],
    [60, 75, 85],
    [90, 95, 88]
])

# Exercise 1
reshaped = marks.reshape(1, 9)

print("Exercise 1:")
print(reshaped)
print(reshaped.shape)

# Exercise 2
result = marks.reshape(3, -1)
print("Exercise 2:")
print(result)
print(result.shape)

# Exercise 3 — Flatten vs ravel
flatten_arr = marks.flatten()
flatten_arr[0] = 100
print("Exercise 3:")
print(marks)
print(flatten_arr)

ravel_arr = marks.ravel()
ravel_arr[0] = 100
print("Exercise 4:")
print(marks)
print(ravel_arr)

# Exercise 4 — Transpose
# transposed = marks.transpose()
transposed = marks.T

print("Exercise 5:")
print(transposed)

# Combining reshape and axis
arr = np.array([10, 20, 30, 40, 50, 60])

reshaped = arr.reshape(2, 3)

column_sum = np.sum(reshaped, axis = 0)
print("ColumnSum:", column_sum)

row_sum = np.sum(reshaped, axis = 1)
print("RowSum:", row_sum)

# Mean of each row
row_mean = np.mean(reshaped, axis = 1)
print("row mean:", row_mean)

# Maximum value of each column
column_max = np.max(reshaped, axis = 0)
print("column max:", column_max)