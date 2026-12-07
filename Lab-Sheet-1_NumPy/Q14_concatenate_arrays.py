"""Q14: Combine three 1-D arrays of unequal lengths into a single array using np.concatenate()."""
import numpy as np
import sys

a = np.array([1, 2, 3])
b = np.array([4, 5])
c = np.array([6, 7, 8, 9])
combined = np.concatenate((a, b, c))
print(combined)
