"""Q10: Compute transpose of a 3x3 matrix and verify transpose of transpose returns original."""
import numpy as np
import sys

matrix = np.arange(1, 10).reshape(3, 3)
transposed = matrix.T
print("Matrix:\n", matrix)
print("Transpose:\n", transposed)
print("Transpose twice equals original:", np.array_equal(transposed.T, matrix))
