from ultralytics import YOLO

model = YOLO("yolov8n-pose.pt")

model.train(
    data="data/dataset.yaml",
    imgsz=960,
    epochs=120,
    batch=8,
    name="soccana_engine"
)
