"""Q15: Reshape a 1-D array of 16 elements into 4x4, then convert it to column-major equivalent using np.transpose()."""
import numpy as np
import sys

arr = np.arange(1, 17).reshape(4, 4)
print("Original matrix:\n", arr)
print("Transposed matrix:\n", np.transpose(arr))
