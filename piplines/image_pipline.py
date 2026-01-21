import cv2
from engine.detector import FieldDetector
from engine.keypoints import extract_valid_correspondences
from engine.geometry import compute_homography
from engine.visualizer import draw_keypoints

detector = FieldDetector("models/yolov8-field.pt")

def run_image(image_path):
    img = cv2.imread(image_path)
    out = detector.infer(img)

    img_pts, field_pts = extract_valid_correspondences(
        out["keypoints"], out["visibility"]
    )

    H = compute_homography(img_pts, field_pts)

    vis = draw_keypoints(img, out["keypoints"], out["visibility"])
    cv2.imwrite("output_debug.jpg", vis)

    return H
