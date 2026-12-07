"""Q7: Create a 5x5 array and reverse the order of its rows using slicing."""
import numpy as np
import sys

arr = np.arange(1, 26).reshape(5, 5)
print("Original:\n", arr)
print("Rows reversed:\n", arr[::-1])
