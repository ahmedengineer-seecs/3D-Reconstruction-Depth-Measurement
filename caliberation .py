import cv2
import numpy as np
import glob
import json

left_folder = "chess_left/*.png"
right_folder = "chess_right/*.png"

board_w = 9          # number of inner corners horizontally
board_h = 6          # number of inner corners vertically
square_size = 0.024  # size of 1 square in meters (or cm)

# ------------------------------------
# Load images
# ------------------------------------
left_images = sorted(glob.glob(left_folder))
right_images = sorted(glob.glob(right_folder))

print("Found", len(left_images), "left images")
print("Found", len(right_images), "right images")

objp = np.zeros((board_w * board_h, 3), np.float32)
objp[:, :2] = np.mgrid[0:board_w, 0:board_h].T.reshape(-1, 2)
objp *= square_size

objpoints = []    # 3D points
imgpointsL = []   # 2D points left
imgpointsR = []   # 2D points right

for L, R in zip(left_images, right_images):

    imgL = cv2.imread(L)
    imgR = cv2.imread(R)

    grayL = cv2.cvtColor(imgL, cv2.COLOR_BGR2GRAY)
    grayR = cv2.cvtColor(imgR, cv2.COLOR_BGR2GRAY)

    retL, cornersL = cv2.findChessboardCorners(grayL, (board_w, board_h), None)
    retR, cornersR = cv2.findChessboardCorners(grayR, (board_w, board_h), None)

    if retL and retR:
        objpoints.append(objp)

        # refine corners
        criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.001)
        cornersL = cv2.cornerSubPix(grayL, cornersL, (11,11), (-1,-1), criteria)
        cornersR = cv2.cornerSubPix(grayR, cornersR, (11,11), (-1,-1), criteria)

        imgpointsL.append(cornersL)
        imgpointsR.append(cornersR)

        print("Corners OK for pair:", L, R)

ret1, K1, dist1, rvecs1, tvecs1 = cv2.calibrateCamera(objpoints, imgpointsL, grayL.shape[::-1], None, None)
ret2, K2, dist2, rvecs2, tvecs2 = cv2.calibrateCamera(objpoints, imgpointsR, grayR.shape[::-1], None, None)

flags = cv2.CALIB_FIX_INTRINSIC
criteria = (cv2.TERM_CRITERIA_MAX_ITER + cv2.TERM_CRITERIA_EPS, 100, 1e-5)

ret, K1, dist1, K2, dist2, R, T, E, F = cv2.stereoCalibrate(
    objpoints, imgpointsL, imgpointsR,
    K1, dist1, K2, dist2,
    grayL.shape[::-1],
    criteria=criteria, flags=flags
)

data = {
    "K1": K1.tolist(),
    "dist1": dist1.tolist(),
    "K2": K2.tolist(),
    "dist2": dist2.tolist(),
    "R": R.tolist(),
    "T": T.tolist(),
    "E": E.tolist(),
    "F": F.tolist()
}

with open("stereo_calibration.json", "w") as f:
    json.dump(data, f, indent=4)

print("\nCalibration saved to stereo_calibration.json")
print("Done!")
