"""Q22: Save three arrays of different shapes in one .npz file, then load and print their names."""
import numpy as np
import sys

a = np.arange(5)
b = np.arange(6).reshape(2, 3)
c = np.arange(8).reshape(2, 2, 2)
np.savez("three_arrays.npz", first=a, second=b, third=c)
with np.load("three_arrays.npz") as data:
    for name in data.files:
        print(name, data[name])
