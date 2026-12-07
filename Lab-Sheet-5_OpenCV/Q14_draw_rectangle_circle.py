"""Q14: Draw a rectangle, circle and line on a blank canvas using OpenCV."""
import cv2
import numpy as np

IMAGE_PATH = "sample.jpg"
def read_image():
    image = cv2.imread(IMAGE_PATH)
    if image is None:
        raise SystemExit("Image not found. Put sample.jpg in this folder or edit IMAGE_PATH.")
    return image

canvas = np.zeros((500, 500, 3), dtype=np.uint8)
cv2.rectangle(canvas, (50, 50), (220, 200), (0, 255, 0), 3)
cv2.circle(canvas, (350, 130), 70, (255, 0, 0), 3)
cv2.line(canvas, (50, 300), (430, 430), (0, 0, 255), 3)
cv2.imshow("Shapes", canvas); cv2.waitKey(0); cv2.destroyAllWindows()
