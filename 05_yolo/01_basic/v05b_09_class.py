from ultralytics import YOLO

# 1. 모델 로드
model = YOLO("yolo11n.pt")
# print(model.names)
# 2. 모델 추론
model(
    "05_yolo/01_basic/yolo_09_input.jpg",
    classes=[0, 2],   # 0=person, 2=car만 탐지, print(model.names)에서 찾기
    iou=0.01, # 겹침 비율에 따라 결과 이미지에 표시할지 말지 판단 - 조금이라도 겹치면 표시하지 않도록 설정, 밀집도가 낮은 경우 낮게 설정
    save=True,
)