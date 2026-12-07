"""Q6: Implement image flipping horizontally, vertically and both."""
import cv2
import numpy as np

IMAGE_PATH = "sample.jpg"
def read_image():
    image = cv2.imread(IMAGE_PATH)
    if image is None:
        raise SystemExit("Image not found. Put sample.jpg in this folder or edit IMAGE_PATH.")
    return image

img = read_image()
cv2.imshow("Horizontal", cv2.flip(img, 1)); cv2.imshow("Vertical", cv2.flip(img, 0)); cv2.imshow("Both", cv2.flip(img, -1))
cv2.waitKey(0); cv2.destroyAllWindows()
