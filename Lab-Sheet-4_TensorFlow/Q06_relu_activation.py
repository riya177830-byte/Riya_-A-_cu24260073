"""Q6: Implement an activation function (ReLU) using TensorFlow."""
try:
    import tensorflow as tf
except ImportError:
    raise SystemExit("TensorFlow is not installed. Run: pip install tensorflow")
import numpy as np
import matplotlib.pyplot as plt

values = tf.constant([-3.0, -1.0, 0.0, 2.0, 5.0])
print(tf.nn.relu(values).numpy())
