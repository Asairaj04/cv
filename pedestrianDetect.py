import cv2

img = cv2.imread("pedestrian.jpg")
hog = cv2.HOGDescriptor()

hog.setSVMDetector(
    cv2.HOGDescriptor_getDefaultPeopleDetector()
)

people, weights = hog.detectMultiScale(
    img,
    winStride=(8,8),
    padding=(8,8),
    scale=1.05
)

# Draw boxes
for x, y, w, h in people:
    cv2.rectangle(
        img,
        (x, y),
        (x+w, y+h),
        (0,255,0),
        2
    )


cv2.imshow(
    "Pedestrian Detection",
    img
)

cv2.waitKey(0)
cv2.destroyAllWindows()
