"""Q17: Split an array of 17 elements into 4 parts and print the size of each part."""
import numpy as np
import sys

arr = np.arange(1, 18)
parts = np.array_split(arr, 4)
for number, part in enumerate(parts, start=1):
    print(f"Part {number}:", part, "Size:", part.size)
