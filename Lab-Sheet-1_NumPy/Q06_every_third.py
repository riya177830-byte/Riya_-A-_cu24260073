"""Q6: Extract every third element of a 1-D array of 12 elements starting from index 1."""
import numpy as np
import sys

arr = np.arange(1, 13)
print("Original:", arr)
print("Selected:", arr[1::3])
