import cv2
import torch
import numpy as np
from ultralytics import YOLO

def detect_objects(frame, model):
    results = model(frame)
    for result in results:
        for box in result.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            conf = box.conf[0].item()
            cls = int(box.cls[0].item())
            label = f"{model.names[cls]}: {conf:.2f}"
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(frame, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
    return frame

def main():
    model = YOLO("yolov8n.pt")  # Load YOLOv8 model
    cap = cv2.VideoCapture(0)  # Use webcam
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
        frame = detect_objects(frame, model)
        cv2.imshow("YOLOv8 Detection", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
