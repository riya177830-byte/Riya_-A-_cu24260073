"""Q13: Demonstrate hyperparameter tuning using Keras Tuner or GridSearchCV with a wrapper."""
try:
    import tensorflow as tf
except ImportError:
    raise SystemExit("TensorFlow is not installed. Run: pip install tensorflow")
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import ParameterGrid

from sklearn.model_selection import ParameterGrid
x_train = np.random.rand(200, 2).astype("float32")
y_train = (x_train.sum(axis=1) > 1).astype("float32")
x_test, y_test = x_train[:40], y_train[:40]
for params in ParameterGrid({"units": [8, 16], "learning_rate": [0.001, 0.01]}):
    model = tf.keras.Sequential([tf.keras.layers.Input((2,)), tf.keras.layers.Dense(params["units"], activation="relu"), tf.keras.layers.Dense(1, activation="sigmoid")])
    model.compile(optimizer=tf.keras.optimizers.Adam(params["learning_rate"]), loss="binary_crossentropy", metrics=["accuracy"])
    model.fit(x_train, y_train, epochs=3, verbose=0)
    print(params, model.evaluate(x_test, y_test, verbose=0))
