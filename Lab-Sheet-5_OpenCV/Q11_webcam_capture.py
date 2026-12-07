"""Q11: Capture video from a webcam and display it live."""
import cv2
import numpy as np

IMAGE_PATH = "sample.jpg"
def read_image():
    image = cv2.imread(IMAGE_PATH)
    if image is None:
        raise SystemExit("Image not found. Put sample.jpg in this folder or edit IMAGE_PATH.")
    return image

cap = cv2.VideoCapture(0)
if not cap.isOpened(): raise SystemExit("Cannot open webcam")
while True:
    ok, frame = cap.read()
    if not ok: break
    cv2.imshow("Webcam - press q to quit", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"): break
cap.release(); cv2.destroyAllWindows()
