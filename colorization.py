import cv2

img = cv2.imread("colorization.jpg", 0)
color = cv2.applyColorMap(img, cv2.COLORMAP_JET)

cv2.imshow("Original", img)
cv2.imshow("Colorized", color)

cv2.waitKey(0)
cv2.destroyAllWindows()
