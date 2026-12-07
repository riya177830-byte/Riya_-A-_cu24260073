"""Q9: Detect eyes or full body using pre-trained Haar cascade models."""
import cv2
import numpy as np

IMAGE_PATH = "sample.jpg"
def read_image():
    image = cv2.imread(IMAGE_PATH)
    if image is None:
        raise SystemExit("Image not found. Put sample.jpg in this folder or edit IMAGE_PATH.")
    return image

img = read_image()
cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye.xml")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
objects = cascade.detectMultiScale(gray, 1.1, 4)
for (x, y, w, h) in objects: cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 2)
print("Objects detected:", len(objects))
cv2.imshow("Eye detection", img); cv2.waitKey(0); cv2.destroyAllWindows()
