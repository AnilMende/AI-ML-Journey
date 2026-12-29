import numpy as np

marks = np.array([45, 78, 32, 90, 65, 28, 85])

print("Sum:", np.sum(marks))
print("Mean:", np.mean(marks))
print("Median:", np.median(marks))
print("Minimum:", np.min(marks))
print("Maximum:", np.max(marks))
print("Standard deviation:", np.std(marks))
print("Variance:", np.var(marks))

student_marks = np.array([
    [80, 90, 70],
    [60, 75, 85],
    [90, 95, 88]
])

print("Average marks of students:", np.mean(student_marks, axis = 1))
print("Average marks of student in each subject:", np.mean(student_marks, axis = 0))
print("Total marks scored by each student:", np.sum(student_marks, axis = 1))
print("Total marks score in each subject:", np.sum(student_marks, axis = 0))