"""Q16: Split a 3-D array of shape (2, 4, 4) into two equal parts along the first axis."""
import numpy as np
import sys

arr = np.arange(1, 33).reshape(2, 4, 4)
parts = np.split(arr, 2, axis=0)
print("First part:\n", parts[0])
print("Second part:\n", parts[1])
