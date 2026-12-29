import numpy as np

# 1 D Array
numbers = np.array([5,10,15,20,25])

print(numbers.ndim)
print(numbers.shape)
print(numbers.size)

# 2 D Array
b = np.array([
    [1,2,3],
    [4,5,6]
])

print(b.ndim)
print(b.shape)
print(b.size)

# vectorized operations
nums = np.array([10,20,30,40,50])

updated_array = (nums + 10) * 2

print("Updated Array is ", updated_array)

print("First element:", nums[0])
print("Last element is:", nums[nums.size - 1])
print(nums[1:3])