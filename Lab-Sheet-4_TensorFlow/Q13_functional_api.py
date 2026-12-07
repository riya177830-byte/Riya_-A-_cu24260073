"""Q13: Demonstrate training a model using the Functional API for multiple inputs/outputs."""
import tensorflow as tf
import numpy as np

input_a = tf.keras.Input(shape=(2,), name="input_a")
input_b = tf.keras.Input(shape=(2,), name="input_b")
combined = tf.keras.layers.Concatenate()([input_a, input_b])
hidden = tf.keras.layers.Dense(8, activation="relu")(combined)
output_sum = tf.keras.layers.Dense(1, name="sum_output")(hidden)
output_class = tf.keras.layers.Dense(1, activation="sigmoid", name="class_output")(hidden)
model = tf.keras.Model(inputs=[input_a, input_b], outputs=[output_sum, output_class])
model.compile(optimizer="adam", loss={"sum_output": "mse", "class_output": "binary_crossentropy"})
a = np.random.rand(100, 2).astype("float32")
b = np.random.rand(100, 2).astype("float32")
y_sum = (a.sum(axis=1) + b.sum(axis=1)).reshape(-1, 1)
y_class = (y_sum > 2).astype("float32")
model.fit({"input_a": a, "input_b": b}, {"sum_output": y_sum, "class_output": y_class}, epochs=3, verbose=0)
print("Functional API model trained with two inputs and two outputs.")
