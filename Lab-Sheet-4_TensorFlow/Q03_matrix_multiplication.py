"""Q3: Use TensorFlow to perform element-wise and matrix multiplication."""
try:
    import tensorflow as tf
except ImportError:
    raise SystemExit("TensorFlow is not installed. Run: pip install tensorflow")
import numpy as np
import matplotlib.pyplot as plt

a = tf.constant([[1., 2.], [3., 4.]])
b = tf.constant([[5., 6.], [7., 8.]])
print("Element-wise:\n", tf.multiply(a, b))
print("Matrix product:\n", tf.matmul(a, b))
