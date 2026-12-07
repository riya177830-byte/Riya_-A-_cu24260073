"""Q1: Create an array of multiples of 7 between 7 and 100 and print its length."""
import numpy as np
import sys

arr = np.arange(7, 101, 7)
print("Multiples of 7:", arr)
print("Length:", len(arr))
