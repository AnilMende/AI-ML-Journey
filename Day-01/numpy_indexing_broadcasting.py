import numpy as np

a = np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
])

print(a[1,2])

# first row
print(a[0, :])
# second column
print(a[:,1])

# 2D slicing
print(a[1:3, 1:3])

# Broadcasting
b = np.array([[10, 20, 30], [40, 50, 60]])

c = np.array([1,2,3])

print(b + c)





