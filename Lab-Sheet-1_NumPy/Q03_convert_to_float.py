"""Q3: Create a 1-D array of 10 elements and convert its data type from integer to float."""
import numpy as np
import sys

arr = np.arange(1, 11)
float_arr = arr.astype(float)
print("Original:", arr, arr.dtype)
print("Converted:", float_arr, float_arr.dtype)
