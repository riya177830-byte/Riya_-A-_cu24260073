"""Q1: Install TensorFlow and verify the installed version."""
try:
    import tensorflow as tf
except ImportError:
    raise SystemExit("TensorFlow is not installed. Run: pip install tensorflow")
import numpy as np
import matplotlib.pyplot as plt

print("TensorFlow version:", tf.__version__)
