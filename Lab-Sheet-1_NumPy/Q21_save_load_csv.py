"""Q21: Generate a 5x5 random integer array, save as CSV, reload it and confirm it matches."""
import numpy as np
import sys

arr = np.random.randint(1, 100, (5, 5))
np.savetxt("random_array.csv", arr, delimiter=",", fmt="%d")
loaded = np.loadtxt("random_array.csv", delimiter=",", dtype=int)
print("Original:\n", arr)
print("Loaded:\n", loaded)
print("Arrays match:", np.array_equal(arr, loaded))
