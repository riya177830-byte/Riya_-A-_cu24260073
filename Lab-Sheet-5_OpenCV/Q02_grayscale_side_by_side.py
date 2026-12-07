"""Q2: Convert a color image to grayscale and display both side-by-side."""
import cv2
IMAGE_PATH = "sample.jpg"
img = cv2.imread(IMAGE_PATH)
if img is None:
    raise SystemExit("Place an image named sample.jpg in this folder.")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
gray_bgr = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
comparison = cv2.hconcat([img, gray_bgr])
cv2.imshow("Original (left) | Grayscale (right)", comparison)
cv2.waitKey(0)
cv2.destroyAllWindows()
