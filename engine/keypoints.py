import numpy as np
from engine.field_model import KEYPOINT_MAP

def extract_valid_correspondences(kps, conf, min_conf=0.5):
    img_pts = []
    field_pts = []

    for idx, (_, field_xy) in KEYPOINT_MAP.items():
        if conf[idx] >= min_conf:
            img_pts.append(kps[idx])
            field_pts.append(field_xy)

    return np.array(img_pts), np.array(field_pts)
