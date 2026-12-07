"""Q24: Simulate flipping a biased coin (70% heads) 200 times using Binomial distribution and calculate observed proportion."""
import numpy as np
import sys

flips = np.random.binomial(1, 0.7, 200)
heads = np.sum(flips)
print("Heads:", heads)
print("Observed proportion:", heads / len(flips))
