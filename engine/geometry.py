import cv2
import numpy as np

def compute_homography(img_pts, field_pts):
    if len(img_pts) < 4:
        return None

    H, mask = cv2.findHomography(
        img_pts,
        field_pts,
        cv2.RANSAC,
        5.0
    )
    return H

def pixel_to_field(x, y, H):
    p = np.array([x, y, 1.0])
    r = H @ p
    return r[0] / r[2], r[1] / r[2]
