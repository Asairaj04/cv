import cv2
import numpy as np

img = cv2.imread("imageMatt2.jpg")
M = np.float32([[1, 0, 100], [0, 1, 50]])
translated = cv2.warpAffine(img, M, (img.shape[1], img.shape[0]))
cv2.imwrite("translated.jpg", translated)
