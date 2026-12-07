"""Q10: Identify and classify basic geometric shapes in an image."""
import cv2
import numpy as np

IMAGE_PATH = "sample.jpg"
def read_image():
    image = cv2.imread(IMAGE_PATH)
    if image is None:
        raise SystemExit("Image not found. Put sample.jpg in this folder or edit IMAGE_PATH.")
    return image

img = read_image()
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
_, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
for contour in contours:
    approx = cv2.approxPolyDP(contour, 0.04 * cv2.arcLength(contour, True), True)
    if len(approx) == 3: shape = "Triangle"
    elif len(approx) == 4: shape = "Rectangle/Quadrilateral"
    elif len(approx) > 6: shape = "Circle-like"
    else: shape = "Other"
    x, y, w, h = cv2.boundingRect(approx)
    cv2.putText(img, shape, (x, y-5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,255,0), 1)
    cv2.drawContours(img, [approx], -1, (255,0,0), 2)
cv2.imshow("Shapes", img); cv2.waitKey(0); cv2.destroyAllWindows()
