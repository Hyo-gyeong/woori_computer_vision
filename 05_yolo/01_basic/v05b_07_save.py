from ultralytics import YOLO

# 1. 모델 로드
model = YOLO("yolo11n.pt")

# 2. 모델 추론
model("05_yolo/01_basic/det_input.jpg", save=True)