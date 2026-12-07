"""Q10: Write code to save and load a trained Keras model."""
try:
    import tensorflow as tf
except ImportError:
    raise SystemExit("TensorFlow is not installed. Run: pip install tensorflow")
import numpy as np
import matplotlib.pyplot as plt

x = np.array([[0.], [1.], [2.], [3.]], dtype="float32")
y = 2 * x + 1
model = tf.keras.Sequential([tf.keras.layers.Input((1,)), tf.keras.layers.Dense(1)])
model.compile(optimizer="adam", loss="mse")
model.fit(x, y, epochs=100, verbose=0)
model.save("linear_model.keras")
loaded = tf.keras.models.load_model("linear_model.keras")
print(loaded.predict(np.array([[4.]], dtype="float32"), verbose=0))
