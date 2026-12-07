"""Q7: Crop a specific region from an image and display it."""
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
crop = img[h//4:3*h//4, w//4:3*w//4]
cv2.imshow("Cropped region", crop); cv2.waitKey(0); cv2.destroyAllWindows()
