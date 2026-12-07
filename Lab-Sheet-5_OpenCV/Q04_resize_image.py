"""Q4: Resize an image to 200x200 pixels using OpenCV."""
import cv2
import numpy as np

IMAGE_PATH = "sample.jpg"
def read_image():
    image = cv2.imread(IMAGE_PATH)
    if image is None:
        raise SystemExit("Image not found. Put sample.jpg in this folder or edit IMAGE_PATH.")
    return image

img = read_image()
resized = cv2.resize(img, (200, 200))
cv2.imshow("Resized 200x200", resized); cv2.waitKey(0); cv2.destroyAllWindows()
