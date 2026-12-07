"""Q4: Demonstrate automatic differentiation using GradientTape."""
try:
    import tensorflow as tf
except ImportError:
    raise SystemExit("TensorFlow is not installed. Run: pip install tensorflow")
import numpy as np
import matplotlib.pyplot as plt

x = tf.Variable(3.0)
with tf.GradientTape() as tape:
    y = x ** 2 + 2 * x + 1
print("Value:", y.numpy())
print("Gradient:", tape.gradient(y, x).numpy())
