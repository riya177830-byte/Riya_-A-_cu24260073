"""Q8: Build a feedforward neural network for binary classification using Keras Sequential API."""
try:
    import tensorflow as tf
except ImportError:
    raise SystemExit("TensorFlow is not installed. Run: pip install tensorflow")
import numpy as np
import matplotlib.pyplot as plt

x = np.random.rand(500, 4).astype("float32")
y = (x[:, 0] + x[:, 1] > 1).astype("float32")
model = tf.keras.Sequential([tf.keras.layers.Input((4,)), tf.keras.layers.Dense(16, activation="relu"), tf.keras.layers.Dense(1, activation="sigmoid")])
model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
model.fit(x, y, epochs=5, validation_split=0.2, verbose=0)
print(model.evaluate(x, y, verbose=0))
