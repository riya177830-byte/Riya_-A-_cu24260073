"""Q11: Use callbacks like EarlyStopping and ModelCheckpoint during training."""
try:
    import tensorflow as tf
except ImportError:
    raise SystemExit("TensorFlow is not installed. Run: pip install tensorflow")
import numpy as np
import matplotlib.pyplot as plt

x = np.random.rand(200, 3).astype("float32")
y = (x.sum(axis=1) > 1.5).astype("float32")
model = tf.keras.Sequential([tf.keras.layers.Input((3,)), tf.keras.layers.Dense(8, activation="relu"), tf.keras.layers.Dense(1, activation="sigmoid")])
model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
callbacks = [tf.keras.callbacks.EarlyStopping(patience=3, restore_best_weights=True), tf.keras.callbacks.ModelCheckpoint("best_model.keras", save_best_only=True)]
model.fit(x, y, epochs=30, validation_split=0.2, callbacks=callbacks, verbose=0)
print("Training finished; best model saved.")
