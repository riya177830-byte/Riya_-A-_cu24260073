"""Q9: Normalize an array so all values are between 0 and 1 using vectorized operations."""
import numpy as np
import sys

arr = np.array([10, 20, 30, 40, 50], dtype=float)
normalized = (arr - arr.min()) / (arr.max() - arr.min())
print("Normalized:", normalized)
