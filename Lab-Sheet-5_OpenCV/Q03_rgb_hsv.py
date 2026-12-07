"""Q3: Display the RGB and HSV versions of the same image in separate windows."""
import cv2
import numpy as np

IMAGE_PATH = "sample.jpg"
def read_image():
    image = cv2.imread(IMAGE_PATH)
    if image is None:
        raise SystemExit("Image not found. Put sample.jpg in this folder or edit IMAGE_PATH.")
    return image

img = read_image()
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
cv2.imshow("RGB", cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)); cv2.imshow("HSV", hsv); cv2.waitKey(0); cv2.destroyAllWindows()
