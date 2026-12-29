import numpy as np

#Basic Filtering
arr = np.array([12, 25, 8, 45, 60, 15, 80])

result = arr > 25

print(result)

# Multiple conditions AND
result2 = arr[(arr > 10) & (arr < 60)]

print(result2)

# Multiple conditions OR
result3 = arr[(arr < 15) | (arr > 60)]

print(result3)

# 2D row filtering
marks = np.array([[75, 80], [45, 50], [90, 95], [60, 65]])

print(marks[marks[:, 0] >= 70])

#mask 
nums = np.array([10, 20, 30, 40, 50])

res = nums >= 30

print(res)