import cv2
from pipelines.image_pipeline import run_image

cap = cv2.VideoCapture("match.mp4")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    H = run_image(frame)

    cv2.imshow("Field Engine", frame)
    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()
