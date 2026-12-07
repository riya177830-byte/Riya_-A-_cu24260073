"""Q26: Generate a Poisson-distributed minute-by-minute visitor count (lambda=5) over 60 minutes; find busiest minute."""
import numpy as np
import sys

visitors = np.random.poisson(lam=5, size=60)
print("Visitor counts:", visitors)
print("Busiest minute (1-based):", np.argmax(visitors) + 1)
print("Highest count:", visitors.max())
