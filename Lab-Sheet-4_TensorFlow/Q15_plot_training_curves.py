"""Q14: Plot and analyze training and validation loss and accuracy curves."""
try:
    import tensorflow as tf
except ImportError:
    raise SystemExit("TensorFlow is not installed. Run: pip install tensorflow")
import numpy as np
import matplotlib.pyplot as plt

x = np.random.rand(300, 3).astype("float32")
y = (x.sum(axis=1) > 1.5).astype("float32")
model = tf.keras.Sequential([tf.keras.layers.Input((3,)), tf.keras.layers.Dense(12, activation="relu"), tf.keras.layers.Dense(1, activation="sigmoid")])
model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
h = model.fit(x, y, epochs=10, validation_split=0.2, verbose=0)
plt.plot(h.history["loss"], label="Training loss"); plt.plot(h.history["val_loss"], label="Validation loss"); plt.legend(); plt.savefig("loss_curves.png"); plt.close()
plt.plot(h.history["accuracy"], label="Training accuracy"); plt.plot(h.history["val_accuracy"], label="Validation accuracy"); plt.legend(); plt.savefig("accuracy_curves.png"); plt.close()
print("Saved loss_curves.png and accuracy_curves.png")
