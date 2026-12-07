"""Q9: Visualize model architecture using model.summary() and plot_model()."""
try:
    import tensorflow as tf
except ImportError:
    raise SystemExit("TensorFlow is not installed. Run: pip install tensorflow")
import numpy as np
import matplotlib.pyplot as plt

model = tf.keras.Sequential([tf.keras.layers.Input((4,)), tf.keras.layers.Dense(8, activation="relu"), tf.keras.layers.Dense(1, activation="sigmoid")])
model.summary()
tf.keras.utils.plot_model(model, to_file="model_architecture.png", show_shapes=True)
print("Saved model_architecture.png")
