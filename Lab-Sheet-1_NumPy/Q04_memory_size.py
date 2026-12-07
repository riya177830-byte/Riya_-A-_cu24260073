"""Q4: Compare memory size of a Python list and NumPy array containing the same values using sys.getsizeof()."""
import numpy as np
import sys

values = list(range(10))
arr = np.array(values)
print("Python list size:", sys.getsizeof(values))
print("NumPy array size:", sys.getsizeof(arr))
