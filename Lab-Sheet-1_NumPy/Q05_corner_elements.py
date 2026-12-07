"""Q5: Create a 6x6 sequential array and extract its four corner elements using indexing."""
import numpy as np
import sys

arr = np.arange(1, 37).reshape(6, 6)
corners = arr[[0, 0, -1, -1], [0, -1, 0, -1]]
print(arr)
print("Four corners:", corners)
