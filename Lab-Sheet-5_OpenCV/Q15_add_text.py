"""Q15: Add text to an image using different font styles and sizes."""
import cv2
import numpy as np

IMAGE_PATH = "sample.jpg"
def read_image():
    image = cv2.imread(IMAGE_PATH)
    if image is None:
        raise SystemExit("Image not found. Put sample.jpg in this folder or edit IMAGE_PATH.")
    return image

img = read_image()
cv2.putText(img, "OpenCV Python", (30, 60), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 0), 2)
cv2.putText(img, "Different size", (30, 110), cv2.FONT_HERSHEY_COMPLEX, 0.7, (255, 0, 0), 2)
cv2.imshow("Text on image", img); cv2.waitKey(0); cv2.destroyAllWindows()
