"""Q20: Compute correlation coefficient between two 1-D arrays using np.corrcoef()."""
import numpy as np
import sys

x = np.array([10, 20, 30, 40, 50])
y = np.array([15, 25, 35, 45, 55])
print(np.corrcoef(x, y))
