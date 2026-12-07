"""Q2: Create a simple linear regression model using TensorFlow."""
import tensorflow as tf
import numpy as np
x = np.array([1, 2, 3, 4, 5], dtype="float32")
y = np.array([3, 5, 7, 9, 11], dtype="float32")
model = tf.keras.Sequential([tf.keras.layers.Input(shape=(1,)), tf.keras.layers.Dense(1)])
model.compile(optimizer=tf.keras.optimizers.SGD(learning_rate=0.01), loss="mse")
model.fit(x, y, epochs=300, verbose=0)
print("Prediction for x=6:", model.predict(np.array([6.0]), verbose=0))
