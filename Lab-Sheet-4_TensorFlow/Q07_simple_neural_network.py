"""Q7: Create and train a simple neural network to approximate the sine function."""
try:
    import tensorflow as tf
except ImportError:
    raise SystemExit("TensorFlow is not installed. Run: pip install tensorflow")
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-np.pi, np.pi, 500).astype("float32")
y = np.sin(x).astype("float32")
model = tf.keras.Sequential([tf.keras.layers.Input((1,)), tf.keras.layers.Dense(32, activation="tanh"), tf.keras.layers.Dense(32, activation="tanh"), tf.keras.layers.Dense(1)])
model.compile(optimizer="adam", loss="mse")
model.fit(x, y, epochs=30, verbose=0)
print("Prediction for 0.5:", model.predict(np.array([[0.5]], dtype="float32"), verbose=0))
