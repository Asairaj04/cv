import cv2
img = cv2.imread("rotate.jfif")
rotated = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
cv2.imwrite("rotated.jpg", rotated)
