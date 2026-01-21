from ultralytics import YOLO

class FieldDetector:
    def __init__(self, model_path):
        self.model = YOLO(model_path)

    def infer(self, image):
        result = self.model(image, conf=0.25)[0]

        kps = result.keypoints.xy.cpu().numpy()[0]
        conf = result.keypoints.conf.cpu().numpy()[0]
        bbox = result.boxes.xyxy.cpu().numpy()[0]

        return {
            "keypoints": kps,
            "visibility": conf,
            "bbox": bbox
        }
