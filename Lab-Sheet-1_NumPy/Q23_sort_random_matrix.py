"""Q23: Generate a random 3x3 matrix with values between 10 and 50, then sort each row in ascending order."""
import numpy as np
import sys

arr = np.random.randint(10, 51, (3, 3))
print("Original:\n", arr)
print("Sorted rows:\n", np.sort(arr, axis=1))
