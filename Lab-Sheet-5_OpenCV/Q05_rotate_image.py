"""Q5: Rotate an image by a given angle (e.g. 45 degrees)."""
import cv2
import numpy as np

IMAGE_PATH = "sample.jpg"
def read_image():
    image = cv2.imread(IMAGE_PATH)
    if image is None:
        raise SystemExit("Image not found. Put sample.jpg in this folder or edit IMAGE_PATH.")
    return image

img = read_image()
h, w = img.shape[:2]
matrix = cv2.getRotationMatrix2D((w / 2, h / 2), 45, 1.0)
rotated = cv2.warpAffine(img, matrix, (w, h))
cv2.imshow("Rotated", rotated); cv2.waitKey(0); cv2.destroyAllWindows()
