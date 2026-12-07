"""Q12: Compute element-wise remainder (modulus) of two integer arrays."""
import numpy as np
import sys

a = np.array([10, 17, 23, 31])
b = np.array([3, 5, 4, 6])
print("Remainder:", np.mod(a, b))
