"""Q18: Identify and remove outliers beyond 2 standard deviations from the mean."""
import numpy as np
import sys

arr = np.array([10, 11, 12, 12, 13, 14, 15, 100])
mean = arr.mean()
std = arr.std()
mask = np.abs(arr - mean) <= 2 * std
print("Original:", arr)
print("Outliers:", arr[~mask])
print("Without outliers:", arr[mask])
