"""Q11: Find maximum value and its index in a randomly generated array using np.argmax()."""
import numpy as np
import sys

arr = np.random.randint(1, 100, 10)
print("Array:", arr)
print("Maximum:", arr.max())
print("Index:", np.argmax(arr))
