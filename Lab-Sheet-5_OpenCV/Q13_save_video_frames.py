"""Q13: Capture and save 100 frames from a live webcam feed as image files."""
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
count = 0
while count < 100:
    ok, frame = cap.read()
    if not ok: break
    cv2.imwrite(f"frame_{count+1:03d}.jpg", frame)
    count += 1
    cv2.imshow("Saving frames - press q to stop", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"): break
cap.release(); cv2.destroyAllWindows()
print("Frames saved:", count)
