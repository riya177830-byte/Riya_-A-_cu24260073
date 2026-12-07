"""Q12: Train a network with dropout layers and explain its effect on overfitting."""
import tensorflow as tf
import numpy as np
x = np.random.rand(500, 10).astype("float32")
y = (x.sum(axis=1) > 5).astype("float32")
model = tf.keras.Sequential([
    tf.keras.layers.Input((10,)),
    tf.keras.layers.Dense(64, activation="relu"),
    tf.keras.layers.Dropout(0.5),
    tf.keras.layers.Dense(32, activation="relu"),
    tf.keras.layers.Dropout(0.3),
    tf.keras.layers.Dense(1, activation="sigmoid")
])
model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
history = model.fit(x, y, epochs=10, validation_split=0.2, verbose=0)
print("Training accuracy:", history.history["accuracy"][-1])
print("Validation accuracy:", history.history["val_accuracy"][-1])
print("Dropout randomly disables units during training, helping reduce overfitting.")
