from ultralytics import YOLO
import cv2

# 1. 모델 로드
model = YOLO("yolo11n-pose.pt")

# 탐지할 수 있도록 학습된 모델 확인
print(model.names)

# # 2. 모델 추론
# results = model("05_yolo/01_basic/pose_input.jpg")

# # 3. 결과 시각화
# result_image = results[0].plot()

# # 4. 결과 이미지 저장
# output_image_path = "./pose_result_image.jpg"
# cv2.imwrite(output_image_path, result_image)
# print(f"예측 결과 이미지가 잘 저장 되었습니다. {output_image_path}")