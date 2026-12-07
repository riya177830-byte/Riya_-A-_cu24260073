"""Q1: Write a Python script to load and display an image using OpenCV."""
import cv2
import numpy as np

IMAGE_PATH = "sample.jpg"
def read_image():
    image = cv2.imread(IMAGE_PATH)
    if image is None:
        raise SystemExit("Image not found. Put sample.jpg in this folder or edit IMAGE_PATH.")
    return image

img = cv2.imread(IMAGE_PATH)
if img is None: raise SystemExit("Place an image named sample.jpg in this folder.")
cv2.imshow("Image", img); cv2.waitKey(0); cv2.destroyAllWindows()
