import cv2, glob
import numpy as np

size = (9,6)
objp = np.zeros((54,3), np.float32)
objp[:,:2] = np.mgrid[0:9,0:6].T.reshape(-1,2)

obj, img = [], []

for f in glob.glob("cameraCalibrationImages/*"):
    im = cv2.imread(f)
    gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    ret, corners = cv2.findChessboardCorners(gray, size)
    if ret:
        obj.append(objp)
        img.append(corners)



ret, cam, dist, _, _ = cv2.calibrateCamera(obj, img, gray.shape[::-1], None, None)

test = cv2.imread("cameraCalibrationImages/OpenCV_Chessboard.png")
corrected = cv2.undistort(test, cam, dist)

cv2.imwrite("corrected.jpg", corrected)
print("Camera Matrix:\n", cam)
print("Distortion:\n", dist)


