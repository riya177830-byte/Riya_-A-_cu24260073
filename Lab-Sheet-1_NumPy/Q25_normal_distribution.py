"""Q25: Generate 2000 values from a normal distribution with mean 0 and standard deviation 2; count values outside [-4, 4]."""
import numpy as np
import sys

values = np.random.normal(0, 2, 2000)
outside = values[(values < -4) | (values > 4)]
print("Count outside [-4, 4]:", outside.size)
