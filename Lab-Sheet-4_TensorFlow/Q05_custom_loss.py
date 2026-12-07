"""Q5: Build a custom loss function and use it in model compilation."""
import tensorflow as tf
import numpy as np

def mean_absolute_percentage_error(y_true, y_pred):
    epsilon = tf.keras.backend.epsilon()
    return tf.reduce_mean(tf.abs((y_true - y_pred) / tf.maximum(tf.abs(y_true), epsilon))) * 100

x = np.array([[1.], [2.], [3.], [4.]], dtype="float32")
y = np.array([[2.], [4.], [6.], [8.]], dtype="float32")
model = tf.keras.Sequential([tf.keras.layers.Input((1,)), tf.keras.layers.Dense(1)])
model.compile(optimizer="adam", loss=mean_absolute_percentage_error)
model.fit(x, y, epochs=10, verbose=0)
print("Custom-loss training completed.")
