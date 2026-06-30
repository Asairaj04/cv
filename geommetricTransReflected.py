import cv2

img = cv2.imread("reflect.jfif")
reflected = cv2.flip(img, 1)
cv2.imwrite("reflected.jpg", reflected)
