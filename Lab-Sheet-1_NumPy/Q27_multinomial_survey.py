"""Q27: Simulate a survey where respondents choose one of 3 products with probabilities [0.5, 0.3, 0.2]; print count for each."""
import numpy as np
import sys

counts = np.random.multinomial(200, [0.5, 0.3, 0.2])
for product, count in zip(["Product A", "Product B", "Product C"], counts):
    print(product, count)
