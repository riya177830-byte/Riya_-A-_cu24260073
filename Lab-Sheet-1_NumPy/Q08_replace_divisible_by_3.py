"""Q8: Replace every element divisible by 3 with -1 using Boolean indexing."""
import numpy as np
import sys

arr = np.arange(1, 16)
arr[arr % 3 == 0] = -1
print(arr)
