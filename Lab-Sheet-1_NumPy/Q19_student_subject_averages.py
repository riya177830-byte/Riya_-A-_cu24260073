"""Q19: For marks of 5 students in 4 subjects, compute each student average and each subject average."""
import numpy as np
import sys

marks = np.array([[78, 82, 75, 90], [88, 79, 92, 85], [67, 73, 70, 76], [91, 89, 94, 90], [80, 84, 78, 82]])
print("Student averages:", marks.mean(axis=1))
print("Subject averages:", marks.mean(axis=0))
