"""Q13: Create two 2x3 arrays and stack them to form a 3-D array of shape (2, 2, 3) using np.stack()."""
import numpy as np
import sys

a = np.arange(1, 7).reshape(2, 3)
b = np.arange(7, 13).reshape(2, 3)
stacked = np.stack((a, b))
print(stacked)
print("Shape:", stacked.shape)
