import cv2

def draw_keypoints(img, kps, conf):
    for (x, y), c in zip(kps, conf):
        if c > 0.5:
            cv2.circle(img, (int(x), int(y)), 5, (0, 255, 0), -1)
    return img
